"""Proper region-plus-age model for the Xiao et al. 2026 mouse brain phosphoproteome.

Sources (re-downloadable; MD5s in the production log):
- S5 phosphoproteome: https://ars.els-cdn.com/content/image/1-s2.0-S1535947626001970-mmc8.xlsx
  (mmc8.xlsx, 57,754,478 bytes, sheet "Phosphoproteome", 17,449 sites x 264 samples)
- S3 global proteome: els_mmc3.xlsx, sheet "GlobalProteome" (9,408 protein groups x 267 samples)
- S2 file info (sample to age/region/genotype/mouse map): /tmp/phospho/s2.csv,
  copied here as s2-xiao.csv. The mapping uses MouseID, which links each
  phospho file to the global file from the same mouse and region.

Method (paper-ready, supersedes the simple t-tests in the phospho report):
- Wild-type males only. Ages 6W, 3M, 6M, 12M, 18M; 3M is the adult baseline.
- Per site, OLS: log2 intensity ~ C(age) + C(region). Contrast 18M vs 3M.
- Phospho-over-total: the same model refit on (phospho minus matched total
  protein), matched by MouseID and region from S3. Total-protein 18M vs 3M
  is reported per gene so a phospho move driven by abundance is visible.
- BH correction across the 53 mTOR-pathway sites found in S5.
- The 53 sites are the PTM.Id list in xiao_mtor_hit_rows.csv (goals files).

Output: xiao_proper_model.csv with raw and normalized 18M vs 3M contrasts.
"""
import pandas as pd
import numpy as np
import statsmodels.formula.api as smf
from statsmodels.stats.multitest import multipletests

PHO = "/tmp/phospho/els_mmc8.xlsx"
GLB = "/tmp/phospho/els_mmc3.xlsx"
S2 = "/home/hatch/workspace/mtor-paper/verification/s2-xiao.csv"
HITS = "/home/hatch/workspace/goals/agescape-manuscript-submission/files/xiao_mtor_hit_rows.csv"
OUT = "/home/hatch/workspace/mtor-paper/verification/xiao_proper_model.csv"

s2 = pd.read_csv(S2)
s2["col"] = s2["FileName"].str.replace(r"\.d$", "", regex=True)

pho = pd.read_excel(PHO, sheet_name="Phosphoproteome")
glb = pd.read_excel(GLB, sheet_name="GlobalProteome")

hits = pd.read_csv(HITS, nrows=0)
site_ids = pd.read_csv(HITS, usecols=["PTM.Id"])["PTM.Id"].tolist()
print("sites:", len(site_ids))

def build_map(mod):
    sub = s2[s2["Type of modification"] == mod].copy()
    return sub.set_index("col")[["Age", "Region", "Type", "MouseID", "SampleName"]]

pho_map = build_map("pho")
glb_map = build_map("glb")

ph = pho[pho["PTM.Id"].isin(site_ids)].set_index("PTM.Id")
print("sites found in S5:", len(ph))

# gene for each site, from the site string "ACC_SITE (Gene)"
def gene_of(s):
    return s.split("(")[-1].strip(")")

idcol = glb.columns[0]  # "Protein.Ids", UniProt accessions only, no gene symbols

# UniProt accessions per gene: from the site strings, plus the two genes with
# no phospho rows, verified via UniProt REST Dec 5, 2026 (mouse, reviewed).
ACC = {"Rps6kb1": "Q8BSK8", "Eif4ebp1": "Q60876", "Eif4ebp3": "Q80VV3", "Rps6kb2": "Q9Z1M4"}
for _s in site_ids:
    ACC.setdefault(gene_of(_s), _s.split("_")[0])

# total protein lookup: S3 has only Protein.Ids (UniProt accessions), no gene
# symbol column, so match on accession.
def protein_series(gene):
    acc = ACC.get(gene)
    if not acc:
        return None
    sub = glb[glb[idcol].astype(str).str.contains(rf"\b{acc}\b", na=False, regex=True)]
    if len(sub) == 0:
        return None
    return sub.iloc[0]

rows = []
for site in site_ids:
    gene = gene_of(site)
    prow = protein_series(gene)
    # phospho values for WT samples
    cols = [c for c in ph.columns if c != "PTM.Id"]
    meta = pd.DataFrame({"col": cols}).join(pho_map, on="col")
    wt = meta[meta["Type"] == "W"].copy()
    vals = ph.loc[site, wt["col"].tolist()].astype(float).values
    df = pd.DataFrame({"age": wt["Age"].values, "region": wt["Region"].values,
                       "mouse": wt["MouseID"].values, "v": vals})
    df = df.dropna(subset=["v"])
    # matched total protein per (mouse, region)
    prot = np.full(len(df), np.nan)
    if prow is not None:
        gcols = [c for c in glb.columns if c != idcol]
        gmeta = pd.DataFrame({"col": gcols}).join(glb_map, on="col")
        gmeta = gmeta.reset_index(drop=True)
        key = {(r["MouseID"], r["Region"]): c for _, r in gmeta.iterrows() for c in [r["col"]]}
        for i, (_, r) in enumerate(df.iterrows()):
            c = key.get((r["mouse"], r["region"]))
            if c is not None:
                prot[i] = float(prow[c])
    df["prot"] = prot
    df["v_norm"] = df["v"] - df["prot"]

    def fit(col):
        d = df.dropna(subset=[col])
        if d["age"].nunique() < 2:
            return (np.nan, np.nan, np.nan, len(d))
        m = smf.ols(f"{col} ~ C(age, Treatment(reference='3M')) + C(region)", data=d).fit()
        coef = m.params.get("C(age, Treatment(reference='3M'))[T.18M]", np.nan)
        se = m.bse.get("C(age, Treatment(reference='3M'))[T.18M]", np.nan)
        p = m.pvalues.get("C(age, Treatment(reference='3M'))[T.18M]", np.nan)
        return (coef, se, p, len(d))

    c_raw, se_raw, p_raw, n_raw = fit("v")
    c_nrm, se_nrm, p_nrm, n_nrm = fit("v_norm")
    # protein-only model
    dp = df.dropna(subset=["prot"])
    if len(dp) and dp["age"].nunique() >= 2:
        mp = smf.ols("prot ~ C(age, Treatment(reference='3M')) + C(region)", data=dp).fit()
        c_prot = mp.params.get("C(age, Treatment(reference='3M'))[T.18M]", np.nan)
        p_prot = mp.pvalues.get("C(age, Treatment(reference='3M'))[T.18M]", np.nan)
    else:
        c_prot, p_prot = np.nan, np.nan
    rows.append({"site": site, "gene": gene, "n": n_raw,
                 "raw_18v3_log2": c_raw, "raw_se": se_raw, "raw_p": p_raw,
                 "norm_18v3_log2": c_nrm, "norm_se": se_nrm, "norm_p": p_nrm,
                 "protein_18v3_log2": c_prot, "protein_p": p_prot})

out = pd.DataFrame(rows)
for col in ["raw_p", "norm_p"]:
    m = out[col].notna()
    q = np.full(len(out), np.nan)
    q[m] = multipletests(out.loc[m, col], method="fdr_bh")[1]
    out[col.replace("_p", "_q")] = q
out.to_csv(OUT, index=False)
print("wrote", OUT)
pd.set_option("display.width", 200)
print(out[["site", "raw_18v3_log2", "raw_p", "raw_q", "norm_18v3_log2", "norm_p", "norm_q", "protein_18v3_log2"]].to_string(index=False))
