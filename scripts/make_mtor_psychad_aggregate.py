"""Aggregate the PsychAD donor-level mTOR scores for commit.

The donor-level file results/mtor-scores-psychad.csv is controlled
access under the AD Knowledge Portal data use agreement and must never
be committed (see .gitignore). This script collapses it to two
aggregate tables, both safe to commit because they hold only group
means, standard deviations, and donor counts, with no donor
identifiers:

1. results/mtor-scores-psychad-aggregate.csv: per cell type, age bin,
   and control group. This is the summary form the report cites.
2. results/mtor-scores-psychad-aggregate-by-sex.csv: per cell type,
   age bin, control group, and sex. This is the form the stats use:
   it rebuilds the sex-adjusted OLS contrasts, standard errors, p
   values, and verdicts exactly (see scripts/run_mtor_stats.py
   psychad_rows_from_aggregate). The first table alone cannot do that,
   because it has no sex breakdown; its unadjusted recomputation flips
   two primary verdicts (Endo and PC, from declining to flat).

A single-donor group has standard deviation 0.0 in the by-sex table,
because one donor has no within-group variance; the (n-1) term is 0.

This script is a utility, not on the default reproduction path: the
stats read the committed aggregates, and this script only runs when a
user supplies the donor-level file separately.

Run from the repo root:
  python -m scripts.make_mtor_psychad_aggregate --input results/mtor-scores-psychad.csv
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

REPO = Path(__file__).resolve().parents[1]
SCORES = [
    "score_mtorc1_full",
    "score_mtorc1_noncc",
    "score_mtorc1_cc",
    "score_pi3k_akt_mtor",
    "score_glycolysis",
    "score_oxphos",
    "score_fatty_acid",
]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default=None,
                        help="donor-level PsychAD score file (default: "
                             "MTOR_PSYCHAD_INPUT env, else results/mtor-scores-psychad.csv)")
    parser.add_argument("--results-dir", default=None,
                        help="directory receiving the aggregate tables "
                             "(default: this repo's results/)")
    args = parser.parse_args()
    import os

    if args.input:
        donor_path = Path(args.input)
    elif "MTOR_PSYCHAD_INPUT" in os.environ:
        donor_path = Path(os.environ["MTOR_PSYCHAD_INPUT"])
    else:
        donor_path = REPO / "results" / "mtor-scores-psychad.csv"
    if not donor_path.exists():
        print(f"missing donor-level PsychAD file: {donor_path}", file=sys.stderr)
        print("This file is controlled access under the AD Knowledge Portal "
              "data use agreement and is not in the repo. Supply it with "
              "--input to build the aggregates, or use the committed "
              "aggregate tables in results/ instead.", file=sys.stderr)
        return 1
    results_dir = Path(args.results_dir) if args.results_dir else REPO / "results"
    results_dir.mkdir(parents=True, exist_ok=True)
    frame = pd.read_csv(donor_path)
    rows = []
    for (cell_type, age_bin, control), sub in frame.groupby(["cell_type", "age_bin", "control"]):
        present = sub[sub["present"] == True]  # noqa: E712
        row = {
            "cell_type": cell_type,
            "age_bin": age_bin,
            "control": int(control),
            "n_donors": len(sub),
            "n_present": len(present),
            "mean_library": (float(present["library"].mean()) if len(present) else float("nan")),
        }
        for score in SCORES:
            row[f"mean_{score}"] = float(present[score].mean()) if len(present) else float("nan")
            row[f"sd_{score}"] = float(present[score].std(ddof=1)) if len(present) > 1 else float("nan")
        rows.append(row)
    out = pd.DataFrame(rows).sort_values(["cell_type", "control", "age_bin"])
    path = results_dir / "mtor-scores-psychad-aggregate.csv"
    out.to_csv(path, index=False)
    print(f"wrote {path} ({len(out)} rows)")
    # By-sex form: the stats input. A single donor has sd 0.0 (see docstring).
    bysex_rows = []
    present_all = frame[frame["present"] == True].copy()  # noqa: E712
    present_all["sex_bin"] = present_all["sex"].astype(str).str.lower()
    for (cell_type, age_bin, control, sex), sub in present_all.groupby(
            ["cell_type", "age_bin", "control", "sex_bin"]):
        row = {
            "cell_type": cell_type,
            "age_bin": age_bin,
            "control": int(control),
            "sex": sex,
            "n_present": len(sub),
            "mean_library": float(sub["library"].mean()),
        }
        for score in SCORES:
            row[f"mean_{score}"] = float(sub[score].mean())
            row[f"sd_{score}"] = float(sub[score].std(ddof=1)) if len(sub) > 1 else 0.0
        bysex_rows.append(row)
    bysex = pd.DataFrame(bysex_rows).sort_values(["cell_type", "control", "age_bin", "sex"])
    bysex_path = results_dir / "mtor-scores-psychad-aggregate-by-sex.csv"
    bysex.to_csv(bysex_path, index=False)
    print(f"wrote {bysex_path} ({len(bysex)} rows)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
