# Hostile peer review, round 2

## Verdict

**Not submission-ready. Five blocking error groups remain.** The covariate arithmetic is now sound at the reported rounding, the three denominator systems reconcile, and the supplied Figure 1 and Figure 2 values match their CSVs. Those fixes do not rescue the manuscript. It still converts non-significance into biological staying-on claims, retains a false switch-off statement, misdescribes two transport analyses, leaves reference 1 unresolved, and presents shared phosphopeptide measurements as site-specific canonical readouts.

Line numbers below refer to `sources/paper2-manuscript.md`. Numerical checks were recomputed from the supplied CSVs rather than copied from the author's fix claims. Crossref was queried for every DOI-bearing reference.

## Blocking errors

### 1. Non-significance is still converted into positive claims of equality, persistence, and no switch-off

The local cardiomyocyte wording is improved, but the central claim was not fixed. The title says the program “stays on” (line 1). The abstract says it “did not switch off” and that Rps6 S240 “was flat” (line 13). The Results and Discussion repeat “stays on,” “stay flat,” and “the mRNA stays” at lines 27, 55, 77, 101, 103, 109, 115, 119, and 125. The Conclusions repeat the same interpretation at line 155. Figure S1's legend calls all four canonical readouts “flat” at line 295.

The clearest violation is line 101: “RNA says the mTORC1 target-gene program is transcribed at the young level or higher in most cell types.” No equivalence analysis supports that statement across those cell types. A non-significant old-versus-young contrast does not establish the young level, and a rising-label rule based on point estimates does not establish a reliable increase.

The correct adjusted primary-score accounting is **113 rising labels, 121 rows with no significant old-versus-young difference detected, and 14 significant declines**, from 248 rows. The 121 non-significant rows are not 121 demonstrations of equality. For cardiomyocytes, the study-adjusted estimate is **-0.0369935**, q = **0.4746124**, with 95 percent interval **-0.1252661 to +0.0512791**. That interval usefully bounds this one contrast; it does not validate the other “stays on” claims. For Xiao Rps6 S240, raw q = **0.4732499** and normalized q = **0.4734851** establish only that no change was detected under these models.

The worm wording makes the same error. Line 71 says all three declines “vanish” against day 6. The supplied report instead gives muscle **-0.0873**, hypodermis **-0.0771**, and germline **+0.0488**, with none significant. Two negative point estimates did not vanish.

Replace the categorical claims with “no significant decline was detected” or “the point estimate was positive, but the adjusted result was not significant,” as appropriate. Restrict “stays on” to a clearly labeled interpretation, not a reported statistical result. Do not use “flat” as an unqualified biological conclusion in titles, headings, the abstract, or conclusions.

### 2. The Discussion still falsely localizes the possible switch-off to worm muscle and skin

Line 119 states: “The one place where the program might switch off is worm muscle and skin.” That is false even within the manuscript's own Results. Adding the other declines elsewhere did not repair this sentence.

The 14 declining rows in `figure1-data-primary-adj.csv` are:

1. PsychAD, all **SECONDARY**: endothelial **-0.2375**, q = **0.0478**; pericyte **-0.2199**, q = **0.0478**; vascular leptomeningeal cell **-0.4842**, q = **0.0026**.
2. Gao: endocardial **-0.1217**, q = **0.0192**, **SECONDARY**; fibroblast **-0.1039**, q = **0.0238**, **SECONDARY**; lymphatic endothelial cell **-0.2021**, q = **0.0109**, **SECONDARY**; adipocyte **-0.3369**, q = **0.0109**, **EXPLORATORY**; myeloid **-0.0889**, q = **0.0454**, **SECONDARY**.
3. TMS kidney fenestrated cell **-0.1854**, q = **0.0206**, **EXPLORATORY**.
4. Fly adult fat body in head **-0.0792**, q = **0.0007**, and indirect flight muscle **-0.0266**, q = **0.0004**, both **SECONDARY**.
5. Worm muscle **-0.3129**, q = **0.0073**; hypodermis **-0.2809**, q = **0.0073**; germline **-0.2630**, q = **0.0454**, all **EXPLORATORY** and platform-confounded against day 1.

The fly indirect flight muscle is itself a post-mitotic counterexample to an unqualified “one place” statement. Its lack of a young bin limits interpretation but does not erase the decline. Delete line 119's exclusivity claim.

