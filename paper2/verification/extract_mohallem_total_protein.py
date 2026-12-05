"""Extract Mohallem STable3 total-protein rows for mTOR-pathway genes.

Source: /tmp/mohallem_mmc2_els.xlsx (Elsevier CDN, MD5
740bf863c41df3514a49da0555522e5d), sheet STable3 (Perseus global
proteome output). Row 1 is a title row, row 2 is the column header,
so data rows = max_row - 2. The same rule gives STable2 19,595 and
STable 5 6,155 data rows, matching the manuscript Methods dimensions.

Output: mohallem_total_protein.csv with the sheet's own Adult/Mid/Old
averages, Log(Old-Adult FC), ANOVA p value, and ANOVA q-value, plus a
Welch p recomputed here from the per-sample log2 intensities (old n=5
vs adult n=5). Genes absent from STable3 are listed with present=False.
"""
import os
import sys

import numpy as np
import openpyxl
import pandas as pd
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
# Workbook path: first command-line argument, else /tmp, else a copy next
# to this script. The workbook is the Elsevier CDN file mmc2.xlsx,
# MD5 740bf863c41df3514a49da0555522e5d.
XLSX = sys.argv[1] if len(sys.argv) > 1 else "/tmp/mohallem_mmc2_els.xlsx"
if not os.path.exists(XLSX):
    XLSX = os.path.join(HERE, "mohallem_mmc2_els.xlsx")
# Output goes next to this script, so the script works on any machine.
OUT = os.path.join(HERE, "mohallem_total_protein.csv")
GENES = ["Rps6", "Mtor", "Akt1", "Akt1s1", "Rptor", "Rps6kb1", "Eif4ebp1",
         "Eif4ebp2", "Tsc2", "Ulk1", "Deptor", "Prkaa1", "Prkaa2"]

wb = openpyxl.load_workbook(XLSX, read_only=True, data_only=True)
for name, expect in [("STable2", 19595), ("STable 5", 6155), ("STable3", 3006)]:
    ws = wb[name]
    data_rows = ws.max_row - 2  # row 1 title, row 2 header
    print(f"{name}: max_row {ws.max_row} -> data rows {data_rows} (expected {expect})")
    assert data_rows == expect, (name, data_rows, expect)

ws = wb["STable3"]
rows = list(ws.iter_rows(values_only=True))
hdr = list(rows[1])
idx = {h: i for i, h in enumerate(hdr)}
adult_cols = [idx[c] for c in ["Adult-2", "Adult-3", "Adult-4", "Adult-5", "Adult-1"]]
old_cols = [idx[c] for c in ["Old-2", "Old-3", "Old-4", "Old-5", "Old-1"]]
by_gene = {}
for r in rows[2:]:
    g = r[idx["Gene name"]]
    if g in GENES and g not in by_gene:
        by_gene[g] = r

out = []
for g in GENES:
    if g not in by_gene:
        out.append({"gene": g, "present_in_stable3": False, "adult_avg": "", "mid_avg": "",
                    "old_avg": "", "log_old_adult_fc": "", "anova_p": "", "anova_q": "",
                    "welch_p_old_vs_adult": "", "n_adult_quantified": 0, "n_old_quantified": 0})
        continue
    r = by_gene[g]
    adult = np.array([r[c] for c in adult_cols], dtype=float)
    old = np.array([r[c] for c in old_cols], dtype=float)
    adult = adult[~np.isnan(adult)]
    old = old[~np.isnan(old)]
    wp = stats.ttest_ind(old, adult, equal_var=False).pvalue if len(adult) >= 2 and len(old) >= 2 else np.nan
    out.append({"gene": g, "present_in_stable3": True,
                "adult_avg": r[idx["Adult Average"]], "mid_avg": r[idx["MidAge Average"]],
                "old_avg": r[idx["Old Average"]], "log_old_adult_fc": r[idx["Log(Old-Adult FC)"]],
                "anova_p": r[idx["ANOVA p value"]], "anova_q": r[idx["ANOVA q-value"]],
                "welch_p_old_vs_adult": round(float(wp), 4) if not np.isnan(wp) else "",
                "n_adult_quantified": len(adult), "n_old_quantified": len(old)})

df = pd.DataFrame(out)
df.to_csv(OUT, index=False)
print(df.to_string(index=False))
print("wrote", OUT)
