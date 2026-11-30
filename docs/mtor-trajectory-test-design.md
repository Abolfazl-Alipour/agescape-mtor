# mTOR trajectory test of hyperfunction (design, prepared 2026-11-29)

Status update 2026-11-30: the run is complete (report
reports/followup-mtor-trajectory.md) and the test now lives in its own
standalone repo, agescape-mtor, where it runs with no input from the
uniformity paper. It is the core analysis of paper 2 (translation and
mechanism). Two design-stage numbers below were corrected by the
inventory before the run: PsychAD has 251 control donors, not 284
(284 is the total; 33 non-control donors are excluded), and HBCC and
MSSM are secondary arms, not primary (they share donors with PsychAD
and have thin young or old bins).

## Question
Does mTORC1 target-gene activity stay on, rise, or switch off from young to old?
Hyperfunction claims the growth program stays on after development. The test reads
mTORC1 activity through its own transcriptional target genes, not through the mTOR
gene itself and not through all developmental genes.

## Gene sets (MSigDB Hallmark, verified 2026-11-29)
1. Primary: HALLMARK_MTORC1_SIGNALING, 200 genes, "genes up-regulated through
   activation of mTORC1 complex" (Liberzon et al. 2015, PMID 26771021).
   Split into cell-cycle genes vs non-cell-cycle genes. The non-cell-cycle
   subset is the valid readout in post-mitotic cells; the cell-cycle subset
   tracks division, not mTOR, and is reported separately.
2. Supporting: HALLMARK_PI3K_AKT_MTOR_SIGNALING (105 genes); HALLMARK_GLYCOLYSIS,
   HALLMARK_OXIDATIVE_PHOSPHORYLATION, HALLMARK_FATTY_ACID_METABOLISM.
3. Mouse orthologs via the DIOPT v9.1 mapping committed here (results/mtor-geneset-mtorc1-mouse.csv; 184 of 200 Hallmark genes map to mouse one to one). The worm mapping is in results/mtor-geneset-mtorc1-worm.csv (187 of 200 map) and the fly mapping in results/mtor-geneset-mtorc1-fly.csv (153 of 200 map). The full preparation log is results/mtor-geneset-preparation-summary.json.

## Score
Per donor per cell type: mean log-normalized expression of the set (same
signature-score method as the transport test). Donor is the unit. OLS on age
plus age-group contrasts (young vs mature, mature vs old, young vs old).
BH correction within the family. Eligibility: 6 donors minimum for a slope. Units below that are exploratory with donor N stated.

## Age bins
1. Mouse TMS: young 3m, mature 18m, old 30m.
2. Human Yazar blood and Gao heart: young 20-39, mature 40-59, old 60+.
3. Worm Gao atlas: young day 1, mature day 6, old day 14.
4. Human brain PsychAD DLPFC Lifespan Atlas: young 20-39, mature 40-59, old
  60+. 251 control donors (284 total donors; 33 non-control excluded),
  27 cell types, pseudobulk per donor per cell type (Synapse syn52396927,
  syn62064518); 83 donors under 30; developmental donors under 20 exist
  but the primary young bin is 20-39. CORRECTION 2026-11-29: the young
  human brain baseline DOES exist in PsychAD; the paper's mature-only
  rule excluded it, but the transport analysis used the full range.
5. Human brain HBCC/MSSM/SEA-AD: HBCC HAS a young group, 24 donors ages
  20-29 (88 donors total, 64 mature 30+; verified 2026-11-29 from the Census
  donor tables, see results/mtor-inventory.md section 9). MSSM has a thin
  young group, 4 donors ages 20-30 (213 total, 209 mature). SEA-AD has ~1
  donor under 30 (age 29). CORRECTION 2026-11-29:
  the young human brain baseline exists in the PUBLIC cohorts too, not only
  in controlled PsychAD. CORRECTION 2026-11-30: HBCC and MSSM are
  secondary arms, not primary, because they share donors with PsychAD
  (131 of 134 HBCC donors and 103 of 214 MSSM donors) and HBCC has only
  10 old donors while MSSM has only 12 young donors.
