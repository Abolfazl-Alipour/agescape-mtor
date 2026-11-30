"""Independent verification of headline numbers.

Recomputes group means and old-vs-young contrasts for every headline
unit directly from the score CSVs with statsmodels OLS (an independent
implementation from the one in scripts/run_mtor_stats.py) and checks
them against results/mtor-verdicts.csv. Also hand-checks the Gao BH
q values. Any mismatch raises.

PsychAD headlines are verified from the committed by-sex aggregate
(results/mtor-scores-psychad-aggregate-by-sex.csv), because the
donor-level PsychAD file is controlled access and is not committed.
The aggregate rebuilds the sex-adjusted OLS contrasts exactly; see
scripts/run_mtor_stats.py psychad_rows_from_aggregate.

Usage: python scripts/mtor_verify_headlines.py
       python scripts/mtor_verify_headlines.py --results-dir results
"""

import argparse
import os
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm

REPO = Path(__file__).resolve().parents[1]


def resolve_results_dir(args) -> Path:
    if args.results_dir:
        return Path(args.results_dir)
    if "MTOR_RESULTS_DIR" in os.environ:
        return Path(os.environ["MTOR_RESULTS_DIR"])
    return REPO / "results"


HEADLINES = [
    ("gao", "Cardiomyocyte", "score_mtorc1_noncc", "primary"),
    ("yazar", "naive thymus-derived CD4-positive, alpha-beta T cell", "score_mtorc1_noncc", "primary"),
    ("yazar", "naive thymus-derived CD8-positive, alpha-beta T cell", "score_mtorc1_noncc", "primary"),
    ("yazar", "natural killer cell", "score_mtorc1_noncc", "primary"),
    ("yazar", "central memory CD4-positive, alpha-beta T cell", "score_mtorc1_noncc", "primary"),
    ("yazar", "regulatory T cell", "score_mtorc1_noncc", "primary"),
    ("yazar", "CD14-positive monocyte", "score_mtorc1_noncc", "primary"),
    ("psychad", "EN_L2_3_IT", "score_mtorc1_noncc", "primary"),
    ("psychad", "OPC", "score_mtorc1_noncc", "primary"),
    ("psychad", "Astro", "score_mtorc1_noncc", "primary"),
    ("psychad", "Micro", "score_mtorc1_noncc", "primary"),
    ("psychad", "Endo", "score_mtorc1_noncc", "primary"),
    ("psychad", "VLMC", "score_mtorc1_noncc", "primary"),
    ("psychad", "IN_LAMP5_LHX6", "score_mtorc1_noncc", "primary"),
    ("hbcc", "L2/3 intratelencephalic projecting glutamatergic neuron", "score_mtorc1_noncc", "primary"),
    ("mssm", "L2/3 intratelencephalic projecting glutamatergic neuron", "score_mtorc1_noncc", "primary"),
    ("tms", "All_cells", "score_mtorc1_noncc", "primary"),
    ("worm", "Neuron", "score_mtorc1_noncc_primary", "primary"),
    ("worm", "Muscle", "score_mtorc1_noncc_primary", "primary"),
    ("worm", "Pharynx", "score_mtorc1_noncc_primary", "primary"),
    ("fly", "Johnston organ neuron", "score_mtorc1_noncc_primary", "primary"),
    ("fly", "gamma Kenyon cell", "score_mtorc1_noncc_primary", "primary"),
    ("fly", "outer photoreceptor cell", "score_mtorc1_noncc_primary", "primary"),
    ("fly", "indirect flight muscle", "score_mtorc1_noncc_primary", "primary"),
]


