# Hostile peer review, round 4

## Verdict

**Submission-ready, with one minor source-documentation cleanup still outstanding.** I found no remaining blocking or major manuscript error in the requested checks. The shared-peptide accounting is now internally consistent, the categorical conservation claim is gone, the formal checks pass, the references resolve, and the figures agree with their plotting data.

The author's blanket claim that every round-3 item is fixed is still not literally true throughout the supplied record. `sources/mtor-inventory.md:455` continues to list the already-closed Yazar identifier question under “Blockers and open items for Phase 2.” This does not change the manuscript's conclusion or any result, but it is residual internal contradiction, not a complete documentation repair.

Line numbers below refer to `sources/paper2-manuscript.md` unless another file is named. Counts and Benjamini-Hochberg (BH) adjustments were recomputed from the supplied CSVs. Crossref and GitHub checks were performed live.

## Blocking errors

**None.**

The round-3 blocking error is fixed at lines 85, 89, 147, and 295. In particular, line 89 no longer converts the shared Rptor S859/S863 peptide into an independently localized S859 result.

Recomputation from `xiao_proper_model.csv` gives:

- The file has **53 peptide-level rows and 46 gene-residue labels**. Recomputed BH q values match both supplied q columns with maximum absolute error **1.11e-16**.
- Raw BH gives **13 rows, 12 gene-residue labels, and 12 peptide-level measurements**. Those measurements are **11 unambiguous single-site measurements plus the shared Rptor S859/S863 measurement**.
- Normalized BH gives **12 rows, 11 gene-residue labels, and 11 peptide-level measurements**. Those are **10 unambiguous single-site measurements plus the shared Rptor measurement**.
- The genome-wide Bonferroni threshold is **0.05 / 17,449 = 2.8654937245687433e-06**. Exactly **five rows** pass, but they are **four measurements**: shared Rptor S859/S863 M2, independent Rptor S863 M1, Tsc2 S981, and Akt1s1 T247.
- Only **Rptor S863, Tsc2 S981, and Akt1s1 T247** have unambiguous site-specific support. Rptor S859_M2 and S863_M2 are identical throughout the model output: effect **+0.9692458709739863**, p = **3.49811105279915e-14**, raw q = **9.269994289917748e-13**. The independent S863_M1 row gives **+0.5073524230925038**, q = **3.4015025564788217e-06**.
- The shared Rps6 S236_M2 and S240_M2 rows are likewise identical throughout the model output. The text treats them as one measurement.
- The shared Rptor peptide rises in **11 of 11 regions** in `xiao_mtor_age_summary.csv`, matching line 89.

Lines 89 and 295 both say **eight trajectories: six single-site panels and two shared-peptide panels**. The prohibited phrases “8 phosphosites,” “eight headline sites,” and “four unique sites” are absent. Remaining bare site names are not hidden independence claims: line 81 describes the canonical Rps6 S240 readout generally, line 85 immediately discloses both shared peptides, line 91 discusses Mohallem's separate raw Rps6 S240 cross-check, and lines 89 and 147 explicitly call Rptor S859/S863 shared.

## Major issues

**None.**

The line-109 repair is numerically and conceptually adequate. From `figure1-data-primary-adj.csv`:

- Mouse TMS: **55 rows = 39 no-significant-difference + 15 rising + 1 declining**, hence **54/55 with no significant decline**.
- Human Gao, Yazar, PsychAD, HBCC, and MSSM combined: **98 rows = 71 no-significant-difference + 19 rising + 8 declining**, hence **90/98 with no significant decline**.
- Mouse plus human declines: **1 + 8 = 9**, as stated.

Line 109 now calls this a descriptive summary, not a conservation test, and discloses that no formal cross-species comparison was run. I found no replacement categorical conservation claim in the Discussion or Conclusions.

I also searched the title, headings, abstract, Results, Discussion, Conclusions, and figure legends for equality, persistence, and no-switch-off wording. No remaining result sentence converts non-significance into proof of equality, persistence, or a program that stays on. The “never switched off,” “stays high,” and “keeps running” statements at lines 21, 107, 125, and 127 are explicitly descriptions of hyperfunction theory, not reported findings. Lines 57, 61, and 287 expressly reject the equality interpretation.

## Minor issues

### 1. The inventory still lists the closed Yazar check as an open Phase-2 blocker

The three locations named in the fix claim now agree:

- Manuscript line 151 includes the two-age `1000_1001`/`1001_1002` example and self-pairs such as `151_151`.
- `followup-mtor-trajectory.md:76` contains the same evidence and concludes that one identifier equals one donor record.
- `mtor-inventory.md:145` says the check was resolved on Dec 5, 2026, and line 152 says it is closed.

But `mtor-inventory.md:449-455`, under “Blockers and open items for Phase 2,” still instructs the reader to “confirm that one donor_id value equals one person” and warns that the unit and donor counts may change. That directly conflicts with the dated closure at lines 145 and 152. Remove this open item or replace it with a dated pointer to the resolution. This is a minor documentation defect, not a reason to reopen the analysis.

No minor manuscript defect was found in the other requested checks.

## What the round-3 fixes got right

### 1. Title, wording, and formal constraints

- Line 1 has **25 whitespace-delimited words**, excluding the Markdown heading marker. It meets the hard cap exactly.
- No sentence in the title, main text, figure legends, or Supporting Information exceeds **25 words**. The reference list was excluded from sentence counting.
- No em dash or en dash was found. No unnumbered Markdown bullet list was found; Supporting Information remains numbered.
- Acronym expansion at first use passed for the checked terms, including ORCID, mTOR/mTORC1, MSigDB, GTEx, FDR, BH, MSSM, PBMC, ROPE, HDI, OLS, PI3K, OPC, HBCC, TMS, AFCA, RNAi, DRSC, DIOPT, PRIDE, PRAS40, MassIVE, ENCODE, ANOVA, DLPFC, GEO, DOI, and MD5.
- “Stays on” occurs **0 times**. The only remaining “flat” uses are the defined verdict label and its explicit non-equality warning at lines 57 and 287, plus the statistical term “near-flat priors” at line 171. The old result-level shorthand is gone.

### 2. The three trajectory denominators reconcile

- `mtor-verdicts.csv`: **628 rows = 224 rising + 191 no-significant-difference + 23 declining + 190 untestable**.
- `figure1-data-primary-adj.csv`: **248 tested primary-score rows = 113 rising + 121 no-significant-difference + 14 declining**.
- PRIMARY tier: **52 rows = 34 primary fits + 17 all-donor sensitivity fits + 1 no-ENCODE sensitivity fit**.
- Table S1 is byte-identical to the adjusted 248-row plotting CSV.

### 3. MD5 wording and values are correct

Line 205 correctly expands **Message-Digest Algorithm 5 (MD5)**. The Mohallem workbook at `/tmp/mohallem_mmc2_els.xlsx` has MD5 **`740bf863c41df3514a49da0555522e5d`**, matching the manuscript. I also downloaded the URL-named Xiao S5 workbook and obtained **`0caa35c542bbf113bf2348edcfdc2be9`**, matching line 205.

### 4. The Mohallem extractor works as shipped

I ran `python3 sources/extract_mohallem_total_protein.py` unchanged, using its default `/tmp` workbook path. It completed successfully and regenerated `mohallem_total_protein.csv` byte-identically. The before-and-after SHA-256 was **`d07d5a296a0aa4ab206d9b7667f3a88b11877381387081429d467448c05485a3`**.

The extractor also reproduced the workbook dimensions: STable2 **19,595** data rows, STable 5 **6,155**, and STable3 **3,006**. The output path is now next to the script rather than hard-coded under `/home/hatch`.

### 5. Table S2 provenance is repaired

`table-S2-transport-summary.csv:16` now cites `followup-mature-matched-p1m.md`, and line 17 cites `followup-mature-matched-p1m-pathways.md`. These match `transport-port-package-2026-12-05.md:245-246`.

### 6. All 27 references verify

- References **2 through 27** all resolved through Crossref. DOI, title, journal, year, and printed author sequence match the manuscript at the level cited, after normalizing capitalization and Crossref markup. No unresolved or invented DOI was found.
- Reference 1 is unpublished and therefore has no Crossref record to verify. Its repository citation does verify: `95eeefb` resolves to **`95eeefb0eb7a37411c4a78a889301a22dfbddbdc`**.
- At that commit, `results/followup-mature-p1m-genes.csv` exists and contains **1,914 data rows: 1,119 UP and 795 DOWN**. `reports/followup-mature-p1m-derivation.md` exists, and the companion title in `report/plos-one/final-plos-one.tex` matches reference 1.