6. Fly AFCA: mature 30d, old 50d and 70d only. No young in AFCA; the 5-day
  cells in the files belong to the separate FCA dataset and would confound
  dataset with age.

## Units
1. Mouse: kidney, lung, marrow, limb muscle, liver, spleen, bladder (dividing
  cells); heart cardiomyocytes (post-mitotic, THIN: 5 donors total, 1 young,
  3 mature, 1 old; exploratory only). NO mouse brain in our data.
2. Human Gao heart: cardiomyocytes (post-mitotic, 109 donors, 20-91; FEASIBILITY
  VERIFIED 2026-11-29 from results/followup-between-subject-gao-donors.csv:
  117 distinct cardiomyocyte donors, young 20-39: 20 donors (18 with >=20
  cells at >=1500 molecules), mature 40-59: 53 (52), old 60+: 44 (39); all
  well above the 6-donor minimum) plus fibroblasts, endothelial, smooth muscle.
3. Human Yazar blood: naive CD4/CD8, other T cells, B cells, monocytes, NK
  (dividing cells; young available).
4. Worm: Neuron, Muscle, Pharynx (post-mitotic; tissue-level; platform
  confounded with age, adjusted as a covariate as in v2).
5. Human brain PsychAD DLPFC (PRIMARY post-mitotic arm): glutamatergic
  neurons (L2/3, L5, L6), GABAergic interneurons (VIP, SST, PVALB, LAMP5),
  astrocytes, oligodendrocytes, OPCs, microglia. Young/mature/old all
  available. Controlled Synapse resource; the transport work already uses
  this pseudobulk, but the mTORC1 genes must be pulled from it.
6. Human brain HBCC DLPFC (secondary arm, public data): neurons,
  astrocytes, oligodendrocytes, microglia. 24 young donors ages 20-29 plus
  64 mature donors. MSSM DLPFC: same cell types, thin young group (4 donors
  ages 20-30). SEA-AD: mature vs old only (secondary).
7. Fly AFCA (secondary, mature to old only): brain neurons (post-mitotic) at
  30d vs 50d vs 70d. No young reference, so it cannot falsify cleanly; a
  decline from 30d to 70d is consistent with the program turning off but
  proves less. Fly orthologs of the Hallmark set needed (DIOPT; dTOR
  pathway conserved).
8. GTEx bulk EXCLUDED (cell-fraction shifts confound a bulk signature score).

## Three versions (per unit, old vs young is the decisive contrast)
Young is the growth level: the program is ON and building the body.
1. Rising: old above young AND above mature. Strong support.
2. Flat: old about equal to young (and to mature). Support. Program stayed
   at growth levels.
3. Declining: old significantly BELOW young. Falsifies hyperfunction for
   that cell type. Program turned off.
A decline from mature to old ALONE does not falsify. It falsifies only if
old falls below young, because the theory claims the program stays at growth
levels, not that it keeps rising (Blagosklonny: hyperfunction is often a
function not switched off, not necessarily increasing).

## Caveats
1. Still mRNA, not phosphorylation. This is the strongest RNA test available
  because it reads mTOR's own target genes: if mTORC1 were highly active,
  its targets should be up. A decline below young is a real problem for the
  theory, but a defender can still appeal to protein-level activity.
2. Mouse 30m all male (sex confound, as in v2).
3. Worm platform confounded with age.
4. PsychAD is a controlled Synapse resource; HBCC/MSSM are public cohorts.

## Execution
Run complete Nov 29, 2026. Report reports/followup-mtor-trajectory.md.
Test suite: 14 mTOR tests, run with python -m pytest
tests/test_mtor_trajectory.py. This repo is standalone: the stats, the
verdicts, and the headline checks reproduce from the committed tables
alone, with no input from the uniformity paper. The raw single-cell
data are not in the repo; see data/README.md for the layout and the
sources. This test is the core analysis of paper 2, not a manuscript
result of paper 1.
