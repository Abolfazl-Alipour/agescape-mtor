# Paper 2 production document

Date 2026-11-30. Status: PARKED. The repository is finished. This document is the production record for paper 2. Nothing in it is a submission. Reza decides when to unpark it.

## 1. The repository (finished)

1. URL: https://github.com/Abolfazl-Alipour/agescape-mtor. Public. Default branch main. Head commit da4c3ee957d717a752bf3d371bcc10a347ef2596 (da4c3ee). 50 files, in 5 push commits plus the initial commit. This document is file 50.
2. Contents: README.md (reproduction commands, independence statement, what the repo does not contain), data/README.md (raw data layout, every source and accession number), data/donor-tables/ (Gao and Yazar donor tables), docs/mtor-trajectory-test-design.md, reports/followup-mtor-trajectory.md (203 lines), results/ (score tables per arm, mtor-stats-all.csv with 3,152 rows, mtor-verdicts.csv with 628 rows, gene sets, DIOPT ortholog map, inventory), scripts/ (5 scripts), tests/test_mtor_trajectory.py (14 tests).
3. Verification, done in a clean room with no agescape paths reachable: the stats reproduce the committed verdicts exactly from the committed tables alone; all 14 tests pass; all headline numbers verify; zero hardcoded agescape or Beast paths remain in live code; the PsychAD donor-level file is absent (aggregate only, 189 rows, plus a 351-row by-sex aggregate).
4. What the repo does NOT contain, and why: the raw single-cell matrices (about 160 GB total, fetch separately per data/README.md); the PsychAD donor-level file (excluded by data-use terms); the PsychAD age-slope columns (they cannot be rebuilt from an aggregate, so they are blank for the 54 PsychAD verdict rows and 378 PsychAD stats rows; no verdict depends on them).

## 2. What paper 2 is

1. Question: do mouse aging signatures translate to human, and does the developmental growth program stay on after maturity?
2. Working title, for Reza to change: "Mouse aging signatures do not transport to human, but the mTOR growth program stays on in neurons, heart, and blood."
3. Two parts. Transport, moved from Agescape paper 1 Appendix D: the cleaned mature-to-old mouse signature P1m (1,914 genes, derived in paper 1) does not transport to human. mTOR trajectory test, branch mtor-trajectory-test, commit 04bb3da: the mTOR target-gene program stays on or rises with age in blood, fly brain, and human brain neurons and heart muscle, and switches off only in vascular and heart stromal cells.
4. mTOR is mechanistic target of rapamycin. It is a protein complex that senses nutrients and drives cell growth. The test reads the MSigDB Hallmark mTORC1 signaling gene set (200 genes, 182 non-cell-cycle genes as the primary readout). RNA is a proxy for mTOR protein activity, not a direct read of it. Activity is set by phosphorylation, so RNA cannot falsify the theory itself.

## 3. Key numbers paper 2 carries

1. Transport, core 48 units: P1m passes both tests in 2 units. Both are microglia. Both are negative in direction. Both-pass means a unit passes the composite test and beats the matched random-gene null.
2. Transport, follow-ups: Yazar blood 2 of 17 both-pass, both negative. Perez blood 6 of 10 both-pass, all negative. Gao heart 0 of 14. HRCA retina 0 of 144. GTEx bulk Track 1: 5 of 47 both-pass, all negative. GTEx whole blood: 1 of 1 positive. Retinal pigment epithelium: 1 both-pass, negative.
3. Transport, total: 17 both-pass units. 16 are negative. 1 is positive, GTEx whole blood only. No positive-direction single-cell transport exists anywhere.
4. Held-out validation: all 26 cross-organ slopes are positive. Median slope is 0.160. 22 of 26 pass the calibrated empirical test. 0 of 26 pass the strict both-tests bar. Donor split gives 32 of 32 direction matches.
5. mTOR, Gao heart: cardiomyocyte is flat. Donors 20 young, 53 mature, 42 old. Means 0.9958, 0.9529, 0.8968. Old against young difference minus 0.1062, q 0.2386. Three stromal types decline: endocardial minus 0.1854, fibroblast minus 0.1637, lymphatic endothelial minus 0.2435, all q 0.0357. They lose significance without ENCODE donors.
6. mTOR, Yazar blood: 17 of 18 rising, 13 significantly. None declines. Naive CD4 plus 0.0617, q 4.6e-07. Central memory CD8 plus 0.1026, q 3.8e-05.
7. mTOR, PsychAD brain: 251 controls, 27 types tested. 7 rise, 17 flat, 3 decline. No primary neuron or glia type declines. OPC is the only significant rise, plus 0.0803, q 0.0478. OPC is oligodendrocyte precursor cell. Three vascular types decline: endothelial minus 0.2375, pericyte minus 0.2199, vascular leptomeningeal minus 0.4842.
8. mTOR, HBCC and MSSM brain: both agree with PsychAD. All neuron types are flat. Neither arm has a declining neuron type. Both share donors with PsychAD, so they are not independent tests.
9. mTOR, TMS mouse: exploratory only. 55 tested, 39 flat, 15 rising trends, 1 declining. Cardiomyocyte is untestable, 1 donor per bin. The only declining unit is kidney fenestrated cell, minus 0.1854, q 0.0206.
10. mTOR, worm: exploratory only. 9 tested, 5 flat, 3 declining, 1 rising trend. Neuron is flat. Muscle, hypodermis, and germline decline against day 1 only. They do not decline against day 6. Day 1 is platform confounded. ARSC is flat, minus 0.0737, q 0.5244. ARSC is age-related stressed cells.
11. mTOR, fly AFCA: 86 tested, 78 rising, 6 flat, 2 declining. 52 of the 78 rising are significant. Head neurons rise from 30 to 70 days. There is no young bin, so fly cannot falsify cleanly.
12. mTOR, overall verdict: the RNA test does not falsify hyperfunction as a whole. It falsifies the program for specific vascular and heart stromal cell types only. Epistemic status: emerging evidence.

