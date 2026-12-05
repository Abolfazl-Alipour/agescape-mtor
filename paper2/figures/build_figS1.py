"""Build Figure S1 for paper 2: Xiao brain phospho trajectories across 5 ages.

Data:
- Pooled age means from verification/xiao_mtor_age_summary.csv (53 sites,
  five-age means; the file is the auditable plotting-data source).
- 18M vs 3M model contrasts and BH q from xiao_proper_model.csv (region-plus-age
  OLS, wild-type males, 3M baseline; BH across 53 peptide-level rows (46 unique sites)).

Shared-peptide note: the Rps6 S240 panel plots the S236_M2/S240_M2 row, one
doubly phosphorylated peptide with two site assignments, so it is labeled
Rps6 S236/S240 (shared peptide). The Rptor S859 panel plots the S859_M2/S863_M2
row, also one shared peptide, labeled Rptor S859/S863 (shared peptide). The
other six panels plot independent M1 rows. Setup is stated in the figure:
Xiao et al. 2026, mouse brain, 11 regions, n=3 males per region per age,
bulk 1-mm punches, 5 ages, log2 intensities.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

SUM = "/home/hatch/workspace/mtor-paper/verification/xiao_mtor_age_summary.csv"
MOD = "/home/hatch/workspace/mtor-paper/verification/xiao_proper_model.csv"
OUT_PNG = "/home/hatch/workspace/mtor-paper/figures/figS1-xiao-phospho.png"
OUT_PDF = "/home/hatch/workspace/mtor-paper/figures/figS1-xiao-phospho.pdf"

s = pd.read_csv(SUM)
m = pd.read_csv(MOD)
AGES = ["6W", "3M", "6M", "12M", "18M"]
AGE_LABELS = ["4-6 wk", "3 mo", "6 mo", "12 mo", "18 mo"]

PANELS = [
    ("P62754_S240_M2 (Rps6)", "Rps6 S236/S240\n(shared peptide; S6K activity readout)"),
    ("Q9D1F4_S213_M1 (Akt1s1)", "Akt1s1 S213\n(mTORC1 site on PRAS40)"),
    ("Q9JLN9_S1849_M1 (Mtor)", "Mtor S1849"),
    ("Q9JLN9_S2069_M1 (Mtor)", "Mtor S2069"),
    ("Q8K4Q0_S859_M2 (Rptor)", "Rptor S859/S863\n(shared peptide)"),
    ("Q61037_S981_M1 (Tsc2)", "Tsc2 S981"),
    ("Q61037_S664_M1 (Tsc2)", "Tsc2 S664"),
    ("Q9D1F4_T247_M1 (Akt1s1)", "Akt1s1 T247"),
]

fig, axes = plt.subplots(2, 4, figsize=(13.5, 6.8))
fig.suptitle("Brain mTOR-pathway phosphorylation shows no significant rise with age at the canonical readouts (Xiao et al. 2026)",
             fontsize=12, fontweight="bold", y=0.98)
fig.text(0.5, 0.935,
         "System: mouse brain, 11 regions, bulk 1-mm punches, wild-type males, n=3 per region per age. "
         "Values: log2 phosphosite intensity, pooled mean across regions. "
         "Contrast: 18 months vs 3 months from OLS with age plus region; q is BH across 53 peptide-level rows (46 unique sites). "
         "The Rps6 S236/S240 panel plots one doubly phosphorylated peptide with two site assignments, not two measurements.",
         ha="center", va="top", fontsize=8.5, wrap=True,
         bbox=dict(boxstyle="round,pad=0.4", facecolor="#f5f5f5", edgecolor="#cccccc"))

for ax, (site, title) in zip(axes.flat, PANELS):
    row = s[s["site"] == site].iloc[0]
    vals = [row[f"mean_{a}"] for a in AGES]
    mod = m[m["site"] == site].iloc[0]
    d, q = mod["raw_18v3_log2"], mod["raw_q"]
    sig = "q=%.3g" % q if q < 0.05 else "q=%.2f, ns" % q
    color = "#c62828" if (q < 0.05 and d < 0) else ("#2e7d32" if (q < 0.05 and d > 0) else "#616161")
    ax.plot(range(5), vals, marker="o", color=color, lw=2)
    ax.set_title(title, fontsize=10)
    ax.set_xticks(range(5))
    ax.set_xticklabels(AGE_LABELS, fontsize=8)
    ax.set_ylabel("log2 intensity", fontsize=9)
    ax.text(0.03, 0.95, f"18M vs 3M: {d:+.2f} log2\n({sig})", transform=ax.transAxes,
            va="top", fontsize=9, color=color, fontweight="bold")
    ax.spines[["top", "right"]].set_visible(False)
    lo, hi = min(vals), max(vals)
    pad = max(0.15, (hi - lo) * 0.25)
    ax.set_ylim(lo - pad, hi + pad)

plt.tight_layout(rect=[0, 0, 1, 0.92])
plt.savefig(OUT_PNG, dpi=300)
plt.savefig(OUT_PDF)
print("wrote", OUT_PNG, "and", OUT_PDF)
for site, title in PANELS:
    mod = m[m["site"] == site].iloc[0]
    print(f"  {site}: 18v3 {mod['raw_18v3_log2']:+.3f} p={mod['raw_p']:.3g} q={mod['raw_q']:.3g} | norm {mod['norm_18v3_log2']:+.3f} q={mod['norm_q']:.3g}")