## Figure verification

### Figure S1

The visible title says “shows no significant rise with age at the canonical readouts.” The setup gives 11 regions, wild-type males, n = 3 per region per age, pooled regional means, the 18-versus-3-month age-plus-region contrast, and the 53-row/46-label BH family. It explicitly says that Rps6 S236/S240 is one doubly phosphorylated peptide with two assignments, not two measurements. The Rps6 and Rptor panel labels also say “shared peptide.”

All eight five-age trajectories match `xiao_mtor_age_summary.csv`, and all displayed effects and q values match `xiao_proper_model.csv`:

| Panel | 6W, 3M, 6M, 12M, 18M means | Displayed model result |
|---|---|---|
| Rps6 S236/S240 shared | 15.57, 15.45, 15.45, 15.40, 15.37 | -0.09, q = 0.47 |
| Akt1s1 S213 | 15.73, 15.72, 15.79, 15.68, 15.75 | +0.04, q = 0.76 |
| Mtor S1849 | 11.40, 10.76, 10.72, 10.71, 10.78 | +0.01, q = 0.95 |
| Mtor S2069 | 11.55, 11.58, 11.60, 11.60, 11.67 | +0.08, q = 0.53 |
| Rptor S859/S863 shared | 13.76, 14.06, 14.49, 14.26, 15.03 | +0.97, q = 9.27e-13 |
| Tsc2 S981 | 11.48, 11.34, 11.76, 11.61, 12.06 | +0.72, q = 1.53e-07 |
| Tsc2 S664 | 14.61, 14.69, 14.67, 14.57, 14.11 | -0.58, q = 4.26e-05 |
| Akt1s1 T247 | 11.63, 11.79, 12.31, 11.80, 12.39 | +0.60, q = 3.40e-06 |

Table S3 and Table S6 are byte-identical to their respective source CSVs.

### Figure 1

Panel A reproduces the adjusted CSV exactly. Counts below are rising / no significant difference / declining:

| Arm | Counts | Total |
|---|---:|---:|
| Yazar blood | 5 / 13 / 0 | 18 |
| Gao heart | 1 / 7 / 5 | 13 |
| PsychAD brain | 7 / 17 / 3 | 27 |
| HBCC brain | 1 / 19 / 0 | 20 |
| MSSM brain | 5 / 15 / 0 | 20 |
| Fly AFCA | 78 / 6 / 2 | 86 |
| Worm Gao | 1 / 5 / 3 | 9 |
| TMS mouse | 15 / 39 / 1 | 55 |

The 18th Yazar row is the retained original plasmablast row, as the legend discloses. All **17 Panel B** effect annotations, q values, and young/old donor counts match the CSV at displayed precision. The plotted intervals agree with intervals recomputed as effect plus or minus **1.96 times the supplied standard error**, including cardiomyocyte **[-0.125266, +0.051279]**, endocardial **[-0.203044, -0.040371]**, PsychAD VLMC **[-0.722273, -0.246177]**, and worm neuron **[-0.284763, +0.016449]**.

### Figure 2

The bars are **2 both-pass, 13 matched-random only, 4 composite only, and 29 neither**, summing to **48**. I downloaded `results/followup-mature-p1m-block5-summary.csv` at the cited companion commit and recomputed those exact values from its P1m row. They also agree with `table-S2-transport-summary.csv:4` and the figure legend at line 291.

## Verification limits

1. The Xiao S5 workbook was fetched and its MD5 verified, but `xiao_proper_model.py` and the raw total-proteome inputs are not supplied here. I recomputed BH, thresholds, hit counts, row identities, and figure annotations from the CSVs; I did not independently refit the age-plus-region models or rebuild the five-age means from raw intensities.
2. Figure 2 was checked against the live repository summary CSV and the supplied transport package. The underlying per-unit transport analyses were not rerun.
3. The original Yazar donor metadata are not supplied. I verified agreement among the manuscript, trajectory report, and inventory, not the original `1000_1001`, `1001_1002`, or `151_151` records.
4. The handoff says a Mohallem workbook copy also exists in this review folder. It does not. The default `/tmp` execution was tested successfully; the script's next-to-script fallback could not be tested because that copy is absent.
5. The 14-of-14 software-test claim remains traceable only to `verification-log-2026-12-05.md`; the test suite was not supplied for execution.
