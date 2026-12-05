"""Build Figure 1 for paper 2: mTORC1 target-gene trajectories by arm.

Reads the covariate-adjusted primary verdict rows from
figure1-data-primary-adj.csv (248 tested primary-score rows; Gao rows use
study-adjusted OLS, Yazar rows use pool-adjusted OLS, from the Dec 5, 2026
covariate re-run in verification/mtor_covariate_rerun.csv; other arms use
the committed Nov 29 sex-only model; Yazar plasmablast keeps its original
row because 14 donors cannot support 75 pool dummies).
Panel A: tested primary units per arm, split by verdict (rising, flat, declining).
Panel B: forest plot of headline cell types, old vs young difference with
95 percent confidence interval (diff +/- 1.96 * SE), per arm.

Setup stated in the figure itself, per the standing rule:
score is the mean log-normalized expression of the 182-gene non-cell-cycle
subset of MSigDB Hallmark mTORC1 signaling; unit is one donor (one pool
for worm and fly) per cell type; OLS on age bin with sex as covariate
where both sexes are present, plus study (Gao) or pool (Yazar); BH q
within each cohort, score set, and sensitivity family; old vs young is
the decisive contrast. Flat is a label for no significant old-vs-young
difference detected, not a proof of equality.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

SRC = "/home/hatch/workspace/mtor-paper/figures/figure1-data-primary-adj.csv"
OUT_PNG = "/home/hatch/workspace/mtor-paper/figures/fig1-mtor-trajectories.png"
OUT_PDF = "/home/hatch/workspace/mtor-paper/figures/fig1-mtor-trajectories.pdf"

df = pd.read_csv(SRC)

ARM_ORDER = [
    ("yazar", "Yazar blood\n(human, 981 donors)"),
    ("gao", "Gao heart\n(human, 117 donors)"),
    ("psychad", "PsychAD brain\n(human, 251 controls)"),
    ("hbcc", "HBCC brain\n(human, 134 donors)"),
    ("mssm", "MSSM brain\n(human, 214 donors)"),
    ("fly", "Fly AFCA\n(36 pools per tissue)"),
    ("worm", "Worm Gao\n(12 pools)"),
    ("tms", "TMS mouse\n(23 mice, exploratory)"),
]
VERDICTS = ["rising", "flat", "declining"]
COLORS = {"rising": "#2e7d32", "flat": "#9e9e9e", "declining": "#c62828"}

# Headline rows: (arm, cell_type as in CSV, display label)
HEADLINES = [
    ("yazar", "naive thymus-derived CD4-positive, alpha-beta T cell", "Yazar naive CD4 T"),
    ("yazar", "naive thymus-derived CD8-positive, alpha-beta T cell", "Yazar naive CD8 T"),
    ("yazar", "central memory CD8-positive, alpha-beta T cell", "Yazar central memory CD8 T"),
    ("yazar", "regulatory T cell", "Yazar regulatory T"),
    ("gao", "Cardiomyocyte", "Gao cardiomyocyte"),
    ("gao", "Endocardial", "Gao endocardial"),
    ("gao", "Fibroblast", "Gao fibroblast"),
    ("gao", "LEC", "Gao lymphatic endothelial"),
    ("psychad", "OPC", "PsychAD OPC"),
    ("psychad", "Endo", "PsychAD endothelial"),
    ("psychad", "PC", "PsychAD pericyte"),
    ("psychad", "VLMC", "PsychAD vascular leptomeningeal"),
    ("fly", "outer photoreceptor cell", "Fly outer photoreceptor"),
    ("fly", "indirect flight muscle", "Fly indirect flight muscle"),
    ("worm", "Neuron", "Worm neuron"),
    ("worm", "Muscle", "Worm muscle"),
    ("tms", "fenestrated cell", "TMS kidney fenestrated"),
]

fig, (axA, axB) = plt.subplots(1, 2, figsize=(13.5, 7.2),
                               gridspec_kw={"width_ratios": [1, 1.35]})
fig.suptitle(
    "mTORC1 target-gene score by arm and cell type, old versus young",
    fontsize=13, fontweight="bold", y=0.98)
fig.text(0.5, 0.935,
         "Score: mean log-normalized expression of the 182 non-cell-cycle genes of MSigDB Hallmark mTORC1 signaling. "
         "Unit: one donor (one pool for worm and fly) per cell type. Old vs young is the decisive contrast. "
         "OLS on age bin with sex as covariate, plus study (Gao) or pool (Yazar); BH q within each cohort family; q < 0.05 is significant. "
         "Flat means no significant old-vs-young difference was detected, not that the level is proven equal. "
         "Yazar plasmablast keeps its original row: 14 donors cannot support 75 pool dummies.",
         ha="center", va="top", fontsize=8.5, wrap=True,
         bbox=dict(boxstyle="round,pad=0.4", facecolor="#f5f5f5", edgecolor="#cccccc"))

# ---- Panel A: verdict counts per arm ----
axA.set_title("A. Tested primary units per arm, by verdict", fontsize=11, loc="left")
ypos = np.arange(len(ARM_ORDER))[::-1]
left = np.zeros(len(ARM_ORDER))
for v in VERDICTS:
    vals = []
    for arm, _ in ARM_ORDER:
        sub = df[df["arm"] == arm]
        vals.append(int((sub["verdict"] == v).sum()))
    vals = np.array(vals)
    axA.barh(ypos, vals, left=left, color=COLORS[v], edgecolor="white", height=0.62, label=v.capitalize())
    for i, (val, l) in enumerate(zip(vals, left)):
        if val >= 4:
            axA.text(l + val / 2, ypos[i], str(val), ha="center", va="center",
                     fontsize=9, color="white", fontweight="bold")
        elif val > 0:
            axA.text(max(l + val / 2, 1.2), ypos[i] + 0.48, str(val), ha="center", va="bottom",
                     fontsize=8.5, color=COLORS[v], fontweight="bold")
    left += vals
totals = [int((df["arm"] == a).sum()) for a, _ in ARM_ORDER]
for i, (t, l) in enumerate(zip(totals, left)):
    axA.text(l + 4.5, ypos[i], f"n={t}", ha="left", va="center", fontsize=9)
axA.set_yticks(ypos)
axA.set_yticklabels([label for _, label in ARM_ORDER], fontsize=9)
axA.set_xlabel("Tested primary units (182-gene non-cell-cycle score)", fontsize=9)
axA.set_xlim(0, max(left) + 14)
axA.legend(loc="lower right", fontsize=9, frameon=False)
axA.spines[["top", "right"]].set_visible(False)

# ---- Panel B: forest plot of headline cell types ----
axB.set_title("B. Old vs young difference in headline cell types (95% CI)", fontsize=11, loc="left")
rows = []
for arm, ct, label in HEADLINES:
    sub = df[(df["arm"] == arm) & (df["cell_type"] == ct)]
    assert len(sub) == 1, (arm, ct, len(sub))
    r = sub.iloc[0]
    rows.append((label, arm, float(r["diff_old_vs_young"]), float(r["se_old_vs_young"]),
                 float(r["q_old_vs_young"]), int(r["n_young"]), int(r["n_old"])))
rows = rows[::-1]
yposB = np.arange(len(rows))
for i, (label, arm, d, se, q, ny, no) in enumerate(rows):
    lo, hi = d - 1.96 * se, d + 1.96 * se
    col = COLORS["declining"] if (q < 0.05 and d < 0) else (COLORS["rising"] if (q < 0.05 and d > 0) else "#616161")
    axB.plot([lo, hi], [yposB[i], yposB[i]], color=col, lw=2)
    axB.plot([d], [yposB[i]], marker="o", color=col, markersize=6)
    sig = "q=%.4g" % q if q < 0.05 else "q=%.2f, ns" % q
    axB.text(hi + 0.012, yposB[i], f"{d:+.3f} ({sig}; n {ny}/{no})",
             va="center", fontsize=8.5)
axB.axvline(0, color="black", lw=1)
axB.set_yticks(yposB)
axB.set_yticklabels([r[0] for r in rows], fontsize=9)
axB.set_xlabel("Old minus young score difference (log-normalized expression units)", fontsize=9)
axB.set_xlim(-0.80, 0.45)
axB.text(0.02, -1.6, "Rising (program rises with age)", color=COLORS["rising"], fontsize=9)
axB.text(-0.60, -1.6, "Declining (program falls with age)", color=COLORS["declining"], fontsize=9)
axB.spines[["top", "right"]].set_visible(False)
axB.set_ylim(-2.2, len(rows) - 0.4)

plt.tight_layout(rect=[0, 0, 1, 0.92])
plt.savefig(OUT_PNG, dpi=300)
plt.savefig(OUT_PDF)
print("wrote", OUT_PNG, "and", OUT_PDF)
print("headline rows plotted:", len(rows))
for label, arm, d, se, q, ny, no in rows:
    print(f"  {label}: diff {d:+.4f} SE {se:.4f} q {q:.4g} n {ny}/{no}")
