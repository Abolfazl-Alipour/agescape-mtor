# Hostile peer review, round 3

## Verdict

**Not submission-ready. One blocking error group remains.** The revision fixes most of the numerical and bibliographic defects from round 2, but it still converts one shared Rptor phosphopeptide into independently localized site-level evidence. The text explicitly admits that no independent S859 row exists and then, in the same paragraph, counts S859 as a separate Bonferroni-surviving site. That is the same measurement-interpretation error that round 2 required the author to remove.

There is also one remaining major non-significance overinterpretation and several smaller formal and reproducibility defects. The author's blanket claim that every problematic wording was replaced is not true.

Line numbers below refer to `sources/paper2-manuscript.md` unless another file is named. Counts, BH adjustments, contrasts, and table identities were recomputed from the supplied CSVs. External repository and Crossref checks were performed live.

## Blocking errors

### 1. The shared Rptor S859/S863 peptide is still counted as independently localized site-level evidence

Line 89 first states the correct limitation: “No independent S859 row exists, so S859 alone has none.” It then contradicts that limitation by saying that **four unique sites** survive genome-wide Bonferroni correction and naming **Rptor S859** as one of those four sites. Line 89 also calls the Figure S1 panels “eight headline sites,” and line 295 calls them “8 phosphosites.” Two of those eight panels are shared doubly phosphorylated peptide measurements, not independently localized single-site measurements.

I recomputed the Bonferroni threshold and hits from `xiao_proper_model.csv`:

- Threshold: **0.05 / 17,449 = 2.8654937245687433e-06**.
- Five rows pass: Rptor S859_M2, Rptor S863_M2, Rptor S863_M1, Tsc2 S981_M1, and Akt1s1 T247_M1.
- Rptor S859_M2 and S863_M2 are numerically identical throughout: effect **+0.9692458709739863**, p = **3.49811105279915e-14**, q = **9.269994289917748e-13**. They are one shared peptide measurement, not two tests of two independently localized sites.
- The independent Rptor S863_M1 row gives **+0.5073524230925038**, p = **2.878463838077301e-07**, q = **3.4015025564788217e-06**.
- Tsc2 S981_M1 gives **+0.721956993088514**, p = **8.63354411499239e-09**.
- Akt1s1 T247_M1 gives **+0.5965780792388352**, p = **3.208964675923417e-07**.

The defensible accounting is therefore **five rows but four distinct peptide measurements**. These support **three unambiguously localized sites**—Rptor S863, Tsc2 S981, and Akt1s1 T247—**plus one shared Rptor S859/S863 peptide measurement**. They do not establish four independently localized sites, and they do not establish an S859-only effect.

The same distinction is needed earlier in line 89. The raw BH result is 13 rows at 12 gene-residue labels, but only **12 distinct peptide measurements**: 11 unambiguous single-site measurements plus the shared Rptor peptide. The normalized result is 12 rows at 11 gene-residue labels, but only **11 distinct peptide measurements**: 10 unambiguous single-site measurements plus the shared Rptor peptide. Calling the gene-residue labels “unique sites” without this qualification recreates the independence error in numerical form.

Replace the offending counts with measurement-aware language. Line 295 should say “eight trajectories: six single-site panels and two shared-peptide panels,” not “8 phosphosites.” Figure S1's visible panel labels are improved; that improvement does not repair the contradictory prose.

## Major issues

### 1. Line 109 still turns non-significance into a categorical cross-species conservation claim

Line 109 says: “The mTOR program is more conserved than the P1m signature” and concludes: “The program's pattern holds across species.” This is not a conservation test. It is an interpretation built largely from non-significant old-versus-young contrasts, with no equivalence analysis and no formal cross-species conservation comparison.

The adjusted primary-score CSV gives:

- Mouse TMS: **54/55** rows with no significant decline, comprising 39 with no significant difference and 15 rising labels; **1/55 declines significantly**.
- Human arms combined: **90/98** rows with no significant decline, comprising 71 with no significant difference and 19 rising labels; **8/98 decline significantly**.

Thus the defensible statement is that **no significant decline was detected in most tested mouse and human rows**. The current unqualified “pattern holds across species” wording erases the declines and upgrades absence of detected decline into positive conservation. Delete that sentence or qualify it as a descriptive summary with the actual denominators.

The other occurrences of persistence wording need to be read in context. Line 21 describes the theory's prediction, not this paper's result. Line 107 says the RNA data are “consistent with the program staying on”; this is explicitly presented as a theoretical interpretation, not an equivalence result, and is therefore different from the categorical line-109 claim. Nevertheless, the revision's claim that every “flat” result claim was replaced is false: operational “flat” or “stayed flat” wording remains at lines 59, 63, 67, and 69, with additional “flat brain result” and “phospho flatness” shorthand at lines 97 and 143.

## Minor issues