## 4. What still needs to be produced

1. Abstract, new. Plain English, theory grounded. Draft sentence: "The mTOR growth program stays on with age in blood, brain neurons, and heart muscle, and switches off only in blood-vessel and heart stromal cells." The abstract must also carry the transport verdict.
2. Introduction, new. It frames two questions: translation failure and the growth program. It cites paper 1 as the source of P1m and the hierarchy. It states the hyperfunction prediction plainly before the results.
3. Methods, partly new. Transport Methods move from paper 1. mTOR Methods are new: the Hallmark mTORC1 gene set and the 182-gene non-cell-cycle split, ortholog mapping by DIOPT, age bins, the scoring rule, the verdict rules, and the BH families. P1m derivation is summarized and cited to paper 1, not repeated.
4. Results, partly new. Transport Results move from Appendix D into the main Results. mTOR Results are new: one subsection per arm, plus a synthesis subsection. The synthesis states the combined verdict: translation fails, but the growth program stays on in neurons, heart muscle, and blood.
5. Discussion, new. It covers what the combined result means for hyperfunction and for cross-species translation. It covers the vascular and stromal falsification. It states the RNA proxy limit plainly. It states the phospho gap from section 6.
6. Figures, new. Figure 1: mTOR trajectory per arm, old against young differences with donor counts. Figure 2: transport, Figure D1 moved over. A summary figure is optional.
7. Supporting figures, new. They cover the supporting gene sets, the ENCODE sensitivity, the PsychAD all-donor sensitivity, and the worm day 6 reference check.
8. Limitations, new. RNA proxy, mouse exploratory, worm platform confound, fly no young bin, PsychAD aggregate only, shared brain donors.
9. Data Availability, Funding, Competing Interests, Ethics Statement, new. They adapt paper 1. Author is Abolfazl Alipour, sole author. Affiliation is Kavox Labs. Venue is bioRxiv first, same as paper 1. Journal is a separate call.
10. Branch merge. The mTOR branch (mtor-trajectory-test at 04bb3da, on top of master 2fab807) must merge to master before paper 2 submits, so every number traces to a script plus a file on master. The standalone repo already holds the work; the merge is about the agescape repo record.

## 5. Decisions still open

1. Paper 2 working title. The draft in section 2 is a starting point only.
2. Phospho route. Options are public re-analysis, a proteomics collaboration, a new experiment, or ship paper 2 on RNA alone with the proxy stated plainly. Status Nov 30: undecided, documented for now. Shortlist at goals/agescape-manuscript-submission/files/phospho-validation-shortlist-2026-11-30.md.
3. Venue for paper 2. BioRxiv first is the default, same as paper 1. The journal is open.
4. Merge the mTOR branch to master now, or keep it on its branch until paper 2 is built.
5. Paper 1 must ship first or at the same time as paper 2, or the cross-citations break. Paper 1 ships as-is after cuts (Appendix D, two Methods subsections, Figure D1 move out; hierarchy and Bayesian lines re-point to paper 2).
6. The deck splits too, when paper 2 is built. That is a later decision.

## 6. Known gaps

1. Phospho validation. This is the key gap. No phospho-proteomics data exists in the repo. No mTOR activity data exists in the repo. No public dataset can validate the cell-type claim, because every aging phosphoproteome found is bulk tissue. The re-analysis candidate for brain is PXD067618 (mouse brain, five ages, 29,225 phosphosites). Two checks come first: confirm the PRIDE project is public, and search its site table for RPS6KB1, EIF4EBP1, AKT1, and MTOR sites. If those sites are absent, the re-analysis stops there. Baar et al. 2016 already measured phosphorylated S6 and 4E-BP1 in mouse heart, liver, muscle, and fat and found aging does not raise mTOR signaling in most tissues, which matches the RNA test's flat heart result.
2. A powered mouse arm. TMS has 1 to 4 donors per bin. Sex is confounded with age. The 30-month bin is all male. Cardiomyocyte is untestable. To settle mouse, paper 2 needs a cohort with 6 or more donors per bin and balanced sex. No such cohort exists in the repo.
3. A clean worm arm. Day 1 is platform confounded. The declines vanish against day 6. To settle worm, paper 2 needs a run with matched platform across ages, or a different worm dataset.
4. A young fly bin. AFCA has 30, 50, and 70 days only. The 5-day cells belong to the separate FCA dataset and would confound dataset with age. A clean young-versus-old fly test needs one dataset that spans 5 to 70 days.
5. PsychAD donor-level access. The donor-level PsychAD score file is gitignored and stays on Beast under data-use terms. Only the 189-row aggregate is committed. Paper 2 can use the aggregate. Donor-level re-analysis stays on Beast.

## 7. Resume steps

1. Reza unparks paper 2 and picks the title, venue, and phospho route.
2. Write the new sections in section 4, in the Google Doc first (Doc-only order governs manuscript work).
3. Build Figure 1 (mTOR trajectories) and move Figure D1 over as Figure 2.
4. Merge the mTOR branch to master in the agescape repo.
5. Run the checker and a fresh review round, rebuild the package, and submit.

## 8. Source documents

1. Split plan: goals/agescape-manuscript-submission/files/two-paper-split-plan-2026-11-30.md.
2. Phospho shortlist: goals/agescape-manuscript-submission/files/phospho-validation-shortlist-2026-11-30.md.
3. Repo record: goals/agescape-manuscript-submission/hidden_files/paper2-repo.json.
4. mTOR report and design: in the repo, reports/followup-mtor-trajectory.md and docs/mtor-trajectory-test-design.md.
