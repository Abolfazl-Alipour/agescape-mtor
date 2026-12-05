# Hostile peer review

The manuscript is not submission-ready. The requested headline transport values match `table-S2-transport-summary.csv` rows 2–21. The requested mTOR effects and arm counts match `mtor-verdicts.csv` and `verification-log-2026-12-05.md` lines 20–26. The requested Xiao and Mohallem effect sizes and q values match their CSVs at the reported rounding. Table S1 matches every manuscript per-arm count. Those matches do not rescue the errors below.

## Findings

1. **Blocking error: Xiao “13 sites” counts model rows, not unique phosphosites.**

   Manuscript, line 91: “Thirteen sites survive BH across the 53 sites, and 12 survive after phospho-over-total normalization.”

   Correct value: 13 raw-BH-passing rows represent **12 unique gene-residue sites**, because Rptor S863 occurs twice. The 12 normalized-BH-passing rows represent **11 unique sites** for the same reason. The full correction table has 53 rows but only **46 unique gene-residue sites**. The four genome-wide-Bonferroni sites are correctly named, but they occupy five rows because Rptor S863 is duplicated.

   Evidence: `xiao_proper_model.csv` rows 43 and 44 are both Rptor S863. Rows 2–54 contain 53 model rows and seven duplicated gene-residue pairs overall. The same error propagates to “53 mTOR-pathway sites” at manuscript lines 89, 185, 295, and 301. Say “53 peptide-level model rows representing 46 sites,” or deduplicate before calling them sites. Table S3 is byte-identical to this CSV, so it does not independently validate the manuscript wording.

2. **Major: the demanded universal number-to-source traceability is not satisfied.**

   Manuscript examples: “P1m is ... 1,914 genes, 1,119 up and 795 down” and “1,803 ... 88 ... 26 ... 1,724 mapped genes” (line 35); “2,000 expression-matched random gene sets” (lines 37, 165, and 291); the Bayesian priors, ROPE sensitivities, committed PsychAD slope and p value (lines 51 and 173); Xiao’s 264 samples, 29,225 identified sites, 11-of-11-region statement, and missing-site inventory (lines 85–91); Mohallem’s raw MaxQuant and total-protein cross-checks (line 93).

   Problem: none of those specific values is present in the supplied source files. `table-S2-transport-summary.csv` rows 1–21 supports the request• The review file is written. One self-check was overstrict because it expected matched headline values to be repeated verbatim in the findings; I’m validating the actual required findings, safeguards, numbering, and verdict instead.

• Review written to [kimi-review-2026-12-05.md](/home/reza/projects/paper2-review/kimi-review-2026-12-05.md).

  It contains 16 numbered findings with manuscript wording, corrections, and source locations.

  **Verdict: 10 blocking errors. Not submission-ready.**

  The main blockers are:
  - Xiao’s “13 sites” actually represent 12 unique phosphosites.
  - “Falls only in vascular and heart stromal cell types” contradicts the mouse and fly results.
  - The manuscript again implies RNA could falsify hyperfunction theory.
  - Baar is incorrectly counted as brain Western blot evidence despite excluding brain.
  - Six references have placeholders, malformed citations, or incorrect titles.

  Major traceability, covariate, denominator-labeling, and figure-verification gaps also remain.

l types” is false.**

   Manuscript wording: “It falls only in vascular and heart stromal cell types” (lines 29, 79, and 157). Related wording: “No cell type with a valid post-mitotic readout shows the program switching off” (line 105) and “The one place where the program might switch off is worm muscle and skin” (line 121).

   Correct statement: significant declines also occur in exploratory mouse kidney fenestrated cells and in secondary fly adult fat body and indirect flight muscle. The flight-muscle decline is especially incompatible with an unqualified claim about post-mitotic cells. Fly lacks a young bin, which limits interpretation, but does not erase the reported decline.

   Evidence: manuscript line 71 itself reports mouse kidney fenestrated decline; line 75 itself reports both fly declines. Raw proof is `mtor-verdicts.csv` row 459 (kidney fenestrated cell, −0.1854058798, q = 0.0206197802), row 27 (fly adult fat body head, −0.0792424824, q = 0.0006544783), and row 119 (indirect flight muscle, −0.0265765164, q = 0.0003619528). `table-S1-mtor-verdicts-primary.csv` rows 2 and 7 also include these declines. Restrict the claim to explicitly named human headline types, or list every declining arm with its evidence tier.

