"""Build supporting tables S1, S1b, S2, S5 for paper 2, and copy S3/S4 into place.

S1: mTOR trajectory verdicts by arm AND cell type, 248 tested primary-score
    rows, from figures/figure1-data-primary-adj.csv (Gao study-adjusted,
    Yazar pool-adjusted, other arms as committed Nov 29). This is the cut
    Figure 1 uses; Kimi finding 11 required the per-cell-type table.
S1b: arm summary counts, all tiers, 438 tested rows, from
    results/mtor-verdicts.csv.
S2: transport test summary, from the verified numbers in the transport port
    package and the follow-up reports (hand-entered, each row cites its
    source). First row is the P1m derivation (finding 2).
S3: copy of verification/xiao_proper_model.csv (53 rows, proper model).
S4: copy of verification/mohallem_mtor_age.csv (24 rows: 16 STable5 plus
    8 STable2 raw-MaxQuant cross-check rows).
S5: covariate-adjusted Gao and Yazar verdicts, 31 rows, unadjusted and
    adjusted side by side, from verification/mtor_covariate_rerun.csv.
"""
import pandas as pd

V = "/home/hatch/workspace/mtor-paper/repo/results/mtor-verdicts.csv"
ADJ = "/home/hatch/workspace/mtor-paper/figures/figure1-data-primary-adj.csv"
RR = "/home/hatch/workspace/mtor-paper/verification/mtor_covariate_rerun.csv"
OUT = "/home/hatch/workspace/mtor-paper/manuscript/supporting/"
import os, shutil
os.makedirs(OUT, exist_ok=True)

v = pd.read_csv(V)
print("verdicts rows:", len(v))

# S1: per-cell-type, 248 tested primary-score rows, adjusted Gao/Yazar.
s1 = pd.read_csv(ADJ)
assert len(s1) == 248, len(s1)
assert set(s1["verdict"]) <= {"rising", "flat", "declining"}, set(s1["verdict"])
s1.to_csv(OUT + "table-S1-mtor-verdicts-primary.csv", index=False)
print("S1 rows:", len(s1))
print(pd.crosstab(s1["arm"], s1["verdict"], margins=True, margins_name="TOTAL"))
s1all = pd.crosstab(v["arm"], v["verdict"], margins=True, margins_name="TOTAL")
s1all.to_csv(OUT + "table-S1b-mtor-verdicts-all-tiers.csv")
print(s1all)

