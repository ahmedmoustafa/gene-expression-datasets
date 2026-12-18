# Normalization and quality control

[Study catalog](../README.md) · [Normalization metadata](normalization.tsv) · [Study statistics](studies.tsv) · [Sample statistics and PCA scores](samples.tsv) · [Reproduce the audit](../REPRODUCIBILITY.md#normalization-audit)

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

**Plots.** Each box spans the 25th to 75th percentiles. The white line is the median and whiskers are the 5th and 95th percentiles. Columns follow the sample table. The shaded density range covers all profiles with the median density in teal, using 100 equal-width bins over the study range. Principal component analysis (PCA) centers each feature across samples without dividing by its standard deviation. Colors denote groups. Triangles and rings identify profiles to review. Use the sample table to match column positions and scores to IDs.

**Screen.** Within each study, compare the profile median, interquartile range (IQR) and median Pearson correlation with other profiles against the corresponding across-profile medians. Mark an absolute deviation above 3.5 times the scaled median absolute deviation (1.4826 × MAD), using only the low tail for correlation. Skip metrics with scaled MAD at or below 1e-10. This exploratory screen flagged 22 profiles across nine studies. Group size, composition, time and batch can all produce flags. Small groups can also mask problems. Inspect technical records and repeat the relevant comparison before excluding any sample. Similar distributions alone cannot establish normalization.

**Source checks.** Trimmed means use the full mapped profiles including controls, removing 2% from each tail. For GSE37418, 95.63% of exponentiated entries lie within 0.001 intensity units of a multiple of 0.1, compared with 1.81% for base 2. Subtracting 20 gives trimmed means near 500. This diagnostic corroborates the recorded base without establishing a scaling target. [Rebuild inputs](../provenance/README.md) and [independent checks](../scripts/check_normalization.R) document the comparison.

## african_apes

**[African ape fibroblasts](../datasets/african_apes/README.md)** · [GSE426](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE426) · [GSM6355](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM6355) · [GSM6369](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM6369) · [Paper](https://pubmed.ncbi.nlm.nih.gov/12840040/)

Scaled array intensity (partial). Supplied scale **linear**. Analysis rule **log2(x)**. Resulting units **log2 intensity**.

GEO labels human and bonobo signals as scaled. The algorithm and target remain unspecified. Between 27.2% and 48.8% of values per profile equal 100. Ties limit the value of further distribution matching. Median centering changes the Bonobo minus Human mean contrast by −0.0122 log₂ units across features. Treat it as a sensitivity check. Probe sequence differences can still bias species comparisons.

**Review** · None

![African ape fibroblasts distributions, density and PCA](african_apes.svg)

## breast_cancer

**[BRCA1 and BRCA2 carrier status](../datasets/breast_cancer/README.md)** · [GSE39976](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE39976) · [GSM982687](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM982687) · [Paper](https://pubmed.ncbi.nlm.nih.gov/23341570/)

RMA quantile normalization (documented). Supplied scale **log2**. Analysis rule **unchanged**. Resulting units **log2**.

GEO identifies the deposited values as RMA signals. The methods also describe later gene-wise median adjustment. Keep the deposited matrix and check whether Ctrl_6 influences comparisons with controls.

**Review** · Ctrl_6 (median)

![BRCA1 and BRCA2 carrier status distributions, density and PCA](breast_cancer.svg)

## cell_cycle

**[Yeast cell cycle](../datasets/cell_cycle/README.md)** · [GSE24](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE24) · [GSM940](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM940) · [Paper](https://pubmed.ncbi.nlm.nih.gov/9843569/)

Normalized two-channel ratio (documented). Supplied scale **signed log ratio**. Analysis rule **unchanged**. Resulting units **signed log ratio**.

The sample definition gives a log₂ ratio of normalized channels. Retain negative values and time order. A wide distribution at the first time point may reflect cell-cycle phase. There is only one series, so dropping a time point changes the trajectory.

**Review** · T0.0 (IQR)

![Yeast cell cycle distributions, density and PCA](cell_cycle.svg)

## cognitive_aging

**[Hippocampal aging](../datasets/cognitive_aging/README.md)** · [GSE9990](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE9990) · [Paper](https://pubmed.ncbi.nlm.nih.gov/19211887/)

MAS5 global scaling to 500 (documented). Supplied scale **linear**. Analysis rule **log2(x + 1)**. Resulting units **log2(intensity + 1)**.

Three zeros motivate log₂(x + 1). Compare an offset of 0.5 for low signals. Check M6_3 within its age group. Keep the deposited age labels.

**Review** · M6_3 (correlation)

![Hippocampal aging distributions, density and PCA](cognitive_aging.svg)

## covid19

**[COVID-19 and intensive care](../datasets/covid19/README.md)** · [GSE157103](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE157103) · [Paper](https://pubmed.ncbi.nlm.nih.gov/33096026/)

RSEM transcripts per million (documented). Supplied scale **log2(TPM + 1)**. Analysis rule **unchanged**. Resulting units **log2(TPM + 1)**.

TPM accounts for transcript length and library composition through relative abundance. Zero fractions range from 14.4% to 24.8%. Check severity, cell composition and covariates before interpreting differences. Use counts and an appropriate count workflow for count-based inference. Do not quantile normalize the TPM matrix.

**Review** · C49 (correlation), C50 (IQR, correlation), C58 (correlation), C68 (correlation), C96 (correlation), NC6 (correlation), NC22 (correlation), NC25 (correlation), NC26 (IQR, correlation)

![COVID-19 and intensive care distributions, density and PCA](covid19.svg)

## hdac1

**[HDAC1 knockout in embryonic stem cells](../datasets/hdac1/README.md)** · [GSE5583](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE5583) · [Paper](https://pubmed.ncbi.nlm.nih.gov/16940178/)

MAS5 global scaling to 500 (documented). Supplied scale **linear**. Analysis rule **log2(x)**. Resulting units **log2 intensity**.

All retained intensities are positive. The full profiles have trimmed means close to 500. With three arrays per condition, inspect individual profiles and repeat contrasts leaving one out.

**Review** · None

![HDAC1 knockout in embryonic stem cells distributions, density and PCA](hdac1.svg)

## huntingtons

**[Huntington’s disease in blood](../datasets/huntingtons/README.md)** · [GSE8762](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE8762) · [Paper](https://pubmed.ncbi.nlm.nih.gov/17724341/)

RMA quantile normalization (documented). Supplied scale **log2**. Analysis rule **unchanged**. Resulting units **log2**.

The correlation screen identifies profiles in both groups. Review the three listed accessions and compare group estimates with each left out in turn. Use individual accession IDs.

**Review** · GSM217774 (median, correlation), GSM217776 (median, correlation), GSM217783 (correlation)

![Huntington’s disease in blood distributions, density and PCA](huntingtons.svg)

## irf6

**[Irf6 knockout in embryonic skin](../datasets/irf6/README.md)** · [GSE5800](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE5800) · [GSM135470](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM135470) · [Paper](https://pubmed.ncbi.nlm.nih.gov/17041601/)

MAS5 values with evidence of global scaling (inferred). Supplied scale **linear**. Analysis rule **log2(x)**. Resulting units **log2 intensity**.

GEO specifies MAS5. The six full arrays have 2% trimmed means from 1500.007 to 1500.009, consistent with a common target near 1,500. The authors also describe a separate dChip analysis of CEL files. Do not attribute that model to the deposited signals.

**Review** · None

![Irf6 knockout in embryonic skin distributions, density and PCA](irf6.svg)

## leukemia

**[Acute leukemia](../datasets/leukemia/README.md)** · [golubEsets 1.56.0](https://bioconductor.org/packages/3.24/data/experiment/html/golubEsets.html) · [Paper](https://pubmed.ncbi.nlm.nih.gov/10521349/)

Clipped log₂ values standardized within each array (reconstructed). Supplied scale **within-array z score**. Analysis rule **unchanged**. Resulting units **within-array z score**.

The source reconstruction clips intensities to [100, 16000] and computes z scores across 7,129 probes per array before removing 58 controls. Means and sample standard deviations are checked before removal. Retained scores need no further standardization. Assess the influence of ALL.21 in standardized units.

**Review** · ALL.21 (correlation)

![Acute leukemia distributions, density and PCA](leukemia.svg)

## medulloblastoma

**[Medulloblastoma subgroups](../datasets/medulloblastoma/README.md)** · [GSE37418](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE37418) · [GSM918607](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM918607) · [GSM918628](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM918628) · [Paper](https://pubmed.ncbi.nlm.nih.gov/22722829/)

MAS5 global scaling, reported target 100 (documented). Supplied scale **natural log**. Analysis rule **x / ln(2)**. Resulting units **log2(signal + 20)**.

The sample records specify ln(signal + 20). Divide by ln(2) to express the same data as log₂(signal + 20). A one-unit difference refers to a doubling of shifted signal. The inverse natural log recovers a 0.1 intensity grid far more often than the inverse base-2 log. The reconstructed trimmed mean of the unshifted signal is near 500, so the reported target of 100 remains inconsistent with the deposit. Do not rescale to either target. Review the flagged profiles within subgroup.

**Review** · G4_1 (IQR), G4_33 (IQR), WNT_1 (correlation)

![Medulloblastoma subgroups distributions, density and PCA](medulloblastoma.svg)

## parkinsons

**[Parkinson’s disease in blood](../datasets/parkinsons/README.md)** · [GSE72267](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE72267) · [Paper](https://pubmed.ncbi.nlm.nih.gov/26510930/)

RMA normalization (documented). Supplied scale **log2**. Analysis rule **unchanged**. Resulting units **log2**.

The authors describe RMA before subsequent filtering. Compare results with and without Ctrl19 and retain the recorded identifiers.

**Review** · Ctrl19 (correlation)

![Parkinson’s disease in blood distributions, density and PCA](parkinsons.svg)

## primates_diet

**[Diet and liver expression](../datasets/primates_diet/README.md)** · [GSE6297](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE6297) · [Paper](https://pubmed.ncbi.nlm.nih.gov/18231591/)

RMA quantile normalization (documented). Supplied scale **log2 RMA**. Analysis rule **unchanged**. Resulting units **log2 RMA**.

Batch explains 77.1% of variation in PC1 scores in a one-factor model. This percentage applies to PC1 alone. Both flagged profiles are in batch 2. Include batch in the design and check effect directions within each batch. Repeating quantile normalization cannot substitute for modeling batch.

**Review** · ChimpanzeeDiet2.1 (correlation), HumanCafeDiet2.3 (correlation)

![Diet and liver expression distributions, density and PCA](primates_diet.svg)