4. **Blocking error: the manuscript again implies that RNA can falsify hyperfunction theory.**

   Manuscript, line 127: “They are not consistent with a program that switches off, which would falsify the theory in its simplest form.”

   Problem: this directly contradicts “The RNA test in this paper cannot decide hyperfunction theory” (line 27), “RNA cannot test hyperfunction theory” (line 153), and the abstract’s disclaimer (line 15). Calling an RNA pattern inconsistent with a theory-falsifying switch-off is precisely the RNA verdict the manuscript says it withdrew.

   Evidence: manuscript lines 15, 27, 127, and 153. The source report also separates indirect RNA evidence from protein activity at `followup-mtor-trajectory.md` line 176. Delete the falsification language and describe only consistency or inconsistency with an RNA-level pattern.

5. **Major: nonsignificant differences are repeatedly converted into positive evidence that the program “stays at the young growth level.”**

   Manuscript, line 63: “The program therefore stays at the young growth level in heart muscle.” Also lines 29, 79, 105, 121, and 157.

   Problem: cardiomyocytes have a point estimate of −0.1062 with q = 0.2386. Failure to reject a decline does not establish equivalence to young. No equivalence test or precision bound is reported for this RNA conclusion. The same issue affects many units labeled “flat,” while “rising” counts include nonsignificant trends. The abstract’s categorical “did not switch off” overstates this evidence.

   Evidence: `mtor-verdicts.csv` row 239 gives diff = −0.1061796797, p = 0.2202820462, q = 0.2386388833. `verification-log-2026-12-05.md` line 20 confirms the numbers, not equivalence. By contrast, manuscript line 51 correctly calls Bayesian transport nulls undecided; the RNA analysis needs comparable restraint. Report “no significant decline detected” and give an interval or equivalence analysis.

6. **Blocking error: the Discussion implies a Western blot study tested brain S6 when it explicitly did not test brain.**

   Manuscript, line 123: “Brain S6 output does not rise with age in two independent phosphoproteomics datasets and one Western blot study.”

   Correct statement: two brain phosphoproteomics datasets address brain. Baar’s Western blot study measured liver, muscle, adipose, and heart, not brain.

   Evidence: manuscript line 97 says “in liver, muscle, adipose, and heart, but not brain”; Methods line 193 gives the same tissues. Reference 15 is Baar et al., DOI `10.1111/acel.12425`. Rewrite line 123 so Baar is not counted as brain evidence.

7. **Major: the phospho narrative overclaims direct activity measurement and excludes method failure without justification.**

   Manuscript wording: “Phosphorylation data ... measure mTOR protein activity directly” (line 15), “Phosphorylation is the direct measure of mTOR activity” (line 83), and “The flat brain result is therefore a genuine tissue contrast, not a method failure” (line 99).

   Problem: Rps6 phosphorylation is a downstream pathway readout, not a direct measurement of mTOR kinase activity. Rptor and Tsc2 site attribution is explicitly uncertain in the manuscript itself. A positive Ataman muscle result shows that this assay can detect changes in that experiment; it does not prove equal sensitivity in Xiao brain or rule out missingness, localization ambiguity, tissue composition, age-window, and platform differences.

   Evidence: manuscript lines 87, 91, 95, 145, and 153 acknowledge missing canonical sites, uncertain kinase attribution, bulk composition, and incomplete annotation. `xiao_proper_model.csv` row 16 supports an Rps6 S240 association estimate, not direct kinase activity. Replace “direct measure” with “site-specific downstream or pathway-associated readout,” and delete “not a method failure.”

