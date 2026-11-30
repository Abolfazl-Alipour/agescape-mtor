# Phospho validation shortlist for paper 2

Draft only. Date 2026-11-30. No data downloaded, no one contacted, no repo created. Reza decides the route. Status Nov 30: Reza undecided; documented for now, no re-analysis ordered, no collaborator contacted, no ship call made.

## Sources read

1. Xiao et al., Molecular and Cellular Proteomics, 2026, DOI 10.1016/j.mcpro.2026.101701, PMID 42977261. Region-resolved multi-layer proteomics of mouse brain aging. Data deposited to PRIDE.
2. Baar et al., Aging Cell, 2016, PMID 26695882, PMCID PMC4717274. Sex- and tissue-specific changes in mTOR signaling with age in C57BL/6J mice.
3. PRIDE and MassIVE dataset pages for PXD067618, PXD009661, PXD024270, and MassIVE doi:10.25345/C5CC0V46R. Every accession listed below was read from its source. No accession was guessed.

## The question

The RNA test found the mTOR growth program stays on or rises with age in blood, fly brain, and human brain neurons and heart muscle, and switches off only in vascular and heart stromal cells. RNA is a proxy. mTOR activity is set by phosphorylation. A proper validation needs phospho-proteomics or mTOR activity data, read as phosphorylation of S6K (ribosomal protein S6 kinase) and 4E-BP1 (eukaryotic translation initiation factor 4E-binding protein 1), the direct targets of mTORC1 (mTOR complex 1).

## 1. PXD067618, mouse brain, five ages, deep phospho coverage

1. Accession: PXD067618 (PRIDE). Source: Xiao et al., Molecular and Cellular Proteomics, 2026.
2. Species and tissue: mouse, brain, 11 regions. Bulk 1-millimeter tissue punches, not sorted cells.
3. Age groups: 4 to 6 weeks, 3, 6, 12, and 18 months. Three male C57BL/6J mice per age per region.
4. Phosphosite coverage: 29,225 phosphorylation sites, plus total proteome, acetylome, and ubiquitinome. mTOR pathway coverage is unverified. The paper never mentions mTOR, S6K, or 4E-BP1. The check is to search the deposited site table for RPS6KB1, EIF4EBP1, AKT1, and MTOR sites.
5. What it lacks: n=3 per group is small. Oldest age is 18 months, not 30. Bulk tissue, so it cannot test the neuron-versus-vascular split. Confirm the PRIDE project is public before downloading, since the paper text still lists reviewer access details.

## 2. MassIVE doi:10.25345/C5CC0V46R, mouse muscle, with a rapamycin arm

1. Accession: no PRIDE PXD found. The identifier is the MassIVE DOI 10.25345/C5CC0V46R. No linked paper was identified on the dataset page.
2. Species and tissue: mouse, skeletal muscle (soleus, tibialis anterior, triceps brachii, gastrocnemius). Bulk muscle.
3. Age groups: 10 months (adult) and 30 months (geriatric), plus 30-month caloric-restriction and 30-month rapamycin arms. Replicate counts are not stated on the dataset page.
4. Phosphosite coverage: 6,960 phosphosites. The rapamycin arm is a direct mTOR control: phospho changes that rapamycin reverts are mTOR-linked by design. Site-level coverage of S6K and 4E-BP1 is unverified from the dataset page.
5. What it lacks: only two ages. Muscle only, not brain, heart, or blood. No PXD. Muscle is only an exploratory arm in the RNA test.

## 3. PXD009661, worm, four ages, whole animal