1. **The title exceeds the 25-word hard cap.** Line 1 contains **26 whitespace-delimited words**, excluding the Markdown heading marker. All other checked manuscript, legend, and Supporting Information sentences outside the reference list were at most 25 words. Shorten the title by at least one word.
2. **MD5 is expanded incorrectly.** Line 205 calls it “message-digest checksum (MD5).” MD5 is **Message-Digest Algorithm 5**. The Mohallem MD5 value itself is correct; the expansion is not.
3. **The supplied Mohallem extractor fails as shipped.** `sources/extract_mohallem_total_protein.py:20` hard-codes `/home/hatch/workspace/mtor-paper/verification/mohallem_total_protein.csv`. On this machine the script verifies all sheet dimensions and then fails with `OSError` because that directory does not exist. Use a repository-relative or command-line output path. Redirecting only this output path allowed the extraction to complete and reproduce the supplied CSV exactly.
4. **Residual “flat” shorthand contradicts the claimed exhaustive wording repair.** Lines 59, 63, 67, 69, 97, and 143 still use it. Lines 57 and 287 do define the operational label as “no significant difference,” so this is not the old unqualified equality claim, but the author should either replace the remaining shorthand or stop claiming that every instance was replaced.
5. **The Yazar proof is not carried into the manuscript in full.** Manuscript line 151 includes the `1000_1001`/`1001_1002` age example but omits the self-pair evidence such as `151_151`, despite the fix claim. That evidence is present in `followup-mtor-trajectory.md:76` and `mtor-inventory.md:145`. The inventory also retains its historical “NOT resolved” text at line 145 and “must be closed before the test runs” at line 152, followed by the dated resolution. The core conclusion now agrees, but the documentation should be cleaned up rather than left internally awkward.
6. **Table S2 contains two wrong provenance fields.** `sources/table-S2-transport-summary.csv:16` assigns the matched-gene test to `followup-mature-block4-reverse-transport.md`; line 17 assigns the pathway test to `followup-mature-block5-p0m-comparison.md`. The transport package instead maps these results to `reports/followup-mature-matched-p1m.md` and `reports/followup-mature-matched-p1m-pathways.md`, respectively (`transport-port-package-2026-12-05.md:245-246`). The numerical values are supported; these two source labels are wrong.

## What the round-2 fixes got right

These are limited to checks actually performed in this round.

1. **The primary-score accounting and denominators reconcile.** `figure1-data-primary-adj.csv` has **248 rows: 113 rising, 121 flat, and 14 declining**. `mtor-verdicts.csv` has **628 rows: 224 rising, 191 flat, 23 declining, and 190 untestable/blank-verdict rows**. The **52 PRIMARY-tier** rows comprise **34 primary fits, 17 all-donor sensitivity fits, and one no-ENCODE sensitivity fit**. Table S1 is byte-identical to the adjusted 248-row plotting CSV.
2. **The worm day-6 repair is numerically correct.** Recomputing day 14 minus day 6 from the primary worm rows gives muscle **-0.08734058099646202**, raw p = **0.1436028750492952**; hypodermis **-0.07711741017892243**, raw p = **0.18641177420776336**; and germline **+0.048788724272393225**, raw p = **0.5554353940745388**. These match line 71 at its displayed rounding and the trajectory report. The old claim that two negative declines “vanished” is gone.
3. **All 14 declines have the correct tiers in the manuscript.** The CSV gives PsychAD endothelial **-0.2374886306**, q = **0.04781272795**, pericyte **-0.2198729813**, q = **0.04781272795**, and VLMC **-0.4842249780**, q = **0.002580263044**, all SECONDARY. Gao endocardial **-0.1217074426**, q = **0.01916271569**, fibroblast **-0.1038776247**, q = **0.023777821**, LEC **-0.2021150991**, q = **0.01092918416**, and myeloid **-0.0889108519**, q = **0.04535674768** are SECONDARY; adipocyte **-0.3368581594**, q = **0.01092918416**, is EXPLORATORY. TMS fenestrated cell **-0.1854058798**, q = **0.02061978025**, is EXPLORATORY. Fly adult fat body **-0.0792424824**, q = **0.0006544782583**, and indirect flight muscle **-0.0265765164**, q = **0.0003619527542**, are SECONDARY. Worm muscle **-0.3129407431**, q = **0.007262563464**, hypodermis **-0.2808671065**, q = **0.007262563464**, and germline **-0.2630220914**, q = **0.04538462127**, are EXPLORATORY. Lines 61, 65, 69, 71, 73, and 77 collectively attach these tiers correctly. The false “one place” sentence is gone.
4. **The transport repairs match the transport package.** The expanded family is **48 core brain + 14 Gao heart + 17 Yazar blood = 79**, with four negative both-test passers as named in line 41. The reverse-transport **0/38** slope and **0/17** 18-versus-30 results are explicitly Yazar-only. Gao's **15-gene, all-down-regulated** derivation has no estimable up-minus-down composite and no testable reverse unit. Lines 41, 47, and 165 now agree with `transport-port-package-2026-12-05.md:67,197-198`.
5. **Reference 1 is now auditable.** Commit `95eeefb` resolves to **`95eeefb0eb7a37411c4a78a889301a22dfbddbdc`**. At that commit, `results/followup-mature-p1m-genes.csv` exists and contains exactly **1,914 data rows**, with **1,119 UP and 795 DOWN**; `reports/followup-mature-p1m-derivation.md` also exists. The companion title in reference 1 matches the title in `report/plos-one/final-plos-one.tex` at that commit. This verifies the public repository citation, not a nonexistent bioRxiv record.
6. **The other 26 references resolve through Crossref.** References 2 through 27 all resolved successfully. Their DOI, title, journal, year, and printed author sequence match Crossref at the level cited, after normalizing case and Crossref markup. Reference 12 now has the exact Crossref title, **“The Molecular Signatures Database Hallmark Gene Set Collection.”** No invented or unresolved DOI was found.
7. **The Xiao independent-row values and total-protein correction are right.** Rps6 S236_M1 gives **-0.3215400044367653**, p = **0.10075225544375904**, q = **0.2810457651852226**. The shared Rps6 S236/S240 M2 rows give **-0.08788807646621177**, p = **0.3035942598235917**, q = **0.47324987560736353**, and normalized **+0.1271464448262391**, q = **0.47348513485202476**. Rps6 total protein gives **-0.21503452129245004**, p = **0.0019927672090157733**. Line 87 now says total-protein results differ by gene and no longer makes the blanket “not an abundance artifact” claim. The remaining Rptor localization defect is the blocking issue above.
8. **Figure S1 was rebuilt correctly at the visible-content level.** The embedded title now says “shows no significant rise with age at the canonical readouts.” The Rps6 and Rptor panels are explicitly labeled as shared peptides, and the setup text discloses the doubly phosphorylated Rps6 peptide and the 53-row/46-site correction family. All eight plotted five-age trajectories match `xiao_mtor_age_summary.csv` at its supplied two-decimal precision, and all effect/q annotations match `xiao_proper_model.csv`:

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

   Table S3 and Table S6 are byte-identical to their respective source CSVs. The figure itself does not contain the old “direct readouts” title.