8. **Major: required cohort-study and pool covariates disappear from the executed model.**

   Manuscript, lines 59 and 181: statistics are “OLS on age bin with sex as a covariate where both sexes are present.”

   Problem: the inventory says Gao study “must be a covariate” because study composition changes across age bins, and Yazar pool “must be a covariate.” The manuscript model includes neither. Removing ENCODE is not equivalent to adjusting for all seven Gao studies. No Yazar pool-adjusted result is reported. These omissions weaken the two most prominent human trajectory claims.

   Evidence: `mtor-inventory.md` line 128 identifies seven Gao studies; line 133 says study must be a covariate; line 134 records ambient RNA contamination; line 146 says Yazar pool must be a covariate. `followup-mtor-trajectory.md` line 14 describes only sex adjustment. The Gao no-ENCODE sensitivity at report line 157 addresses only one study. Add the required adjustments and report their effects, or justify why the design requirement was abandoned.

9. **Major: the within-human transport prediction uses an invalid symmetry argument.**

   Manuscript, line 149: “a human signature derived the same way as P1m will transport within human cohorts but not back to mouse. The reason is that the transport failure is symmetric.”

   Problem: mouse-to-human and human-to-mouse failure does not imply human-to-human success. Symmetry across species says nothing about within-species generalization. No within-human validation result is supplied.

   Evidence: `table-S2-transport-summary.csv` rows 17–18 reports only the two reverse-transport failures. Reframe this as speculation without the false rationale, or supply within-human derivation and validation evidence.

10. **Major: “primary tier,” “primary score,” sensitivity rows, and independent units are conflated.**

    Manuscript, line 61: “Across all 628 rows ... The primary tier has 52 rows.” Figure 1 legend, line 287: “tested primary units per arm.”

    Correct accounting: the 628 rows split into 224 rising, 191 flat, 23 declining, and 190 untestable. The 52 `tier=PRIMARY` rows are not 52 independent primary units: they comprise 34 base fits (1 Gao, 16 Yazar, 17 PsychAD) plus 18 sensitivity fits (1 Gao no-ENCODE and 17 PsychAD all-donor). Table S1’s 248 tested rows instead cover the main primary score across **all tiers**: 124 rising, 112 flat, and 12 declining. Table S1b’s 438 tested rows plus 190 untestable rows reconcile to 628.

    Evidence: `mtor-verdicts.csv` row 238 is the extra Gao sensitivity and row 239 the base fit; rows 608–629 contain the 16 Yazar base primary rows; PsychAD primary-tier rows occur in all-donor/primary pairs across rows 310–353. `table-S1-mtor-verdicts-primary.csv` row 10 gives 248 = 124 + 112 + 12. `table-S1b-mtor-verdicts-all-tiers.csv` row 10 gives 438 = 224 + 191 + 23. The arithmetic is consistent; the labels are not. State all three denominators explicitly and distinguish fits from independent units.

11. **Major: Table S1 is misdescribed, and Table S1b is omitted from Supporting Information.**

    Manuscript, line 299: “Table S1. mTOR trajectory test verdicts by arm and cell type.”

    Problem: the supplied Table S1 has only `arm,declining,flat,rising,TOTAL`; it has no cell-type column and no per-cell-type verdicts. It is a nine-row arm summary, not verdicts “by arm and cell type.” Table S1b exists in the source package but is absent from manuscript lines 297–303.

    Evidence: `table-S1-mtor-verdicts-primary.csv` rows 1–10 and `table-S1b-mtor-verdicts-all-tiers.csv` rows 1–10. Rename Table S1 as a primary-score arm summary and list S1b, or supply the promised cell-type-level table.

