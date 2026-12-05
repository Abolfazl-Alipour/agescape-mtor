"""Rebuild Figure 1 data with covariate-adjusted Gao/Yazar values.

The Nov 29 run used sex only. The Dec 5 covariate re-run (verification/
mtor_covariate_rerun.csv) adds study dummies for Gao and pool dummies for
Yazar, as the inventory requires. This script replaces the Gao and Yazar rows
in figure1-data-primary.csv (248 tested primary-score rows) with the adjusted
diff, SE, p, q, and verdict, keeping the raw means and donor counts.

Exception: Yazar plasmablast (14 donors) cannot be fit with 75 pool dummies
(rank-deficient), so its original row is kept and flagged in the caption.

Output: figure1-data-primary-adj.csv (248 rows).
"""
import pandas as pd

BASE = "/home/hatch/workspace/mtor-paper/figures/figure1-data-primary.csv"
RERUN = "/home/hatch/workspace/mtor-paper/verification/mtor_covariate_rerun.csv"
OUT = "/home/hatch/workspace/mtor-paper/figures/figure1-data-primary-adj.csv"

df = pd.read_csv(BASE)
rr = pd.read_csv(RERUN)
print("base rows:", len(df))
changed = 0
for _, r in rr.iterrows():
    m = (df["arm"] == r["arm"]) & (df["cell_type"] == r["cell_type"])
    assert m.sum() == 1, (r["arm"], r["cell_type"], m.sum())
    if pd.isna(r["adj_q_oy"]) or r["adj_verdict"] == "untestable":
        print(f"  SKIP (unfittable adjusted model): {r['arm']} {r['cell_type']} (kept original)")
        continue
    df.loc[m, "diff_old_vs_young"] = r["adj_diff_oy"]
    df.loc[m, "se_old_vs_young"] = r["adj_se_oy"]
    df.loc[m, "p_old_vs_young"] = r["adj_p_oy"]
    df.loc[m, "q_old_vs_young"] = r["adj_q_oy"]
    df.loc[m, "verdict"] = r["adj_verdict"]
    changed += 1
print("rows replaced with adjusted values:", changed)
df.to_csv(OUT, index=False)
print("wrote", OUT)
print(pd.crosstab(df["arm"], df["verdict"], margins=True, margins_name="TOTAL"))
print("total rows:", len(df))