The requested evidence-tier repair is also incomplete. Line 77 now names all 14 declines, but lines 61 and 65 do not identify the PsychAD trio or the original Gao stromal trio as **SECONDARY**. A complete replacement must attach the tiers above, not merely mention “exploratory and secondary arms” later at line 103.

### 3. Two transport descriptions contradict the supplied transport record

**Expanded 79 units, line 41.** The manuscript says these units span “brain, heart, blood, retina, liver, and lung.” The actual 79 are **48 core brain units + 14 Gao heart units + 17 Yazar blood units**. There are no retina, liver, or lung units in that expansion. See `transport-port-package-2026-12-05.md:197`. The correct tissue list is brain, heart, and blood only.

**Reverse transport, lines 47 and 165.** The manuscript says both the Yazar and Gao human signatures were tested back in mouse and gives 0/38 and 0/17 as though they were the joint result. The transport record says the **0/38 slope-arm and 0/17 18-versus-30-month results are for the Yazar signature**. The Gao derivation yielded **15 genes, all down-regulated**, so its up-minus-down composite could not be estimated and **no Gao reverse unit was testable**. See `transport-port-package-2026-12-05.md:67`, `:119`, and `:198`. Methods line 165's “Each was tested back in mouse in two arms” is therefore false and must be rewritten.

### 4. Reference 1 remains an unverifiable placeholder, not a Crossref-verified replacement

Line 229 still says “Companion paper, in preparation” and “The bioRxiv DOI will be added once the companion paper posts.” It supplies no journal, preprint server record, or DOI. Consequently its title, authorship, venue, and DOI cannot be verified against Crossref, and the manuscript's central P1m derivation still depends on an unavailable citation.

The claim that reference 1 was replaced with a Crossref-verified form is not supported by the manuscript itself. Supply the actual public record and DOI, or remove the dependency and provide the derivation in a citable, accessible form.

### 5. The headline Xiao “site-specific” readouts include shared peptide measurements that cannot independently localize the claimed sites

The rows-versus-sites arithmetic is now correct, but a more basic interpretation error remains. `xiao_proper_model.csv` rows 15 and 16, Rps6 S236_M2 and Rps6 S240_M2, are numerically identical throughout: raw effect **-0.0878881**, SE **0.0851383**, p = **0.3035943**, raw q = **0.4732499**, normalized effect **+0.1271464**, and normalized q = **0.4734851**. `phospho-validation-report-2026-12-05.md:28` explains why: these are **one peptide carrying two phosphates with two site assignments**, not two independent measurements.

The manuscript uses that shared row as its canonical Rps6 S240 result at lines 13, 87, 93, 105, 125, 147, 155, and 295. It calls the measurement site-specific and plots it as “Rps6 S240” in Figure S1. The defensible label is an **Rps6 S236/S240 doubly phosphorylated peptide-level readout**. It cannot independently establish flatness at S240 alone.

The same problem affects Rptor S859_M2 and S863_M2 at CSV rows 42 and 44. Both have raw effect **+0.9692459**, p = **3.4981e-14**, and q = **9.2700e-13**. Prkaa1 S486_M2 and T490_M2 are another identical pair. The separate Rptor S863_M1 row does support an S863-associated measurement, but the S859_M2 row is not an independent site-specific S859 measurement.

This ambiguity must be disclosed in the abstract, Results, Figure S1, Table S3 description, and conclusions. Rename the affected readouts as shared-peptide measurements and stop treating duplicate site assignments as independent site-level validation. The 53-row/46-site count does not solve measurement non-independence.

## Major issues

### 1. The Xiao total-protein paragraph contradicts its own CSV and then overstates the abundance conclusion

Line 87 says “Total protein for these genes is also flat.” Immediately afterward it reports that Rps6 total protein falls. The CSV gives Rps6 protein effect **-0.2150345 log2**, p = **0.0019928**. Akt1s1 and Mtor being non-significant does not make the blanket statement true for Rps6.

The correct wording is that total-protein results differ by gene, with Rps6 total protein lower at 18 months. The normalized Rps6 S236/S240 shared-peptide estimate is **+0.1271464**, q = **0.4734851**. This is compatible with abundance contributing to the raw negative estimate; it does not justify the unqualified claim that the phospho result is “not an abundance artifact.”

### 2. Finding 2 traceability is still incomplete for Mohallem total protein and source-table dimensions