1. Accession: PXD009661 (ProteomeXchange). Source: "Quantitative phosphoproteomics reveals GTBP-1 regulating C. elegans lifespan at different environmental temperatures," Biochemical and Biophysical Research Communications, 2018, PMID 30078680.
2. Species and tissue: C. elegans, whole animal. Not sorted cells.
3. Age groups: day 0 (L4), 1, 5, and 10, at 20 C (natural aging) and at 25 C (accelerated aging). Replicate counts are unclear from the abstract.
4. Phosphosite coverage: 9,063 phosphosites, 2,375 phosphoproteins. mTOR coverage is unverified. The kinases the paper flags are CK2, MAPK, and CAMK2, not mTOR.
5. What it lacks: whole worm, so no cell-type test. Ages stop at day 10, while the RNA test runs to day 14. The worm mTOR protein is LET-363, and its sites are not reported in the paper.

## 4. PXD024270, mouse liver, two ages only (partial)

1. Accession: PXD024270 (ProteomeXchange). Source: "Phosphoproteome profiling of mouse liver during normal aging," Proteome Science, 2022, DOI 10.1186/s12953-022-00194-2.
2. Species and tissue: mouse, liver. Bulk liver.
3. Age groups: 2 months (n=14) versus 18 months (n=10). Only two groups.
4. Phosphosite coverage: 5,685 phosphosites, 2,335 proteins. mTOR coverage is unverified. The paper reports kinase prediction and KEGG pathways but does not mention mTOR.
5. What it lacks: only two ages, and liver is not a paper-2 arm. The RNA test arms are brain, heart, blood, worm, fly, and mouse.

## Left out, and why

1. Scifo et al. 2025 (EMBO Reports): 8 mouse organs, 6 ages, but total proteome only, no phosphorylation.
2. PXD066926: mouse heart and plasma, young/middle/old, but the PRIDE page states no PTMs (post-translational modifications) are included.
3. PXD009792: mouse brain proteome, 1 versus 12 months, total proteome only.
4. PXD018757: phosphoproteome of Alzheimer mouse models (CK-p25, 5XFAD, Tau P301S), disease models, not normal aging.
5. Human Alzheimer brain phosphoproteomes (for example Ping et al. 2020): disease versus control, not an age series.

## Additional lead, accession unconfirmed

"Molecular Signatures of Neurodegenerative Diseases Identified by Proteomic and Phosphoproteomic Analyses in Aging Mouse Brain," ScienceDirect, 2024. Three age groups: young-adult 3 to 4 months, middle-age 10 months, old 19 to 21 months. It reports age-dependent upregulation of the PI3K-AKT-mTOR pathway, which is directly relevant. Its PRIDE accession was not confirmed in this search. Worth a lookup before choosing the re-analysis dataset, because it is the only other brain phosphoproteome with three ages that names the mTOR pathway.

## Verdict

1. Re-analyze PXD067618 now. It is the only public dataset with three or more age groups, deep phosphosite coverage, and a paper-2 tissue (brain). It can answer the tissue-level question: does brain mTOR-pathway phosphorylation stay on from young to old?
2. Two checks come first: confirm the PRIDE project is public, and search the deposited site table for RPS6KB1, EIF4EBP1, AKT1, and MTOR sites. If those sites are absent, the dataset cannot test mTOR activity directly, and the re-analysis stops there.
3. Even if the sites are present, this dataset cannot validate the cell-type verdict, because it is bulk tissue with n=3. The neuron-versus-vascular split needs sorted-cell phosphoproteomics or targeted assays for phosphorylated S6 and 4E-BP1 in neurons versus endothelial cells. That is a collaboration or a new experiment, not a re-analysis.
4. One fact tempers the need: Baar et al. 2016 already measured phosphorylated S6 and 4E-BP1 by Western blot in mouse heart, liver, muscle, and fat across young (6 months), middle (24/22 months), and old (30/26 months), and found aging does not raise mTOR signaling in most tissues. That matches the RNA test's flat heart result, so the heart arm already has protein-level support. The brain is the arm that most needs the phospho check, and PXD067618 is the place to start.

## Epistemic status

Emerging evidence. The shortlist is verified against the papers and dataset pages read. mTOR site coverage in every dataset is unverified until the deposited site tables are searched. No dataset on this list can confirm or refute the cell-type-specific claim.
