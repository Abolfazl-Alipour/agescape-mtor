"""Add STable2 raw-MaxQuant cross-check rows to mohallem_mtor_age.csv.

The 16 existing rows are STable5 (Perseus) values. The 8 new rows are the
raw MaxQuant STable2 cross-check values verified Dec 5, 2026 from
/tmp/mohallem_mmc2_els.xlsx (MD5 740bf863c41df3514a49da0555522e5d).
A `source` column marks each row; a `note` column carries quantification
caveats. Means and ANOVA columns are blank for cross-check rows because
only the old-vs-adult difference and Welch p were computed.
"""
import pandas as pd

P = "/home/hatch/workspace/mtor-paper/verification/mohallem_mtor_age.csv"
df = pd.read_csv(P)
df["source"] = "STable5 Perseus"
df["note"] = ""
cross = pd.DataFrame([
    {"gene": "Rps6", "aa": "S", "pos": 240, "locprob": "", "mean_adult": "", "mean_mid": "", "mean_old": "",
     "old_minus_adult_log2": -0.70, "welch_p": 0.055, "anova_p": "", "anova_q": "",
     "source": "STable2 raw MaxQuant", "note": "only 2 of 5 old samples quantified"},
    {"gene": "Rps6", "aa": "S", "pos": 236, "locprob": "", "mean_adult": "", "mean_mid": "", "mean_old": "",
     "old_minus_adult_log2": -0.97, "welch_p": 0.028, "anova_p": "", "anova_q": "",
     "source": "STable2 raw MaxQuant", "note": ""},
    {"gene": "Mtor", "aa": "S", "pos": 2448, "locprob": "", "mean_adult": "", "mean_mid": "", "mean_old": "",
     "old_minus_adult_log2": "", "welch_p": "", "anova_p": "", "anova_q": "",
     "source": "STable2 raw MaxQuant", "note": "essentially unquantified: 1 adult, 0 old samples"},
    {"gene": "Eif4ebp1", "aa": "S", "pos": 64, "locprob": "", "mean_adult": "", "mean_mid": "", "mean_old": "",
     "old_minus_adult_log2": "", "welch_p": "", "anova_p": "", "anova_q": "",
     "source": "STable2 raw MaxQuant", "note": "unquantified in adults (0 of 5)"},
    {"gene": "Eif4ebp1", "aa": "T", "pos": 69, "locprob": "", "mean_adult": "", "mean_mid": "", "mean_old": "",
     "old_minus_adult_log2": "", "welch_p": "", "anova_p": "", "anova_q": "",
     "source": "STable2 raw MaxQuant", "note": "unquantified in adults (0 of 5)"},
    {"gene": "Akt1", "aa": "S", "pos": 124, "locprob": "", "mean_adult": "", "mean_mid": "", "mean_old": "",
     "old_minus_adult_log2": 1.35, "welch_p": 0.0013, "anova_p": "", "anova_q": "",
     "source": "STable2 raw MaxQuant", "note": ""},
    {"gene": "Rptor", "aa": "S", "pos": 863, "locprob": "", "mean_adult": "", "mean_mid": "", "mean_old": "",
     "old_minus_adult_log2": 2.06, "welch_p": 0.0013, "anova_p": "", "anova_q": "",
     "source": "STable2 raw MaxQuant", "note": ""},
    {"gene": "Tsc2", "aa": "S", "pos": 664, "locprob": "", "mean_adult": "", "mean_mid": "", "mean_old": "",
     "old_minus_adult_log2": 0.45, "welch_p": 0.0175, "anova_p": "", "anova_q": "",
     "source": "STable2 raw MaxQuant", "note": ""},
])
out = pd.concat([df, cross], ignore_index=True)
out.to_csv(P, index=False)
print("rows now:", len(out), "| STable5:", (out["source"] == "STable5 Perseus").sum(),
      "| STable2:", (out["source"] == "STable2 raw MaxQuant").sum())
print(out[out["source"] == "STable2 raw MaxQuant"][["gene", "aa", "pos", "old_minus_adult_log2", "welch_p"]].to_string(index=False))