12. **Major: actual figures cannot be checked against their legends because no figure files are supplied.**

    Manuscript wording: Figure 1 Panel B is “a forest plot of 17 headline cell types” (lines 61 and 287); Figure 2 and Figure S1 are described at lines 289–295.

    Problem: the source directory contains no figure files. Legend text agrees internally with Table S1, transport row 3, and the eight named Xiao model rows, but the actual plots, 17 forest-plot entries, intervals, labels, and trajectories are unverified. This is a verification gap, not proof that the figures are wrong.

    Evidence: the supplied source inventory contains only the manuscript, Markdown reports, and CSVs. Figure 1’s arm counts match Table S1 rows 2–9; Figure 2’s 2/13/4/29 split matches `table-S2-transport-summary.csv` row 3; Figure S1’s eight named sites exist in `xiao_proper_model.csv`. Supply the figures for visual reconciliation before submission.

13. **Blocking error: six references are incomplete or bibliographically wrong.**

    Manuscript evidence and required corrections:

    13.1. Reference 1, line 229: “DOI to be added once the companion paper posts.” This is an unresolved placeholder, and the companion paper cannot be verified from the manuscript. Author note line 307 admits it. Supply the real bioRxiv record and DOI or remove the dependency.

    13.2. Reference 10, line 247: “Reduced IGF-1 receptor signaling and mouse lifespan: replication finding of a 4.7 percent female gain.” That is not the paper’s title, and journal, DOI, and complete citation are absent. The real paper is Bokov AF, Garg N, Ikeno Y, Thakur S, Musi N, DeFronzo RA, et al. (2011), “Does Reduced IGF-1R Signaling in Igf1r+/− Mice Alter Aging?” PLOS ONE 6(11): e26891, DOI `10.1371/journal.pone.0026891`. The 4.7% value is supported by that paper. Author note line 309 admits the citation is unverified.

    13.3. Reference 13, line 253: “Brain-region phosphoproteomics across mouse lifespan” is not the published title. The DOI resolves to “Region-Resolved Multi-Layer Proteomics Reveals Proteostasis-Centered Post-Translational Remodeling During Mouse Brain Aging.” Authors begin Qi Xiao, Weirong Xiang, Fei Song, Nan Wang, Wenhao Jiang, Yuqi Zhang. The manuscript supplies neither the real title nor an auditable author list.

    13.4. Reference 14, line 255: “Whole-brain phosphoproteomics across mouse lifespan” is not the published title. The correct title is “Molecular Signatures of Neurodegenerative Diseases Identified by Proteomic and Phosphoproteomic Analyses in Aging Mouse Brain.” The full authors are Rodrigo Mohallem, Allison J. Schaser, and Uma K. Aryal.

    13.5. Reference 16, line 259: “Phosphoproteomics of aging mouse muscle with caloric restriction and rapamycin” is not the published title. The correct title is “Calorie restriction and rapamycin distinctly mitigate aging-associated protein phosphorylation changes in mouse muscles.” Authors begin Meric Ataman, Nitish Mittal, Lionel Tintignac, Alexander Schmidt, Daniel J. Ham, Asier González.

    13.6. Reference 26, line 279: “Liver phosphoproteomics across mouse lifespan” is not the published title. The correct title is “Phosphoproteome profiling of mouse liver during normal aging.” The full authors are Jiang-Feng Liu, Yue Wu, Ye-Hong Yang, Song-Feng Wu, Shu Liu, Ping Xu, and Jun-Tao Yang.

    Source proof: DOI metadata at `https://doi.org/10.1016/j.mcpro.2026.101701`, `https://doi.org/10.1016/j.mcpro.2024.100819`, `https://doi.org/10.1038/s42003-024-06679-4`, `https://doi.org/10.1186/s12953-022-00194-2`, and `https://doi.org/10.1371/journal.pone.0026891`. Manuscript author note line 308 acknowledges only the incomplete author lists, not the incorrect titles. All 25 DOI-bearing entries resolve. Of those 25, 21 have matching title and author metadata at the level printed, while the four entries above have incorrect titles. That still leaves six blocking references when the placeholder and malformed Bokov citation are included.

