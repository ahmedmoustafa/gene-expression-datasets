# Glossary

[First study](first_study.md) · [Worked examples](worked_examples.md) · [Data dictionary](curated/data_dictionary.md)

The terms below are used throughout the collection. Each definition is limited to the meaning used here.

## Experiments and measurements

| Term | Meaning |
|---|---|
| Gene expression | The amount of RNA produced from a gene in a sample. It is used as a measure of how active the gene is. |
| Microarray | A slide that carries many short DNA sequences. RNA from a sample binds to matching sequences, and the brightness at each position measures abundance. |
| Probe | One short DNA sequence on a microarray. |
| Probe set | A group of probes designed for the same transcript. On Affymetrix arrays, each row of the matrix is one probe set, and one gene can have several. |
| AFFX control | A probe set whose name begins with AFFX. It measures the performance of the assay, not a gene of the organism under study, and the curated editions remove it. |
| RNA sequencing | A method that counts sequenced RNA fragments for each gene. The COVID-19 study uses it. |
| Platform | The specific array or sequencing instrument, identified in GEO by a GPL accession. Values from different platforms are not directly comparable. |
| GEO | The Gene Expression Omnibus, a public archive at NCBI. A GSE accession names a study and a GSM accession names one sample. |
| Knockout (KO) | An organism or cell line in which a gene has been disabled. |
| Wild type (WT) | The usual genotype, used as the reference for a knockout. |
| Elutriation | A centrifugation method that separates cells by size. In the yeast study it selects small cells at the same stage, so that the culture then moves through the cell cycle together. |

## Data and design

| Term | Meaning |
|---|---|
| Feature | One row of an expression matrix: a probe set, a yeast gene or a human gene, depending on the study. |
| Profile | One column of an expression matrix: all measurements of one sample. |
| Group | The biological condition of a sample, such as KO or WT. |
| Experimental unit | The independent entity that a conclusion refers to, such as a mouse or a patient. Several profiles from the same unit are not independent. |
| Replicate | One of several independent experimental units in the same group. |
| Batch | A set of samples processed together. Batches can differ for technical reasons, and the difference can be mistaken for biology. |
| Covariate | A recorded property of a sample, such as age or sex, that a model can take into account. |
| Confounding | A situation in which two explanations cannot be separated because they vary together, for example when all treated samples are in one batch. |
| Contrast | A stated comparison between groups, with a direction, such as "KO minus WT". |

## Scales and processing

| Term | Meaning |
|---|---|
| Linear intensity | A processed brightness value on its original scale. Differences on this scale are dominated by the brightest features. |
| log₂ | The logarithm to base 2. A difference of 1 corresponds to a doubling, and a difference of −1 to a halving. |
| Offset | A constant added before taking a logarithm, as in log₂(x + 1), so that zero remains defined. It compresses differences between low values. |
| Fold change | The ratio of two values. On a log₂ scale it equals 2 raised to the difference. |
| Geometric mean | The value obtained by averaging logarithms and reversing the logarithm. A difference of mean log₂ values is the log₂ ratio of geometric means. |
| Normalization | Processing that makes samples comparable by removing technical differences, such as overall brightness. |
| MAS5 | An Affymetrix method that summarizes each probe set on one array and scales every array to a common average. It produces linear intensities. |
| RMA | Robust multi-array average, a method that processes all arrays of a study together and returns log₂ values. |
| TPM | Transcripts per million, a sequencing unit. It divides each gene by its length and scales each sample to a total of one million. |
| z score | A value expressed as its distance from a mean in standard deviations. The leukemia values are z scores computed within each array. |
| Log ratio | The logarithm of the ratio between a sample and a reference measured on the same array. Zero means equal to the reference. |

## Analysis

| Term | Meaning |
|---|---|
| Median | The value that divides sorted measurements in half. |
| Interquartile range (IQR) | The width of the middle 50% of the measurements. |
| Principal component analysis (PCA) | A method that finds the directions along which samples differ most and displays the samples along the first few. |
| Effect | The estimated size of a contrast, in the units of the analysis. |
| P value | The probability of a result at least as extreme as the observed one if there were no true difference. |
| Multiple testing | Testing many features at once. Without adjustment, thousands of tests produce many small P values by chance. |
| BH adjustment | The Benjamini and Hochberg method. It converts P values into adjusted values (often called q values) that control the expected share of false discoveries. |
| Discovery | A feature whose adjusted P value is at or below the chosen threshold, here 0.05. |
| Omnibus test | A single test of whether any of several groups differ. It does not say which groups differ. |
| Moderated statistics | Tests that borrow information across features to stabilize variance estimates in small samples. The limma package for arrays and the DESeq2 and edgeR packages for sequencing counts are the usual tools. |
| Sensitivity analysis | Repeating an analysis after changing one defensible choice, such as omitting one sample, to see whether the conclusion holds. |
| Jaccard index | The size of the overlap between two sets divided by the size of their union. It is 1 for identical sets and 0 for sets with nothing in common. |
