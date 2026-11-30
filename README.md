# Agescape paper 2: translation and mechanism of aging signatures

Agescape paper 2 asks two questions that follow from Agescape paper 1.
Paper 1 (github.com/Abolfazl-Alipour/agescape) asks whether aging runs
one uniform transcriptional program and finds it does not: fraction
shifts and expression changes are local and cell type dependent. Paper 2
asks whether the mouse aging signatures translate to human, and whether
the mTOR growth program stays on with age.

## Independence

This repo stands alone. It does not read the paper 1 repo, its
results, its data directory, or any absolute machine path. Every script
takes its data location from a command-line argument or an environment
variable, with a default that points inside this repo. The stats, the
verdicts, and the headline checks reproduce from the committed tables
alone. The only step that needs external files is re-scoring the raw
single-cell data, and that step takes a data root and fails with a
clear list of the missing files when the data are absent. See
"Independence changes" below for every hardcoded path that was
removed or parameterized.

## Scope

1. Mouse-to-human transport: does the mature-to-old mouse signature
   (P1m) appear in mature-to-old human cells? This is Agescape
   Appendix D. To be ported here.
2. mTOR hyperfunction trajectory test: does the mTORC1 target-gene
   program stay on, rise, or switch off from young to old, per cell
   type, across 8 datasets? Complete Nov 29, 2026. Report:
   reports/followup-mtor-trajectory.md. Design:
   docs/mtor-trajectory-test-design.md.

## mTOR verdict

The RNA test does not falsify hyperfunction as a whole. The mTORC1
target-gene program rises with age in blood (Yazar: 17 of 18 types
rise, 13 significantly; of the 16 primary blood types, all 16 rise and
12 significantly; naive CD4 plus 0.0617, q 4.6e-07) and in fly (78 of
86 tested types rise, 52 significantly), and stays flat at the young
growth level in human brain neurons and glia (PsychAD primary: 7 rise,
17 flat, 3 decline of 27 cell types) and in heart muscle (Gao
cardiomyocyte flat: 20 young, 53 mature, 42 old donors; old against
young diff minus 0.1062, q 0.2386). It switches off only in vascular
and heart stromal cells: PsychAD endothelial (minus 0.2375), pericyte
(minus 0.2199), and vascular leptomeningeal cells (minus 0.4842)
decline below young levels, and Gao endocardial cells (minus 0.1854),
fibroblasts (minus 0.1637), and lymphatic endothelial cells (minus
0.2435) decline (all q 0.0357; the Gao declines lose significance
without the ENCODE donors). Mouse and worm arms are inconclusive
(mouse cardiomyocytes untestable with 1 donor per bin; worm declines
rest on a platform confounded day 1 reference). RNA is a proxy for
mTOR protein activity (phosphorylation), not a direct read of it.
Status: emerging evidence.

## Contents

1. reports/followup-mtor-trajectory.md: the full report, 15 sections.
2. docs/mtor-trajectory-test-design.md: the test design.
3. results/mtor-inventory.md: dataset inventory, all datasets evaluated
   A to Z.
4. results/mtor-verdicts.csv: 628 rows, one verdict per unit (primary
   and sensitivity).
5. results/mtor-stats-all.csv: 3,152 rows, every score column by unit.
6. results/mtor-scores-{gao,yazar,hbcc,mssm,tms,worm,fly}.csv: per donor
   per cell type scores (1,199; 9,682; 1,349; 2,795; 969; 139; 2,378
   rows).
7. results/mtor-scores-psychad-aggregate.csv: 189 rows, PsychAD
   aggregate (per cell type, age bin, and control group).
8. results/mtor-scores-psychad-aggregate-by-sex.csv: 351 rows, PsychAD
   aggregate split by sex. This is the table the stats use.
9. results/mtor-geneset-*.csv and *.gmt, results/mtor-diopt-raw-v9.1.json,
   results/mtor-geneset-preparation-summary.json,
   results/mtor-prepare-genesets.py: MSigDB Hallmark gene sets and
   ortholog mappings.
10. data/README.md: raw data layout, sources, and accession numbers.
11. data/donor-tables/gao-donors.csv (299 donors screened, 117
    included as primary) and yazar-donors.csv (981 donors): the donor
    metadata the trajectory scoring reads.
12. scripts/: scoring library, drivers, stats, verification, PsychAD
    aggregate builder.