9. **The Xiao BH arithmetic reproduces.** Recomputing BH from the 53 raw p values and 53 normalized p values reproduced both q columns to floating-point precision, with maximum absolute errors of approximately **1.11e-16**. The file has **46 gene-residue labels**. The raw and normalized BH hit counts are **13 rows** and **12 rows**, respectively. This verifies the arithmetic, not the site's biological independence.
10. **The Mohallem workbook, dimensions, and total-protein extraction verify.** Both available workbook copies have MD5 **`740bf863c41df3514a49da0555522e5d`**. The workbook gives STable2 `max_row = 19,597`, hence **19,595 data rows**; STable 5 `max_row = 6,157`, hence **6,155**; and STable3 `max_row = 3,008`, hence **3,006**. With only the broken output path redirected, the extractor produced a file byte-identical to `mohallem_total_protein.csv`. Rps6 is **-0.11699524**, q = **0.552530355**; Mtor **+0.02937355**, q = **0.949057456**; Akt1s1 **+0.878910822**, q = **0.693072095**; Eif4ebp2 **-0.023477558**, q = **0.539499509**. Akt1, Rptor, Rps6kb1, Eif4ebp1, Tsc2, Ulk1, Deptor, Prkaa1, and Prkaa2 are absent from STable3. Table S4b is byte-identical to the extraction CSV.
11. **The Yazar conclusion now agrees across the three documents.** Manuscript line 151, trajectory report point 21 (`followup-mtor-trajectory.md:76`), and the dated inventory resolution (`mtor-inventory.md:145`) all conclude that one opaque identifier equals one donor record and cite the two different ages attached to identifiers containing `1001`. The omitted self-pair example and stale inventory wording are minor documentation issues above, not a reversal of that conclusion.
12. **The remaining named minor repairs are present.** The withdrawn-draft clause is gone. PBMC, DRSC, RNAi, and MassIVE are expanded at first use. Fly outer photoreceptor q is **1.4341546704325265e-12** in the CSV and is now printed as **1.4e-12**, not zero. The title uses the singular “signature.” No em dash or unnumbered Markdown bullet list was found. Supporting Information remains numbered. The only sentence-cap and acronym exceptions found are listed under minor issues.

## Verification limits

1. The raw Xiao workbook and `xiao_proper_model.py` are not in the supplied package. I could recompute BH, thresholds, hit counts, row identities, and all displayed annotations from the CSVs, and compare the plotted trajectories with the supplied five-age summary. I could not independently refit the age-plus-region models or rebuild the five-age means from the raw Xiao matrix.
2. The expanded-79 and reverse-transport checks are supported by the supplied transport package and Table S2, not by rerunning the underlying transport analyses. The full per-unit transport result files named by the package are not supplied here.
3. The Yazar raw donor metadata are not supplied. I verified agreement among the manuscript, trajectory report, and inventory, but did not independently inspect `1000_1001`, `1001_1002`, or `151_151` in the original donor file.
4. The 14-of-14 software-test claim remains traceable only to `verification-log-2026-12-05.md`; the test suite was not supplied for execution in this review package.
5. Reference 1 remains an unpublished companion paper, so there is no Crossref or bioRxiv record to verify. The repository commit, manuscript title, derivation report, signature file, and 1,914-row count were verified directly instead.
