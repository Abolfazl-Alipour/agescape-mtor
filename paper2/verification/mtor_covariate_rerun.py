"""Covariate-adjusted re-run of the Gao heart and Yazar blood mTOR trajectory tests.

Finding 8 of the Kimi hostile review (Dec 5, 2026): the executed model used
only sex as a covariate, while the inventory requires study as a covariate for
Gao (inventory line 133, "Study must be a covariate") and pool as a covariate
for Yazar (inventory line 146, "Pool must be a covariate").

Two models are fit per arm on the same donor sets:
  - unadjusted: score ~ C(age_bin) + sex  (must reproduce the committed
    results/mtor-verdicts.csv exactly; this validates the pipeline)
  - adjusted:   Gao: score ~ C(age_bin) + sex + C(study)  (7 studies)
                Yazar: score ~ C(age_bin) + sex + C(pool_number)  (75 pools)

Same primary score (score_mtorc1_noncc, sensitivity primary), same 20-cell
floor for Gao, same BH family (cohort, score_set, sensitivity), same verdict
rule as scripts/run_mtor_stats.py (declining if old-vs-young diff < 0 and
q < 0.05; rising if old above young AND above mature; else flat). No
6-donor-per-bin filter: the original fit did not enforce it; the floor only
sets the tier label. Types are fit if the original row is TESTED.

Output: verification/mtor_covariate_rerun.csv.
"""
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from statsmodels.stats.multitest import multipletests

REPO = "/home/hatch/workspace/mtor-paper/repo"
OUT = "/home/hatch/workspace/mtor-paper/verification/mtor_covariate_rerun.csv"

verdicts = pd.read_csv(f"{REPO}/results/mtor-verdicts.csv")

def verdict_from(d_oy, d_om, q_oy):
    if d_oy < 0 and q_oy < 0.05:
        return "declining"
    if d_oy > 0 and d_om > 0:
        return "rising"
    return "flat"

def fit_one(sub, cov_col):
    sub = sub[sub["age_bin"].isin(["young", "mature", "old"])].copy()
    if sub["age_bin"].nunique() < 2 or len(sub) < 4:
        return None
    sub = sub.rename(columns={"score_mtorc1_noncc": "y"})
    cov_term = f" + C({cov_col})" if cov_col else ""
    m = smf.ols(f"y ~ C(age_bin, Treatment(reference='young')) + sex{cov_term}", data=sub).fit()
    names = list(m.params.index)
    i_old = names.index("C(age_bin, Treatment(reference='young'))[T.old]")
    i_mat = names.index("C(age_bin, Treatment(reference='young'))[T.mature]")
    d_oy = m.params.iloc[i_old]
    d_my = m.params.iloc[i_mat]
    se_oy = m.bse.iloc[i_old]
    p_oy = m.pvalues.iloc[i_old]
    cov = m.cov_params()
    d_om = d_oy - d_my
    var_om = cov.iloc[i_old, i_old] + cov.iloc[i_mat, i_mat] - 2 * cov.iloc[i_old, i_mat]
    se_om = np.sqrt(max(var_om, 0.0))
    return d_oy, se_oy, p_oy, d_om, se_om

def run_arm(scores_path, arm, cov_col, cell_floor=None):
    s = pd.read_csv(scores_path)
    s = s[s["score_mtorc1_noncc"].notna()]
    if cell_floor is not None:
        s = s[s["n_cells"] >= cell_floor]
    orig = verdicts[(verdicts["arm"] == arm)
                    & (verdicts["score_set"] == "score_mtorc1_noncc")
                    & (verdicts["sensitivity"] == "primary")
                    & (verdicts["status"] == "TESTED")]
    tested_types = set(orig["cell_type"])
    rows = []
    for ct in sorted(tested_types):
        sub = s[s["cell_type"] == ct]
        if len(sub) == 0:
            continue
        r = {"arm": arm, "cell_type": ct, "n": len(sub)}
        for tag, cov in [("unadj", None), ("adj", cov_col)]:
            f = fit_one(sub, cov)
            if f is None:
                r[f"{tag}_diff_oy"] = np.nan
                r[f"{tag}_p_oy"] = np.nan
                r[f"{tag}_diff_om"] = np.nan
                continue
            d_oy, se_oy, p_oy, d_om, se_om = f
            r[f"{tag}_diff_oy"] = d_oy
            r[f"{tag}_se_oy"] = se_oy
            r[f"{tag}_p_oy"] = p_oy
            r[f"{tag}_diff_om"] = d_om
            r[f"{tag}_se_om"] = se_om
        rows.append(r)
    out = pd.DataFrame(rows)
    for tag in ["unadj", "adj"]:
        m = out[f"{tag}_p_oy"].notna()
        q = np.full(len(out), np.nan)
        q[m] = multipletests(out.loc[m, f"{tag}_p_oy"], method="fdr_bh")[1]
        out[f"{tag}_q_oy"] = q
        out[f"{tag}_verdict"] = [verdict_from(r[0], r[1], r[2])
                                if pd.notna(r[2]) else "untestable"
                                for r in out[[f"{tag}_diff_oy", f"{tag}_diff_om", f"{tag}_q_oy"]].itertuples(index=False)]
        out[f"{tag}_ci_lo"] = out[f"{tag}_diff_oy"] - 1.96 * out[f"{tag}_se_oy"]
        out[f"{tag}_ci_hi"] = out[f"{tag}_diff_oy"] + 1.96 * out[f"{tag}_se_oy"]
    return out

gao = run_arm(f"{REPO}/results/mtor-scores-gao.csv", "gao", "study", cell_floor=20)
yaz = run_arm(f"{REPO}/results/mtor-scores-yazar.csv", "yazar", "pool_number")
res = pd.concat([gao, yaz], ignore_index=True)

orig = verdicts[(verdicts["arm"].isin(["gao", "yazar"]))
                & (verdicts["score_set"] == "score_mtorc1_noncc")
                & (verdicts["sensitivity"] == "primary")
                & (verdicts["status"] == "TESTED")][
    ["arm", "cell_type", "diff_old_vs_young", "q_old_vs_young", "verdict"]]
orig = orig.rename(columns={"diff_old_vs_young": "orig_diff_oy",
                            "q_old_vs_young": "orig_q_oy",
                            "verdict": "orig_verdict"})
res = res.merge(orig, on=["arm", "cell_type"], how="outer", indicator=True)
res["unadj_matches_orig"] = (np.abs(res["unadj_diff_oy"] - res["orig_diff_oy"]) < 1e-6) & (res["unadj_verdict"] == res["orig_verdict"])
res["adj_changed"] = res["adj_verdict"] != res["orig_verdict"]
res.to_csv(OUT, index=False)
print("wrote", OUT)
pd.set_option("display.width", 230)
print(res[["arm", "cell_type", "n", "orig_diff_oy", "orig_q_oy", "orig_verdict",
           "unadj_diff_oy", "unadj_verdict", "unadj_matches_orig",
           "adj_diff_oy", "adj_q_oy", "adj_verdict", "adj_changed",
           "adj_ci_lo", "adj_ci_hi"]].to_string(index=False))
print()
print("unadjusted replication matches committed verdicts/diffs:",
      int(res["unadj_matches_orig"].sum()), "of", len(res))
print("adjusted verdict changes vs committed:",
      int(res["adj_changed"].sum()), "of", len(res))