13. tests/test_mtor_trajectory.py: 14 tests.
14. .gitignore: keeps the PsychAD donor-level file out of the repo.

## How to reproduce

Run from the repo root.

1. Environment. Python 3.10 or later. Packages: pandas, numpy, scipy,
   statsmodels, pytest. The original run used the agescape conda env
   on Beast. A minimal venv with those packages reproduces steps 2 to
   4 below. Step 5 also needs h5py and rdata (the Python package that
   reads R RDS files; no R install needed). Create it with:
   python -m venv .venv && .venv/bin/pip install pandas numpy scipy
   statsmodels pytest h5py rdata
2. Stats and verdicts. Rebuild results/mtor-stats-all.csv and
   results/mtor-verdicts.csv from the committed score tables:
   python -m scripts.run_mtor_stats
   It reads results/ by default; set MTOR_RESULTS_DIR to point it
   elsewhere. The PsychAD arm rebuilds from the committed by-sex
   aggregate. The verdicts must match the committed file exactly.
3. Tests. python -m pytest tests/test_mtor_trajectory.py
   All 14 tests pass. One of them
   (test_psychad_verdicts_reproduced_from_aggregate) proves the by-sex
   aggregate rebuilds all 54 committed PsychAD verdict rows exactly.
4. Headline verification. python scripts/mtor_verify_headlines.py
   Recomputes the headline numbers from the score tables and checks
   the Gao BH hand-check and the Gao no-ENCODE check.
5. Optional: trajectory scoring from raw data. Supply a data root
   with the layout in data/README.md, then:
   python -m scripts.run_mtor_trajectory --arm all --data-root <path>
   Or set MTOR_DATA_ROOT=<path> and run without --data-root. With no
   data root, the runner prints the missing files for each arm and
   exits non-zero; it never falls back to any other machine's paths.
   The PsychAD arm also verifies the RDS MD5 before scoring.

## What this repo does NOT contain, and why

1. Raw single-cell matrices (h5ad and RDS files, about 160 GB total).
   They are too large to commit. data/README.md lists each file, its
   source and accession number, and its expected path under the data
   root.
2. The PsychAD donor-level score file results/mtor-scores-psychad.csv
   (7,668 rows, 1.9 MB). It is controlled access under the AD Knowledge
   Portal data use agreement and must never be committed. Only the two
   aggregate tables (items 7 and 8 in Contents) are in this repo. See
   "PsychAD aggregates" below.
3. Anything from paper 1. The transport analysis is not ported yet,
   and no paper 1 file, result, or data path is read by any script
   here.

## PsychAD aggregates

The committed PsychAD input is not the donor-level file but two
aggregate tables with no donor identifiers.

1. The plain aggregate (189 rows: per cell type, age bin, and control
   group) reproduces the bin means and donor counts exactly, but its
   unadjusted recomputation flips 2 of the 27 primary verdicts:
   endothelial and pericyte go from declining (committed q 0.0478)
   to flat (aggregate q 0.0667), because the committed fit is
   sex-adjusted and the plain aggregate has no sex breakdown. Those
   two are headline vascular falsification cases, so the plain
   aggregate alone is not enough.
2. The by-sex aggregate (351 rows: per cell type, age bin, control,
   and sex, with donor counts, score means, and standard deviations)
   rebuilds the sex-adjusted OLS exactly: means to about 1e-15,
   contrasts to about 3.5e-15, p values to about 4e-14, q values to
   about 3.2e-14, and all 54 PsychAD verdict rows (27 primary plus 27
   all-donor). scripts/run_mtor_stats.py uses the by-sex aggregate
   whenever the donor-level file is absent, and the test suite pins
   this reproduction.
3. One gap the aggregate cannot close: the age slope (slope_per_year,
   slope_se, slope_p) and the per-bin cell counts cannot be rebuilt
   from an aggregate, so those columns are blank for PsychAD in the
   reproduced stats file. No verdict depends on them. The slope is a
   diagnostic only.
4. scripts/make_mtor_psychad_aggregate.py rebuilds both aggregate
   tables from the donor-level file when a user supplies it
   separately (for example --input <path>). It is a documented utility,
   not on the default reproduction path: the reproduction in step 2
   above never runs it.

## Independence changes

Every hardcoded agescape or Beast path in the ported scripts was
removed or parameterized on 2026-11-30. The list:

1. scripts/mtor_scoring.py: DATA_ROOT was the absolute path
   /home/reza/projects/agescape-revision-data. It now comes from the
   MTOR_DATA_ROOT environment variable, defaulting to this repo's
   data/ directory. Added require_data_file(), which raises a clear
   error naming the file and its source when an input is missing.
2. scripts/run_mtor_trajectory.py: donor tables were read from the
   agescape results/ directory; the PsychAD RDS, TMS, worm, fly,
   HBCC, and MSSM inputs were read from absolute Beast paths. All
   now read under the data root (CLI --data-root, or MTOR_DATA_ROOT,
   default this repo's data/). The donor tables are vendored at
   data/donor-tables/. Added arm_inputs(), which lists every raw input
   per arm with its source, and a preflight that skips an arm with a
   clear message listing every missing file and exits non-zero if any
   arm was skipped.
3. scripts/run_mtor_stats.py: results directory was hardcoded to the
   agescape results/ path. It now takes --results-dir (or
   MTOR_RESULTS_DIR, default this repo's results/). Added
   psychad_rows_from_aggregate(), which rebuilds the PsychAD stats
   from the committed by-sex aggregate when the donor-level file is
   absent, using group-summary OLS (_ols_from_group_summaries,
   _pooled_bin_sd, _combine_control_groups). The BH and verdict
   assignment were factored into apply_bh_and_verdicts(), shared by
   the main run and the test.
4. scripts/mtor_verify_headlines.py: results directory was hardcoded
   to /home/reza/projects/agescape-revision/results. It now takes
   --results-dir (or MTOR_RESULTS_DIR, default this repo's
   results/). PsychAD headlines verify from the by-sex aggregate;
   other arms still verify from the committed donor-level score CSVs
   with statsmodels OLS.
5. scripts/make_mtor_psychad_aggregate.py: input was the agescape
   donor-level file path. It now takes --input (or MTOR_PSYCHAD_INPUT)
   and --results-dir, and exits with a clear error when the
   donor-level input is missing, explaining the file is excluded by
   data-use terms. It now writes both aggregate tables (the 189-row
   form and the 351-row by-sex form, with sd 0.0 for single-donor
   groups).
6. results/mtor-prepare-genesets.py: repo path was hardcoded to
   /home/reza/projects/agescape-revision and the Yazar and Gao paths
   to absolute Beast paths. The repo path now comes from MTOR_REPO
   (default this script's repo root) and the raw paths from
   MTOR_DATA_ROOT. Added a preflight that fails clearly if the
   reference inputs are absent, before any network fetching. The
   docstring now states it is a provenance record, not on the
   reproduction path: the gene sets it builds are committed in
   results/.
7. tests/test_mtor_trajectory.py: test_score_table_row_counts
   expected the excluded PsychAD donor-level file (7,668 rows). It
   now checks the committed aggregate (189 rows) and asserts the
   aggregate holds no donor_id column. Added
   test_psychad_verdicts_reproduced_from_aggregate, which proves the
   by-sex aggregate rebuilds all 54 committed PsychAD verdict rows
   exactly (means, donor counts, contrasts, p, q, verdict).
8. Verification: the stats reproduction, the 14 tests, and the
   headline check were run from a clean copy of this repo with no
   agescape paths reachable and the data-root variables unset. The
   verdicts match the committed file exactly; the only differences
   are the PsychAD slope and cell-count columns, which are blank by
   design (see "PsychAD aggregates", item 3). The trajectory runner
   with no data root exits non-zero with the missing-file list.

## Status

1. mTOR trajectory test: complete Nov 29, 2026 (branch
   mtor-trajectory-test, commit
   04bb3da47907ae266ad22fd34d36c36acddae37d, in the agescape repo).
   The test suite passed on Beast before the split (the full agescape
   suite: 243 passed, 1 skipped, including the 13 mTOR tests). This
   repo adds the 14th test (the PsychAD aggregate reproduction test)
   and passes all 14 in a clean setting with no agescape paths.
2. Transport: to be ported from Agescape Appendix D.
3. Phospho-proteomics validation: planned. Protein level mTOR activity
   (phosphorylation of S6K and 4E-BP, the direct mTORC1 targets) per
   cell type would test the claim directly.

## Paper 1

Agescape paper 1: github.com/Abolfazl-Alipour/agescape. Manuscript of
record: report/plos-one/final-plos-one.tex, master head 2fab807. The
Google Doc is the working copy for paper 1. This repo is paper 2 only.