def verify_psychad_headlines(R: Path, verdicts: pd.DataFrame) -> int:
    """Verify the PsychAD headlines from the committed by-sex aggregate."""
    import sys

    if str(REPO) not in sys.path:
        sys.path.insert(0, str(REPO))
    from scripts.run_mtor_stats import psychad_rows_from_aggregate

    bysex = R / "mtor-scores-psychad-aggregate-by-sex.csv"
    if not bysex.exists():
        raise FileNotFoundError(
            f"missing {bysex}. The PsychAD headlines need the committed "
            "by-sex aggregate; see data/README.md.")
    all_rows, _ = psychad_rows_from_aggregate(bysex)
    rebuilt = {(r["cell_type"], r["score_set"], r["sensitivity"]): r for r in all_rows}
    fails = 0
    for arm, ct, score, sens in HEADLINES:
        if arm != "psychad":
            continue
        vrows = verdicts[(verdicts["arm"] == arm) & (verdicts["cell_type"] == ct)
                         & (verdicts["score_set"] == score) & (verdicts["sensitivity"] == sens)]
        assert len(vrows) == 1, (arm, ct, len(vrows))
        v = vrows.iloc[0]
        r = rebuilt[(ct, score, sens)]
        for lab in ("young", "mature", "old"):
            if abs(r[f"mean_{lab}"] - v[f"mean_{lab}"]) > 1e-9 or int(r[f"n_{lab}"]) != int(v[f"n_{lab}"]):
                print("MEAN/N MISMATCH", arm, ct, lab, r[f"mean_{lab}"], v[f"mean_{lab}"],
                      r[f"n_{lab}"], v[f"n_{lab}"])
                fails += 1
        if abs(r["diff_old_vs_young"] - v["diff_old_vs_young"]) > 1e-6 or abs(r["p_old_vs_young"] - v["p_old_vs_young"]) > 1e-6:
            print("CONTRAST MISMATCH", arm, ct, r["diff_old_vs_young"], v["diff_old_vs_young"],
                  r["p_old_vs_young"], v["p_old_vs_young"])
            fails += 1
        print(f"OK {arm} {ct}: old-young diff {r['diff_old_vs_young']:+.4f} "
              f"p {r['p_old_vs_young']:.4g} (verdict {v['verdict']})")
    return fails


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--results-dir", default=None,
                        help="directory holding the score tables and verdicts "
                             "(default: MTOR_RESULTS_DIR env, else this repo's results/)")
    args = parser.parse_args()
    R = resolve_results_dir(args)

    verdicts = pd.read_csv(R / "mtor-verdicts.csv")
    fails = 0
    for arm, ct, score, sens in HEADLINES:
        if arm == "psychad":
            continue
        sc = pd.read_csv(R / f"mtor-scores-{arm}.csv")
        sub = sc[sc["cell_type"] == ct].copy()
        if arm == "tms":
            sub = sub[sub["cohort"] == "TMS_Heart_and_Aorta"] if ct == "All_cells" else sub
        vrows = verdicts[(verdicts["arm"] == arm) & (verdicts["cell_type"] == ct)
                         & (verdicts["score_set"] == score) & (verdicts["sensitivity"] == sens)]
        if arm == "tms" and ct == "All_cells":
            vrows = vrows[vrows["cohort"] == "TMS_Heart_and_Aorta"]
        assert len(vrows) == 1, (arm, ct, len(vrows))
        v = vrows.iloc[0]
        bins = ["mature30", "mature50", "old70"] if arm == "fly" else ["young", "mature", "old"]
        labels = ["young", "mature", "old"]
        for b, lab in zip(bins, labels):
            m = sub.loc[sub["age_bin"] == b, score].mean()
            n = int((sub["age_bin"] == b).sum())
            if abs(m - v[f"mean_{lab}"]) > 1e-9 or n != int(v[f"n_{lab}"]):
                print("MEAN/N MISMATCH", arm, ct, b, m, v[f"mean_{lab}"], n, v[f"n_{lab}"])
                fails += 1
        d = sub[sub["age_bin"].isin(bins)].copy()
        X = pd.DataFrame({"const": np.ones(len(d))}, index=d.index)
        for b in bins[1:]:
            X[f"bin_{b}"] = (d["age_bin"] == b).astype(float)
        if arm in ("gao", "yazar", "hbcc", "mssm", "fly"):
            male = (d["sex"].astype(str).str.lower() == "male").astype(float)
            if male.nunique() > 1:
                X["sex_male"] = male.to_numpy()
        fit = sm.OLS(d[score].to_numpy(float), X.to_numpy(float)).fit()
        diff = fit.params[2]
        p = fit.pvalues[2]
        if abs(diff - v["diff_old_vs_young"]) > 1e-6 or abs(p - v["p_old_vs_young"]) > 1e-6:
            print("CONTRAST MISMATCH", arm, ct, diff, v["diff_old_vs_young"], p, v["p_old_vs_young"])
            fails += 1
        print(f"OK {arm} {ct}: old-young diff {diff:+.4f} p {p:.4g} (verdict {v['verdict']})")

    fails += verify_psychad_headlines(R, verdicts)

    # Hand-check Gao BH q values for the primary noncc family.
    g = verdicts[(verdicts["arm"] == "gao") & (verdicts["sensitivity"] == "primary")
                 & (verdicts["score_set"] == "score_mtorc1_noncc") & (verdicts["status"] == "TESTED")]
    p = g["p_old_vs_young"].to_numpy(float)
    m = len(p)
    order = np.argsort(p)
    ranked = p[order] * m / (np.arange(m) + 1)
    q = np.minimum.accumulate(ranked[::-1])[::-1]
    expected = np.empty(m)
    expected[order] = np.minimum(q, 1.0)
    got = g["q_old_vs_young"].to_numpy(float)
    assert np.allclose(got, expected, rtol=1e-9, atol=1e-12), (got, expected)
    print("OK Gao BH q hand-check:", dict(zip(g["cell_type"], np.round(got, 4))))

    # Gao no_encode cardiomyocyte check.
    sc = pd.read_csv(R / "mtor-scores-gao.csv")
    cm = sc[(sc["cell_type"] == "Cardiomyocyte") & (sc["study"] != "ENCODE v4 (Snyder)")]
    v = verdicts[(verdicts["arm"] == "gao") & (verdicts["cell_type"] == "Cardiomyocyte")
                 & (verdicts["sensitivity"] == "no_encode")].iloc[0]
    for b in ("young", "mature", "old"):
        assert int((cm["age_bin"] == b).sum()) == int(v[f"n_{b}"]), (b, (cm["age_bin"] == b).sum(), v[f"n_{b}"])
        assert abs(cm.loc[cm["age_bin"] == b, "score_mtorc1_noncc"].mean() - v[f"mean_{b}"]) < 1e-9
    print("OK Gao no-ENCODE cardiomyocyte bins:", {b: int((cm['age_bin'] == b).sum()) for b in ("young", "mature", "old")})

    print("FAILURES:", fails)
    assert fails == 0
    print("ALL HEADLINE NUMBERS VERIFIED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