14. **Minor: three sentences exceed 25 words.**

    Manuscript line 87, 34 words: “Present are Rps6 S236 and S240, Mtor S1849 and S2069, Akt1 S122, S124, S126, and S129, Akt1s1 (PRAS40) S203, S204, T199, S213, and T247, Rptor, Tsc2 at 12 sites, Deptor, Ulk1, Prkaa1/2, and Eif4ebp2.”

    Manuscript line 87, 29 words: “Absent are Rps6kb1 (S6K1) at all sites including T389, Eif4ebp1 (4E-BP1) at all sites including T37/S46/T70, Akt1 T308 and S473, Rps6 S235 and S244, and Mtor S2448 and S2481.”

    Manuscript line 287, 27 words: “The datasets are human heart Gao, human blood Yazar, human brain PsychAD, HBCC, MSSM, mouse Tabula Muris Senis, worm Gao atlas, and fly Aging Fly Cell Atlas.”

    Evidence: `paper2-manuscript.md` lines 87 and 287. Counts use whitespace-delimited words with decimals treated as single tokens and citation markers excluded. Split each sentence. No em dash and no unnumbered bullet list occurs anywhere in the manuscript.

15. **Minor: numerous acronyms are used before explanation or never expanded.**

    Exact first-use violations: mTOR in the title (line 1, before lines 15 and 23); ORCID (line 5, never expanded); mTORC1 and MSigDB (line 15, before their later explanations); RNA and mRNA (line 15 and line 27, never expanded); GTEx (line 21, before the next sentence); S6K1 (line 25, before line 83); MSSM and PsychAD (line 41, before the next sentence); PBMC (line 45, before the next sentence); HDI (line 51, before the next sentence); PI3K (line 59, never spelled out); ENCODE (line 63, described but never expanded); MAIT (line 65, before the next sentence); OPC (line 67, before the next sentence); HBCC (line 69, before a later sentence); TMS (line 71, before the next sentence); AFCA (line 75, before the next sentence); DIOPT and DRSC (line 77, DIOPT explained only afterward and DRSC never expanded); 4E-BP1 (line 83, before its later expansion); PRIDE (line 85, before the next sentence); PRAS40 (line 87, never expanded); HRCA (line 165, never expanded); DLPFC, GEO, and GSE (line 203, never expanded); MD5 and DOI (line 205, never expanded).

    Evidence: the cited manuscript lines. Expand at first use. FDR, BH, ROPE, OLS, and GH/IGF-1 are correctly expanded at first use and are not violations.

16. **Major: explicit drafting and submission artifacts remain in the manuscript.**

    Manuscript wording: “Working title” (line 11); the withdrawn-draft history at line 27; “This paper keeps both sentences so the record stays complete” (line 55); and the entire “Manuscript notes for the author” section (lines 305–313), including undecided license and journal.

    Problem: these are internal production notes, not submission text. The author notes also confirm that references and licensing are unresolved. Remove the notes and meta-commentary, resolve the license and target, and convert necessary provenance into neutral Methods or Data Availability language.

    Evidence: `paper2-manuscript.md` lines 11, 27, 55, and 305–313.

## Requested safeguards that are present

The GTEx whole-blood positive result is explicitly called a bulk-composition candidate rather than accepted as cell-intrinsic transport (line 45). The PBMC correction-family conflict is disclosed at lines 55, 153, and 169. Bayesian nulls are called undecided, not confirmed nulls (lines 51 and 153). HBCC and MSSM are correctly labeled overlapping-donor replications (lines 69 and 153). The worm day-1 platform confound is stated at lines 73 and 153. The manuscript explicitly says S6K1 T389 and 4E-BP1 T37/S46 were not measured in brain (lines 87 and 153). These safeguards do not cancel findings 3, 4, and 6.

## Verdict

**Ten blocking errors: four scientific/numerical errors (findings 1, 3, 4, and 6) and six bibliographic errors (finding 13, parts 13.1–13.6).**

**No, the paper is not submission-ready.** Correcting the ten blocking items is necessary but not sufficient. The major provenance, covariate, denominator-labeling, and figure-verification gaps must also be closed. After those corrections and successful source and figure checks, the manuscript could be made submission-ready; the present evidence package does not justify claiming that it already is.
