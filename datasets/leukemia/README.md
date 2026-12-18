# Acute leukemia

**Which features distinguish the two leukemia groups in these training profiles?**

[Analysis ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/leukemia_analysis.zip) · [Supplied ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/leukemia.zip) · [Notebooks](../../notebooks/README.md) · [All studies](../../README.md#study-catalog)

> [!IMPORTANT]
> **Two editions, same IDs.** The Analysis archive (`leukemia_analysis.zip`) is ready for the [notebooks](../../notebooks/README.md) and the worked examples. The Supplied archive (`leukemia.zip`) keeps the deposited scale. If a course or another notebook asks for the study ZIP by its code, download the Supplied archive.

Study code `leukemia` · Analysis units **within-array z score** · [Scale and file definitions](../../curated/data_dictionary.md)

The Golub training set compares acute lymphoblastic leukemia (ALL) and acute myeloid leukemia (AML). The independent test cohort is separate.

## About the study

Golub and colleagues showed that expression profiles of bone marrow samples can distinguish acute lymphoblastic leukemia (ALL) from acute myeloid leukemia (AML). The study is a classic example of classification from expression data. This archive contains the 38 samples that the authors used to build their classifier, not the independent samples on which they tested it.

## Start here

| Starter feature | Comparison | Analysis units |
|---|---|---|
| `M23197_at` (CD33) | AML minus ALL | within-array z score |

**Predict.** CD33 is a surface protein of myeloid cells. In which leukemia should it be higher?

<details>
<summary>Check what the data show</summary>

The mean z score is 0.860 in AML and −0.327 in ALL, so AML minus ALL is **+1.19** standardized units. The direction fits the biology. The [standardized units example](../../worked_examples.md#4-standardized-units-why-a-z-score-difference-is-not-a-fold-change) explains why this difference cannot be converted to a fold change.

</details>

Both notebooks open with this feature when you enter the study code `leukemia`.

## Study record

| Attribute | Supplied edition, input revision 2026-12-18.2 |
|---|---|
| Organism | Human |
| Tissue | Bone marrow |
| Source | [golubEsets 1.56.0](https://bioconductor.org/packages/3.24/data/experiment/html/golubEsets.html) |
| Platform | [GPL80](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL80) |
| Expression | 7,071 features × 38 profiles |
| Groups | ALL (27), AML (11) |
| Scale | within-array z score |

## Normalization

Clipped log₂ values standardized within each array (reconstructed). The source reconstruction clips intensities to [100, 16000] and computes z scores across 7,129 probes per array before removing 58 controls. Means and sample standard deviations are checked before removal. Retained scores need no further standardization. Assess the influence of ALL.21 in standardized units.

[Sample distributions, PCA and review flags](../../qc/README.md#leukemia) · [Evidence and analysis units](../../qc/qc_normalization.tsv)

## Curation and interpretation

We matched original sample numbers 1 to 38. We clipped intensities at 100 and 16,000, took log2 and standardized each array using its sample standard deviation before control removal. We removed 58 AFFX control probes to separate assay controls from biological features.

Feature IDs are probe sets. The GEO platform annotation preserves multiple assignments separated by ///. Retain the probe ID when a symbol is ambiguous or missing. 656 rows lack a symbol, and 392 rows carry multiple assignments.

[Sample table](../../curated/leukemia_samples.csv) · [Source mapping](../../provenance/README.md) · [Processing log](../../docs/audit_log.md)

## Citation

Golub TR et al., 1999. Molecular classification of cancer: class discovery and class prediction by gene expression monitoring. Science. [PMID 10521349](https://pubmed.ncbi.nlm.nih.gov/10521349/) · [Reuse guidance](../../reuse_and_citation.md)

## Earlier matrix

<details>
<summary>Earlier archived matrix (kept for provenance only)</summary>

[Archived TSV](https://media.githubusercontent.com/media/ahmedmoustafa/gene-expression-datasets/main/datasets/leukemia/leukemia.tsv) · [Original checksums](../../provenance/archived_matrix_manifest.csv)

- **Shape:** 7,129 probe sets × 38 samples
- **Scale:** Signed expression values, standardized within each array

**Notes on the archived measurements.**

The supplied values are signed. The overall mean is approximately zero, but individual row means vary. Avoid another logarithm and report differences on the supplied scale. A difference here does not establish a fold change in the original intensities. The 38 profiles are the training set. An in-sample difference cannot establish predictive accuracy.

</details>