# S2: transport summary (verified numbers; sources in the notes column)
rows = [
    ("P1m derivation", "1,914 genes", "1,119 up; 795 down", "18- vs 30-month mice; FDR < 0.05; |log2FC| >= 0.25; 1,724 one-to-one human orthologs; marrow-dominated (1,803 marrow-only; 88 any kidney; 26 any lung)",
     "companion paper [1]"),
    ("Held-out mouse validation", "26 units", "0 pass both tests", "22 matched-random only; smallest composite q 0.0595 per fold; all 26 slopes positive (0.059 to 0.495, median 0.160)",
     "followup-mature-p1m-block5-summary.csv"),
    ("Core 48 human brain (21 MSSM, 27 PsychAD)", "48 units", "2 pass both tests", "13 matched-random only; 4 composite only; 29 neither; both passers are microglia, negative (PsychAD -0.00143/yr, MSSM -0.00083/yr)",
     "followup-mature-p1m-block5-summary.csv"),
    ("Expanded 79 units", "79 units", "4 pass both tests", "all 4 negative: PsychAD microglia, MSSM microglia, Yazar All_Cells, Yazar CD14-low CD16+ monocyte",
     "followup-mature-p1m-block5-summary.csv"),
    ("Full testable family", "170 of 252 units testable", "7 composite passes", "82 untestable (71 files absent, 11 donor floor)",
     "followup-mature-p1m-transport.csv"),
    ("Heart organ sweep", "14 units", "0 pass both tests", "", "followup-mature-p1m-block5"),
    ("Yazar blood sweep", "17 units", "2 pass both tests", "both negative", "followup-mature-p1m-block5"),
    ("Perez blood sweep", "10 units", "6 pass both (cohort-indicator); 2 (stricter); 9 (unadjusted)", "all negative", "followup-mature-p1m-block5"),
    ("Guilliams liver sweep", "8 units", "0 pass both tests", "", "followup-mature-p1m-block5"),
    ("Retina sweep (P1m)", "72 units", "0 pass both tests", "144 counts both probe sets P1m plus P0m", "followup-mature-p1m-block5"),
    ("Retinal pigment epithelium", "1 unit", "1 pass both tests", "negative, effect -0.0211", "followup-mature-p1m-block5"),
    ("GTEx Track 1", "47 tissues", "5 pass both tests", "all negative", "followup-mature-p1m-block5"),
    ("GTEx Track 2 whole blood", "1 tissue", "1 pass both tests", "positive +0.0119; only positive pass in the sweep; bulk-composition candidate", "followup-mature-p1m-block5"),
    ("PBMC", "35 units", "0 pass both tests", "correction family disclosed twice: pooled 35-test family in tex, per-cohort BH in report (smallest q 0.6299)", "followup-mature-p1m-block5"),
    ("Matched-gene test", "28 pairs", "pooled sign agreement 0.391 floored, 0.388 unfloored", "correlations near zero; one marrow pair supplies 187 of 294 rows (64%)", "followup-mature-block4-reverse-transport.md"),
    ("Pathway test", "1423 rows", "0 AGREE, 1 DISAGREE, 1422 UNCLEAR", "direction-only agreement 280 of 1423 (19.7%) vs 38.6% expected; marrow 10.8%, kidney 39.8%", "followup-mature-block5-p0m-comparison.md"),
    ("Reverse transport, slope arm", "38 units", "0 pass both tests", "Yazar derivation 1110 genes; Gao derivation 15 genes", "followup-mature-block4-reverse-transport.md"),
    ("Reverse transport, 18-vs-30 arm", "17 units", "0 pass both tests", "", "followup-mature-block4-reverse-transport.md"),
    ("Bayesian MSSM microglia", "196 donors", "median -0.00813/decade", "95% CI -0.01326 to -0.00297; P(<0) 0.9989; outside ROPE", "followup-mature-bayesian.md item 4"),
    ("Bayesian PsychAD microglia", "201 donors", "median -0.01403/decade", "95% CI -0.02114 to -0.00699; P(<0) 1.0000; outside ROPE; summary-statistic fit, score SD borrowed from MSSM (0.0515)",
     "followup-mature-bayesian.md item 4"),
    ("Bayesian 10 null units", "46-925 donors", "all undecided", "every 95% CI crosses zero; none falls entirely inside the ROPE", "followup-mature-bayesian.md item 4"),
]
s2 = pd.DataFrame(rows, columns=["test", "units", "result", "detail", "source"])
s2.to_csv(OUT + "table-S2-transport-summary.csv", index=False)
print("S2 rows:", len(s2))

# S5: covariate-adjusted Gao and Yazar verdicts, 31 rows.
rr = pd.read_csv(RR)
assert len(rr) == 31, len(rr)
tier = pd.read_csv(ADJ)
tier = tier[tier["arm"].isin(["gao", "yazar"])][["arm", "cell_type", "tier", "n_young", "n_mature", "n_old"]]
assert len(tier) == 31 and tier[["arm", "cell_type"]].drop_duplicates().shape[0] == 31
s5 = rr.merge(tier, on=["arm", "cell_type"], how="left", validate="one_to_one")
s5 = s5[["arm", "cell_type", "tier", "n", "n_young", "n_mature", "n_old",
         "unadj_diff_oy", "unadj_se_oy", "unadj_p_oy", "unadj_q_oy", "unadj_verdict",
         "unadj_ci_lo", "unadj_ci_hi",
         "adj_diff_oy", "adj_se_oy", "adj_p_oy", "adj_q_oy", "adj_verdict",
         "adj_ci_lo", "adj_ci_hi"]]
s5.to_csv(OUT + "table-S5-covariate-adjusted.csv", index=False)
print("S5 rows:", len(s5))
print(pd.crosstab(s5["arm"], s5["adj_verdict"], margins=True, margins_name="TOTAL"))

shutil.copy("/home/hatch/workspace/mtor-paper/verification/xiao_proper_model.csv",
            OUT + "table-S3-xiao-proper-model.csv")
shutil.copy("/home/hatch/workspace/mtor-paper/verification/mohallem_mtor_age.csv",
            OUT + "table-S4-mohallem-mtor-age.csv")
shutil.copy("/home/hatch/workspace/mtor-paper/verification/mohallem_total_protein.csv",
            OUT + "table-S4b-mohallem-total-protein.csv")
shutil.copy("/home/hatch/workspace/mtor-paper/verification/xiao_mtor_age_summary.csv",
            OUT + "table-S6-xiao-age-summary.csv")
print("copied S3, S4, S4b, S6")
print("files:", sorted(os.listdir(OUT)))
