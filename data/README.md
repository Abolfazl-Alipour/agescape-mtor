# Data layout

## Committed inputs (in this repo)

1. data/donor-tables/gao-donors.csv (299 donors screened, 117 included as
   primary). Donor metadata for the Gao heart cohort: donor id, study,
   age, sex, technology, region, and the included_primary flag. The flag
   is this test's own primary-inclusion rule (exact adult left ventricle
   donors), not a result of the uniformity paper. Source: the seven
   studies in the Gao heart meta-analysis (Chaffin 2022, Koenig 2022,
   Kuppe 2022, Penn, Sim 2021, Simonson 2023, ENCODE v4 Snyder).
2. data/donor-tables/yazar-donors.csv (981 donors). Donor metadata for
   the Yazar blood OneK1K cohort: donor id, age, sex, cell count, and
   pool number. Source: Yazar and colleagues 2022, OneK1K.

## Raw single-cell data (not in this repo)

The raw matrices are gigabytes and are not committed. They live under
the data root, which defaults to this repo's data/ directory and can be
set with --data-root on the trajectory runner or the MTOR_DATA_ROOT
environment variable. The runner checks every input before an arm runs
and reports each missing file with its source. Expected layout:

1. tmp_organs/organ17_gao_heart/GSE290367_integrated_RNA_adata.h5ad
   (about 103 GB). Gao heart integrated single-nucleus matrix. Source:
   GEO GSE290367 (William Gao and colleagues, Genome Biology 2026).
2. tmp_organs/hcata/yazar_1e44db10.h5ad (about 4.4 GB). Yazar blood
   OneK1K matrix. Source: Yazar and colleagues 2022, OneK1K cohort.
3. external/dlpfc-atlas/lifespan_pseudobulk.rds (about 539 MB).
   PsychAD DLPFC Lifespan Atlas pseudobulk, 284 donors, 27 cell types.
   Source: Synapse syn62064518 (atlas syn52396927). Controlled access
   under the AD Knowledge Portal data use agreement; request access
   through Synapse. MD5 aef628e7bc2e5134b790d98c6f57ec48 (checked by the
   runner before scoring).
4. human-h5ads/5c97eeeb-7e52-44b3-b010-b832b1f5424c.h5ad (about 14 GB).
   HBCC DLPFC matrix. Source: CELLxGENE Census slice 2025-11-08.
5. mssm.h5ad (about 36 GB). MSSM DLPFC matrix. Source: CELLxGENE
   Census slice 2025-11-08.
6. interim/m1-qc-cleaned-{Bladder,Heart_and_Aorta,Kidney,Limb_Muscle,
   Liver,Lung,Marrow,Spleen}.h5ad (about 754 MB for the 8 files).
   Tabula Muris Senis cleaned droplet matrices. Source: Tabula Muris
   Senis, Figshare release.
7. interim/worm-gao-integrated.h5ad (about 535 MB). Gao worm atlas
   integrated matrix. Source: GEO GSE229022 (Shihong Gao and
   colleagues, Nature Aging 2024); the GEO Seurat object is 8.2 GB.
8. raw/afca/afca-head.h5ad (about 1.7 GB) and raw/afca/afca-body.h5ad
   (about 1.6 GB). Aging Fly Cell Atlas matrices, log1p normalized.
   Source: GEO GSE218661.

## What the repo reproduces without the raw data

The committed score tables (results/mtor-scores-*.csv), the gene sets
(results/mtor-geneset-*), and the two PsychAD aggregates are enough to
reproduce the stats (results/mtor-stats-all.csv), the verdicts
(results/mtor-verdicts.csv), and every headline number, with no raw
data and no input from any other paper. See the README for the exact
commands. Re-scoring from raw counts is the only step that needs the
files above.

## PsychAD data use

The PsychAD donor-level score file (results/mtor-scores-psychad.csv,
7,668 rows) is controlled access and is never committed; it is
gitignored. Only two aggregate tables are committed:
results/mtor-scores-psychad-aggregate.csv (189 rows: per cell type,
age bin, and control group) and
results/mtor-scores-psychad-aggregate-by-sex.csv (351 rows: the same
split by sex). Neither holds donor identifiers. The by-sex table is
the one the stats use, because it rebuilds the sex-adjusted OLS
exactly; the plain table alone flips two primary verdicts (see the
README). The donor-level file stays on the machine that ran the
scoring and is never copied into this repo.