Line 91 gives Mohallem total-protein values of Rps6 **-0.12**, q = **0.55**, and Mtor **+0.03**, q = **0.95**. Neither `mohallem_mtor_age.csv` nor `table-S4-mohallem-mtor-age.csv` contains total-protein rows or these values. Both contain only the same 24 phosphosite records. The values also do not occur in the supplied Markdown reports outside the manuscript.

Likewise, line 189's source dimensions **19,595 MaxQuant rows, 6,155 Perseus rows, and 3,006 global-proteome rows** have no independent support in the supplied source files. Naming the original supplemental table is not the same as supplying an auditable extraction. The raw MaxQuant phosphosite cross-checks are now traceable to the 24-row CSV; the total-protein cross-check and these dimensions are not. Supply the total-protein extraction and source-table checks or mark these claims unverified.

### 3. Figure S1 retains the prohibited “direct readouts” language, and its plotted age means are not auditable from the supplied CSV

The embedded title of `figures/figS1-xiao-phospho.png` reads “Brain mTOR-pathway phosphorylation does not rise with age at the **direct readouts**.” The manuscript legend at line 293 says “canonical readouts,” but the actual submitted figure was not updated. This is exactly the overclaim the revision says it removed. The title also converts non-significance into a categorical no-rise conclusion.

The eight displayed effect and q annotations match `xiao_proper_model.csv` at their shown rounding, and the subtitle correctly says **53 peptide-level rows (46 unique sites)**. However, that CSV contains model contrasts, not the five-age pooled means plotted in the panels. The per-age trajectory points therefore cannot be checked against the named data source. The validation report names `xiao_mtor_age_summary.csv`, but that file is not supplied. Provide the actual five-age plotting data and rebuild the title with accurate shared-peptide terminology.

### 4. The Yazar donor-unit limitation conflicts with the supplied analysis report

Line 151 says whether each paired Yazar identifier is one person or a pooled pair “was not resolved.” In contrast, `followup-mtor-trajectory.md:76` says the identifiers are opaque labels, gives examples intended to prove that one identifier is one donor record, and concludes “One identifier equals one donor record.” `mtor-inventory.md:145` retains the older unresolved warning.

The supplied record is internally inconsistent. Resolve whether the report's proof is valid and make the manuscript, inventory, and report agree. If the proof is accepted, the limitation is stale. If it is not, the analysis report's asserted resolution must be withdrawn.

### 5. A withdrawn-draft production note remains in the submission text

Line 129 says: “The paper keeps the two claims separate because merging them is the error that an earlier draft of this work made and withdrew.” This is the withdrawn-draft history that the revision claims to have removed. It is internal drafting history, not a scientific rationale. Delete the sentence's final clause or the whole sentence. The “Working title” line and author-notes section are gone; this remaining artifact means finding 16 is only partially fixed.

## Minor issues

1. **Reference 12 title does not exactly match Crossref.** Line 251 inserts “(MSigDB)” into the title. Crossref records “The Molecular Signatures Database Hallmark Gene Set Collection” without that parenthetical. This is a metadata mismatch to reconcile, not evidence that the paper is invented. The DOI, authors, and journal match.
2. **Acronym expansion at first use is still incomplete.** PBMC is used before its expansion in the next sentence at line 43. DRSC is expanded only in the sentence after its first use at line 75. RNAi inside that expansion is never expanded as RNA interference. MassIVE is first used at line 91 and never expanded. These violate the stated first-use rule even though most round-1 acronym problems were repaired.
3. **A q value is printed as exact zero.** Line 73 reports outer photoreceptor q = **0.0000**. The CSV value is **1.4341546704e-12**. Report the scientific notation, as the figure already does, rather than a false zero.
4. **The title overgeneralizes one signature to plural “Mouse aging signatures.”** The reported primary transport claim concerns P1m. Use the singular unless the title is intended to encompass a broader, adequately reported set of signatures.

## What the round-1 fixes got right

These are limited to checks actually performed against the supplied files.

