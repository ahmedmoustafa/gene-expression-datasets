# Biological checks and sample influence

[Collection](../README.md) · [Profile QC](../qc/README.md) · [Methods](#methods) · [Reproduce](../REPRODUCIBILITY.md#version-100-checks)

These retrospective analyses use the same deposited cohorts as the original studies. They test specific findings or related predictions. Agreement in direction is weaker evidence than reproducing a published model or validating it in a second cohort. All 481 profiles remain available.

## Study results

The table links to the relevant article or study record. [Feature results](markers.tsv) include every exact symbol match for the selected markers, including discordant probes. Effects are first group minus second. Adjusted P values in the feature table refer to the **overall group test**, which can differ from that contrast.

| Study and source | Comparison with published evidence | Scope and limitations |
|---|---|---|
| [African ape fibroblasts](https://pmc.ncbi.nlm.nih.gov/articles/PMC403735/) | Bonobo minus human gave positive GPC3 (+3.02) and negative TGFBI (−3.69) and PHYH (−2.46), consistent with the directions in Figure 2 and the discussion. | Species-specific probe binding remains a concern. No Northern blot was repeated. |
| [BRCA carriers](https://aacrjournals.org/cancerpreventionresearch/article/6/2/82/50083/Determination-of-Molecular-Markers-for-BRCA1-and) | Nine matching probes for seven of eight selected Table 2 genes showed higher expression in BRCA2 carriers than controls. The stored contrast is control minus BRCA2. MRPS6 had no exact symbol match. | A directional comparison with the BRCA2/control column. The original RT-PCR classifier and its performance require a separate validation cohort. |
| [Yeast cell cycle](https://pubmed.ncbi.nlm.nih.gov/9843569/) | The CLB2 profile (YPR119W) peaked at hour 5. YIL100W peaked at hour 6. CLB2 varies over time, as expected for a cell-cycle marker. | Descriptive timing in one elutriation series. The series alone cannot demonstrate repeated periodicity or reproduce the multi-experiment ranking. |
| [Hippocampal aging](https://pubmed.ncbi.nlm.nih.gov/19211887/) | Both Apoe probes increased from M3 to M23 (+0.20 and +0.33). Neither passed the overall adjusted threshold. | Directional support only. Neither cognitive performance nor the timing of its decline is established by this contrast. |
| [COVID-19](https://pmc.ncbi.nlm.nih.gov/articles/PMC7543711/) | All nine neutrophil transcripts described with Figure 4A were higher in COVID-19 than in other hospitalized patients. The sign agreed in raw TPM means, transformed means, adjusted results and both ICU strata. | See [all nine contrasts](covid.tsv). The data do not establish cell-intrinsic regulation or replicate the multi-omic prediction model. |
| [HDAC1](https://pubmed.ncbi.nlm.nih.gov/16940178/) | All three Peg3 probes were higher in knockout cells. Only one passed BH adjustment. Neither Cdkn1a probe increased, so this array comparison does not support the [related p21 expectation](https://pmc.ncbi.nlm.nih.gov/articles/PMC2820891/). | Mixed evidence with three profiles per genotype. Protein levels and promoter regulation need separate assays. |
| [Huntington’s disease](https://pubmed.ncbi.nlm.nih.gov/17724341/) | No probe passed the genome-wide adjusted threshold, consistent with limited evidence for a robust blood signature. | This is a different test from the paper’s targeted 12-RNA assay. A null screen cannot prove equivalence. |
| [IRF6](https://pmc.ncbi.nlm.nih.gov/articles/PMC2082114/) | All three Lor probes were lower in knockout skin, consistent with the reported loss of loricrin. Two passed adjustment. | Unpaired MAS5 analysis. The deposited table does not supply a verified pairing key or the original dChip model. |
| [Acute leukemia](https://pubmed.ncbi.nlm.nih.gov/10521349/) | CD33 and both MPO probes showed higher standardized values in AML than ALL. All three passed adjustment. | Myeloid marker check in 38 training samples. No estimate of classifier accuracy on unseen samples. |
| [Medulloblastoma](https://pubmed.ncbi.nlm.nih.gov/22722829/) | SHH minus WNT gave +3.18 for GLI1 on log₂(signal + 20), consistent with [SHH pathway activity](https://doi.org/10.1186/s12964-026-02993-y). | Subgroup expression check only. The original mutation findings require sequencing and subgroup labels may depend on expression. |
| [Parkinson’s disease](https://pmc.ncbi.nlm.nih.gov/articles/PMC4625854/) | Examined CBX5, TCF3, DOCK10 and MAN1C1 from the independent RT-PCR panel. The discovery-array screen produced no adjusted discoveries. TCF3 probes disagreed in sign. | The validation cohort is absent. The analysis neither verifies nor refutes the external RT-PCR result. |
| [Diet and liver expression](https://pubmed.ncbi.nlm.nih.gov/18231591/) | Pooling the two human diets and comparing them with chimpanzee diet, adjusting for batch, gave 44 probes with consistent directions across batches. | Supports a liver response in mice. The cross-species overlap and brain comparison require additional data. The probe count depends strongly on sample choice. |

## Influence of the 22 flagged profiles

[All individual exclusions](influence.tsv) · [Time series, batch and covariates](design.tsv) · [Full group tests](groups.tsv) · [Flags and accessions](../qc/samples.tsv)

- **Diet.** Omitting ChimpanzeeDiet2.1 changed the pooled comparison from 44 to 13 discoveries. Omitting HumanCafeDiet2.3 gave 123. Omitting both gave 21. In each fit every passing probe had the same sign in both batches. The existence of a diet signal was more stable than its size.
- **COVID-19.** Individual omissions gave 7,481 to 8,861 discoveries versus 8,464 at baseline. NC25 removed 1,038 previously passing genes and added 55. Dropping all nine flags gave 6,656. The neutrophil directions persisted. The complete-case model excludes C6 and NC15 for missing age or unknown sex separately from the influence analysis.
- **Breast cancer and aging.** Removing Ctrl_6 left 1,307 of 22,215 tests significant, with 208 losses and 150 gains. All nine panel directions persisted. Omitting M6_3 changed the overall age count from 167 to 175. M6_3 is outside the endpoint contrast.
- **Medulloblastoma and leukemia.** Omitting WNT_1 changed the GLI1 effect from +3.18 to +3.46. G4_1 and G4_33 affect the overall test but are outside SHH versus WNT. Omitting ALL.21 changed 596 discoveries to 595 with 28 losses and 27 gains.
- **Blood studies and yeast.** Huntington’s disease retained zero discoveries when each of its three flags was removed separately or together. Removing Ctrl19 from Parkinson’s disease also retained zero. Omitting T0.0 reduced the CLB2 span from 3.608 to 2.937 without changing either peak hour. No inferential test was assigned to this single series.

**Decision.** Retain all 22. Sensitivity warrants reporting and follow-up. None of these statistics by itself establishes a technical failure. Removing multiple flags is a stress test that changes group balance.

## Design and confounding

For diet, batch accounted for 78.3% of PC1 and 17.4% of PC2 variance remaining after group adjustment. The four-diet screen yielded 320 discoveries without batch and 1,038 with it. For COVID-19, age, sex and ICU status jointly accounted for 15.3% and 28.9% of remaining PC1 and PC2 variance. The same 124 patients gave 8,350 unadjusted and 8,464 adjusted discoveries. ICU status can reflect disease severity downstream of infection. The conditional and marginal questions differ. Neither model establishes causality.

The [GEO covariate check](covariates.tsv) adds age and recorded sex to the Huntington’s disease and medulloblastoma models using accession-matched source records. The former still yields zero discoveries. The latter changes from 20,570 to 19,271. This sensitivity does not identify a causal effect of age or sex.

Only the diet archive supplies an explicit processing batch. For other studies unrecorded batches cannot be ruled out. Inspect the [sample reports](../qc/README.md), study-specific covariates and biological grouping. No latent batch was inferred from the PCs or subtracted. Doing so could erase the signal being studied. For the ape comparison, sequence mismatches may affect hybridization. For leukemia, training-set selection limits generalization. For yeast, time and measurement order coincide.

## Methods

The [base R script](../scripts/validate_biology.R) uses the same preparation rules as the analysis archives. It fits ordinary least squares per feature. The nested F test compares a model containing all group levels and available adjustment terms with a model containing only the adjustment terms and intercept. Residual sums of squares at or below 1e-18 are excluded. Benjamini–Hochberg (BH) adjustment at 0.05 applies separately to eligible features within each screen. Results count features, not necessarily distinct genes. No effect threshold is imposed. Contrasts for selected markers use only the indicated groups and retain the specified adjustment terms. The script checks each signed effect by independent residualization. Marker selection was retrospective and results are exploratory.

A blank omission field is the baseline. ALL_FLAGS removes all flagged profiles within a study. Lost and gained count changes relative to baseline, including changes in test eligibility. Jaccard is intersection divided by union of discovery sets and is undefined for two empty sets. The [source check](../scripts/check_covid.R) matches disease and ICU labels to GEO accessions, verifies the TPM transformation and compares adjusted complete cases with all 126 profiles and individual strata. Raw TPM differences use original units. Other COVID contrasts use log₂(TPM + 1).
