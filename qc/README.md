# Normalization and quality control

[Study catalog](../README.md) · [Normalization metadata](qc_normalization.tsv) · [Study statistics](qc_studies.tsv) · [Sample statistics and PCA scores](qc_samples.tsv) · [Reproduce the audit](../reproducibility.md#normalization-audit)

The 12 studies contain 481 processed profiles. Analyze each study separately. **Keep the supplied normalization.** The evidence supports changing the log base for one study and retaining the existing scale rules for the others. No sample was discarded or additional between-sample normalization applied in this review.

| Study | Processing | Evidence | Review / total |
|---|---|---|---:|
| [African ape fibroblasts](#african_apes) | Scaled array intensity | Partial | 0 / 38 |
| [BRCA1 and BRCA2 carrier status](#breast_cancer) | RMA quantile normalization | Documented | 1 / 26 |
| [Yeast cell cycle](#cell_cycle) | Normalized two-channel ratio | Documented | 1 / 14 |
| [Hippocampal aging](#cognitive_aging) | MAS5 global scaling to 500 | Documented | 1 / 49 |
| [COVID-19 and intensive care](#covid19) | RSEM transcripts per million | Documented | 9 / 126 |
| [HDAC1 knockout in embryonic stem cells](#hdac1) | MAS5 global scaling to 500 | Documented | 0 / 6 |
| [Huntington’s disease in blood](#huntingtons) | RMA quantile normalization | Documented | 3 / 22 |
| [Irf6 knockout in embryonic skin](#irf6) | MAS5 values with evidence of global scaling | Inferred | 0 / 6 |
| [Acute leukemia](#leukemia) | Clipped log₂ values standardized within each array | Reconstructed | 1 / 38 |
| [Medulloblastoma subgroups](#medulloblastoma) | MAS5 global scaling, reported target 100 | Documented | 3 / 73 |
| [Parkinson’s disease in blood](#parkinsons) | RMA normalization | Documented | 1 / 59 |
| [Diet and liver expression](#primates_diet) | RMA quantile normalization | Documented | 2 / 24 |

## Reading the diagnostics

**Evidence.** Documented methods come from the GEO processing or sample records. Partial means scaling is recorded but the procedure is unspecified. Inferred identifies a pattern in deposited values. Reconstructed means the stored data can be reproduced from the source with a known transformation. These categories describe provenance, not performance.

**Plots.** Panel A shows one box per sample, in the order of the sample table, with the analysis units on the vertical axis. Each box spans the 25th to 75th percentiles, the white line is the median, and the whiskers end at the 5th and 95th percentiles. Panel B summarizes the density curves of all samples: the shaded band covers the range across samples and the line is their median, using 100 bins of equal width over the range of the study. Panel C is a principal component analysis (PCA) in which each feature is centered across samples and not rescaled. Color shows the group. When a study records a second design factor, the marker shape shows it: batch in the diet study and ICU status in the COVID-19 study. A triangle in panel A and a ring in panel C mark a profile to review, and the profile is named in panel C when a study has at most four of them. The [sample table](qc_samples.tsv) gives the position, statistics and scores of every profile.

**Screen.** Within each study, compare the profile median, interquartile range (IQR) and median Pearson correlation with other profiles against the corresponding across-profile medians. Mark an absolute deviation above 3.5 times the scaled median absolute deviation (1.4826 × MAD), using only the low tail for correlation. Skip metrics with scaled MAD at or below 1e-10. This exploratory screen flagged 22 profiles across nine studies. Group size, composition, time and batch can all produce flags. Small groups can also mask problems. Inspect technical records and repeat the relevant comparison before excluding any sample. Similar distributions alone cannot establish normalization.

**Source checks.** Trimmed means use the full mapped profiles including controls, removing 2% from each tail. For GSE37418, 95.63% of exponentiated entries lie within 0.001 intensity units of a multiple of 0.1, compared with 1.81% for base 2. Subtracting 20 gives trimmed means near 500. This diagnostic corroborates the recorded base without establishing a scaling target. [Rebuild inputs](../provenance/README.md) and [independent checks](../scripts/check_normalization.R) document the comparison.

## Features that a two-sample test cannot evaluate

A t test needs variation in at least one of the two groups it compares. When a feature has exactly the same value in every sample of both groups, the test stops with an error ("data are essentially constant" in R) or returns a missing value. [qc_untestable_features.tsv](qc_untestable_features.tsv) lists every such feature, so that an analysis can exclude them by ID before testing.

| Study | Features listed | Cause | Comparisons affected |
|---|---:|---|---|
| African ape fibroblasts | 368 of 12,558 | The deposited intensities have a floor of 100, and these probe sets sit at the floor in every sample of two or three species. | Any comparison of two species, most often Human with Gorilla (341) |
| COVID-19 and intensive care | 987 of 18,318 | The gene has zero TPM in every sample of two or more of the four cells formed by COVID-19 status and ICU status. | Comparisons within one ICU level or within one disease group. The comparison of all COVID-19 with all other patients is unaffected. |
| The other ten studies | 0 | | None |

The listed features carry no information for the affected comparison, so removing them does not discard evidence. It does change the number of tests, and with it the BH adjustment, so report the number removed. To exclude them in R, read the table and keep `x[!rownames(x) %in% listed$id[listed$study == study], ]`. A subset that you define yourself, such as one sex or one age range, can create further constant features. Check for them with the same rule. The [release checks](../reproducibility.md#release-checks) regenerate this table and fail if any study gains such a feature.

## african_apes

**[African ape fibroblasts](../datasets/african_apes/README.md)** · [GSE426](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE426) · [GSM6355](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM6355) · [GSM6369](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM6369) · [Paper](https://pubmed.ncbi.nlm.nih.gov/12840040/)

Scaled array intensity (partial). Supplied scale **linear**. Analysis rule **log2(x)**. Resulting units **log2 intensity**.

GEO labels human and bonobo signals as scaled. The algorithm and target remain unspecified. Between 27.2% and 48.8% of values per profile equal 100. Ties limit the value of further distribution matching. Median centering changes the Bonobo minus Human mean contrast by −0.0122 log₂ units across features. Treat it as a sensitivity check. Probe sequence differences can still bias species comparisons.

**Review** · None

![African ape fibroblasts distributions, density and PCA](african_apes_qc.svg)

## breast_cancer

**[BRCA1 and BRCA2 carrier status](../datasets/breast_cancer/README.md)** · [GSE39976](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE39976) · [GSM982687](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM982687) · [Paper](https://pubmed.ncbi.nlm.nih.gov/23341570/)

RMA quantile normalization (documented). Supplied scale **log2**. Analysis rule **unchanged**. Resulting units **log2**.

GEO identifies the deposited values as RMA signals. The methods also describe later gene-wise median adjustment. Keep the deposited matrix and check whether Ctrl_6 influences comparisons with controls.

**Review** · Ctrl_6 (median)

![BRCA1 and BRCA2 carrier status distributions, density and PCA](breast_cancer_qc.svg)

## cell_cycle

**[Yeast cell cycle](../datasets/cell_cycle/README.md)** · [GSE24](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE24) · [GSM940](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM940) · [Paper](https://pubmed.ncbi.nlm.nih.gov/9843569/)

Normalized two-channel ratio (documented). Supplied scale **signed log ratio**. Analysis rule **unchanged**. Resulting units **signed log ratio**.

The sample definition gives a log₂ ratio of normalized channels. Retain negative values and time order. A wide distribution at the first time point may reflect cell-cycle phase. There is only one series, so dropping a time point changes the trajectory.

**Review** · T0.0 (IQR)

![Yeast cell cycle distributions, density and PCA](cell_cycle_qc.svg)

## cognitive_aging

**[Hippocampal aging](../datasets/cognitive_aging/README.md)** · [GSE9990](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE9990) · [Paper](https://pubmed.ncbi.nlm.nih.gov/19211887/)

MAS5 global scaling to 500 (documented). Supplied scale **linear**. Analysis rule **log2(x + 1)**. Resulting units **log2(intensity + 1)**.

Three zeros motivate log₂(x + 1). Compare an offset of 0.5 for low signals. Check M6_3 within its age group. Keep the deposited age labels.

**Review** · M6_3 (correlation)

![Hippocampal aging distributions, density and PCA](cognitive_aging_qc.svg)

## covid19

**[COVID-19 and intensive care](../datasets/covid19/README.md)** · [GSE157103](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE157103) · [Paper](https://pubmed.ncbi.nlm.nih.gov/33096026/)

RSEM transcripts per million (documented). Supplied scale **log2(TPM + 1)**. Analysis rule **unchanged**. Resulting units **log2(TPM + 1)**.

TPM scales each transcript by its length and each library to a total of one million. It does not correct for differences in RNA composition between samples. Zero fractions range from 14.4% to 24.8%. Check severity, cell composition and covariates before interpreting differences. Use counts and an appropriate count workflow for count-based inference. Do not quantile normalize the TPM matrix.

**Review** · C49 (correlation), C50 (IQR, correlation), C58 (correlation), C68 (correlation), C96 (correlation), NC6 (correlation), NC22 (correlation), NC25 (correlation), NC26 (IQR, correlation)

![COVID-19 and intensive care distributions, density and PCA](covid19_qc.svg)

## hdac1

**[HDAC1 knockout in embryonic stem cells](../datasets/hdac1/README.md)** · [GSE5583](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE5583) · [Paper](https://pubmed.ncbi.nlm.nih.gov/16940178/)

MAS5 global scaling to 500 (documented). Supplied scale **linear**. Analysis rule **log2(x)**. Resulting units **log2 intensity**.

All retained intensities are positive. The full profiles have trimmed means close to 500. With three arrays per condition, inspect individual profiles and repeat contrasts leaving one out.

**Review** · None

![HDAC1 knockout in embryonic stem cells distributions, density and PCA](hdac1_qc.svg)

## huntingtons

**[Huntington’s disease in blood](../datasets/huntingtons/README.md)** · [GSE8762](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE8762) · [Paper](https://pubmed.ncbi.nlm.nih.gov/17724341/)

RMA quantile normalization (documented). Supplied scale **log2**. Analysis rule **unchanged**. Resulting units **log2**.

The correlation screen identifies profiles in both groups. Review the three listed accessions and compare group estimates with each left out in turn. Use individual accession IDs.

**Review** · GSM217774 (median, correlation), GSM217776 (median, correlation), GSM217783 (correlation)

![Huntington’s disease in blood distributions, density and PCA](huntingtons_qc.svg)

## irf6

**[Irf6 knockout in embryonic skin](../datasets/irf6/README.md)** · [GSE5800](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE5800) · [GSM135470](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM135470) · [Paper](https://pubmed.ncbi.nlm.nih.gov/17041601/)

MAS5 values with evidence of global scaling (inferred). Supplied scale **linear**. Analysis rule **log2(x)**. Resulting units **log2 intensity**.

GEO specifies MAS5. The six full arrays have 2% trimmed means from 1500.007 to 1500.009, consistent with a common target near 1,500. The authors also describe a separate dChip analysis of CEL files. Do not attribute that model to the deposited signals.

**Review** · None

![Irf6 knockout in embryonic skin distributions, density and PCA](irf6_qc.svg)

## leukemia

**[Acute leukemia](../datasets/leukemia/README.md)** · [golubEsets 1.56.0](https://bioconductor.org/packages/3.24/data/experiment/html/golubEsets.html) · [Paper](https://pubmed.ncbi.nlm.nih.gov/10521349/)

Clipped log₂ values standardized within each array (reconstructed). Supplied scale **within-array z score**. Analysis rule **unchanged**. Resulting units **within-array z score**.

The source reconstruction clips intensities to [100, 16000] and computes z scores across 7,129 probes per array before removing 58 controls. Means and sample standard deviations are checked before removal. Retained scores need no further standardization. Assess the influence of ALL.21 in standardized units.

**Review** · ALL.21 (correlation)

![Acute leukemia distributions, density and PCA](leukemia_qc.svg)

## medulloblastoma

**[Medulloblastoma subgroups](../datasets/medulloblastoma/README.md)** · [GSE37418](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE37418) · [GSM918607](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM918607) · [GSM918628](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM918628) · [Paper](https://pubmed.ncbi.nlm.nih.gov/22722829/)

MAS5 global scaling, reported target 100 (documented). Supplied scale **natural log**. Analysis rule **x / ln(2)**. Resulting units **log2(signal + 20)**.

The sample records specify ln(signal + 20). Divide by ln(2) to express the same data as log₂(signal + 20). A one-unit difference refers to a doubling of shifted signal. The inverse natural log recovers a 0.1 intensity grid far more often than the inverse base-2 log. The reconstructed trimmed mean of the unshifted signal is near 500, so the reported target of 100 remains inconsistent with the deposit. Do not rescale to either target. Review the flagged profiles within subgroup.

**Review** · G4_1 (IQR), G4_33 (IQR), WNT_1 (correlation)

![Medulloblastoma subgroups distributions, density and PCA](medulloblastoma_qc.svg)

## parkinsons

**[Parkinson’s disease in blood](../datasets/parkinsons/README.md)** · [GSE72267](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE72267) · [Paper](https://pubmed.ncbi.nlm.nih.gov/26510930/)

RMA normalization (documented). Supplied scale **log2**. Analysis rule **unchanged**. Resulting units **log2**.

The authors describe RMA before subsequent filtering. Compare results with and without Ctrl19 and retain the recorded identifiers.

**Review** · Ctrl19 (correlation)

![Parkinson’s disease in blood distributions, density and PCA](parkinsons_qc.svg)

## primates_diet

**[Diet and liver expression](../datasets/primates_diet/README.md)** · [GSE6297](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE6297) · [Paper](https://pubmed.ncbi.nlm.nih.gov/18231591/)

RMA quantile normalization (documented). Supplied scale **log2 RMA**. Analysis rule **unchanged**. Resulting units **log2 RMA**.

In a model that contains batch alone, batch explains 77.1% of the variation in the PC1 scores. The percentage applies to PC1 only. (After adjustment for diet, the share is 78.3%, as the biological checks report.) The squares and circles in panel C show the two batches. Both flagged profiles are in batch 2. Include batch in the design and check effect directions within each batch. Repeating quantile normalization cannot substitute for modeling batch.

**Review** · ChimpanzeeDiet2.1 (correlation), HumanCafeDiet2.3 (correlation)

![Diet and liver expression distributions, density and PCA](primates_diet_qc.svg)