1. **The Gao and Yazar covariate rerun reconciles.** `mtor_covariate_rerun.csv` and Table S5 each contain 31 rows, with matching shared values. Thirteen of 18 Yazar verdicts change. Among 17 testable adjusted Yazar rows, five retain rising labels, 12 have no significant difference, **11/17 estimates are positive**, and **0/17 rise significantly**. Plasmablast is untestable. Gao changes to **1 rising, 7 flat, 5 declining**. Adipocyte and Myeloid become declining, and Mast becomes a rising trend. The manuscript's adjusted headline effects, q values, donor counts, and cardiomyocyte interval match to the requested four-decimal tolerance. No adjusted headline numerical mismatch was found in the Abstract, Gao or Yazar Results, synthesis, Discussion, or Conclusions.
2. **The Xiao row/site counts are arithmetically correct.** Stripping `_M1`/`_M2` before forming gene-residue keys gives **53 rows and 46 unique sites**. There are **13 raw-BH rows at 12 unique sites**, **12 normalized-BH rows at 11 unique sites**, and **5 Bonferroni rows at 4 unique sites**. Recomputing BH from the 53 p values reproduced both q columns to floating-point precision. The Bonferroni threshold is **0.05/17,449 = 2.8654937e-06**. This verifies the count fix, not the site-independence problem in blocking finding 5.
3. **The denominator repair is correct.** The 628 verdict rows split into **224 rising, 191 flat, 23 declining, and 190 untestable**. The adjusted primary-score file has **248 rows: 113 rising, 121 flat, and 14 declining**. The 52 `tier=PRIMARY` rows comprise **34 base fits and 18 sensitivity fits**. Table S1 is now a 248-row per-cell-type table and is exactly identical to `figure1-data-primary-adj.csv`. Table S1b accounts for **438 tested rows**, and Table S5 has **31 rows**.
4. **Figure 1's numerical content matches.** Panel A reproduces the requested rising/flat/declining counts exactly: fly **78/6/2**, Gao **1/7/5**, HBCC **1/19/0**, MSSM **5/15/0**, PsychAD **7/17/3**, TMS **15/39/1**, worm **1/5/3**, and Yazar **5/13/0**. All 17 Panel B points, displayed effects, q values, and young/old n values match the adjusted 248-row CSV. Their intervals agree with effect ± 1.959964 standard errors at visual precision. The setup text accurately includes study and pool adjustment and discloses the retained plasmablast row.
5. **Figure 2 is correct.** The four bars visibly read **2, 13, 4, and 29**, matching the 48-unit core transport summary.
6. **The Baar tissue correction is present.** Lines 95, 121, and 193 no longer count Baar as brain evidence and correctly name liver, muscle, adipose, and heart. The “not a method failure” assertion has been removed, and line 97 now acknowledges sensitivity limitations. The remaining “direct readouts” problem is in the actual Figure S1 title, and the shared-peptide problem is separate.
7. **The RNA falsification sentence is gone.** No manuscript sentence now explicitly says RNA can confirm or falsify hyperfunction theory. Lines 25, 107, 125, and 151 correctly disclaim that inference. This does not excuse the non-significance overclaims in blocking finding 1.
8. **The within-human prediction is now labeled speculation.** Line 147 explicitly rejects the symmetry rationale and calls for a direct test.
9. **Five of the six named bibliographic repairs check out.** References **10, 13, 14, 16, and 26** match Crossref title, listed authors, journal, and DOI at the level printed. Reference **1** remains unresolved, and reference **12** has the minor title-metadata discrepancy above. All **26 DOI-bearing entries** resolved successfully; no invented DOI was found among references 2 through 27.
10. **The formal prose checks mostly pass.** Using whitespace-delimited words with citation markers excluded, no manuscript sentence exceeded **25 words**. No em dash or unnumbered Markdown bullet list was found. Supporting Information uses a numbered list. The three previously long sentences were split. The acronym exceptions and remaining withdrawn-draft sentence are listed above.
11. **Most requested secondary provenance is now present.** Table S2 includes the P1m derivation row. The 2,000 random sets trace to the transport package. Bayesian priors, ROPE sensitivities, and the PsychAD summary-statistic inputs trace to `followup-mature-bayesian.md`. Xiao's 264 samples, 29,225 identified sites, 17,449 quantified sites, and 11-of-11-region statement trace to the phospho report. Mohallem's raw MaxQuant cross-checks trace to the 24-row CSV. The exceptions are the Mohallem total-protein values and source dimensions described above.

## Verification limits

The supplied package contains result CSVs and reports, not the raw Xiao or Mohallem workbooks, the model scripts, or Figure S1's five-age plotting table. I could recompute counts, BH adjustments, Bonferroni thresholds, and Figure 1 intervals from the CSVs, but I could not independently refit the phosphoproteomic models or reconstruct Figure S1's plotted means. Claims supported only by a report are therefore traceable, not independently reproduced. The 14-of-14 software-test claim likewise traces to `verification-log-2026-12-05.md`; the test suite itself was not supplied for execution.
