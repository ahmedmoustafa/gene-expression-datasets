# Acute leukemia

**Which features distinguish the two leukemia groups in these training profiles?**

[Analysis ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/leukemia-analysis.zip) · [Supplied ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/leukemia.zip) · [Notebooks](../../notebooks/README.md) · [All studies](../../README.md#study-catalog)

Study code `leukemia` · Analysis units **within-array z score** · [Scale and file definitions](../../curated/DICTIONARY.md)

The Golub training set compares acute lymphoblastic leukemia (ALL) and acute myeloid leukemia (AML). The independent test cohort is separate.

| Attribute | Curated release 2026-12-18.2 |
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

[Sample distributions, PCA and review flags](../../qc/README.md#leukemia) · [Evidence and analysis units](../../qc/normalization.tsv)

## Curation and interpretation

Matched original sample numbers 1–38. Clipped intensities at 100 and 16,000, took log2 and standardized each array using its sample standard deviation before control removal. Removed 58 AFFX control probes to separate assay controls from biological features.

Feature IDs are probe sets. The GEO platform annotation preserves multiple assignments separated by ///. Retain the probe ID when a symbol is ambiguous or missing. 656 rows lack a symbol and 392 rows contain multiple annotated assignments.

[Sample table](../../curated/leukemia.samples.csv) · [Source mapping](../../provenance/README.md) · [Processing log](../../AUDIT-LOG.md)

## Citation

Golub TR et al., 1999. Molecular classification of cancer: class discovery and class prediction by gene expression monitoring. Science. [PMID 10521349](https://pubmed.ncbi.nlm.nih.gov/10521349/) · [Reuse guidance](../../REUSE.md)

## Earlier matrix

[Archived TSV](https://media.githubusercontent.com/media/ahmedmoustafa/gene-expression-datasets/main/datasets/leukemia/leukemia.tsv) · [Original checksums](../../matrix-manifest.csv)

- **Shape:** 7,129 probe sets × 38 samples
- **Scale:** Signed expression values, standardized within each array

### Archived measurements

The supplied values are signed. The overall mean is approximately zero, but individual row means vary. Avoid another logarithm and report differences on the supplied scale. A difference here does not establish a fold change in the original intensities. The 38 profiles are the training set. An in-sample difference cannot establish predictive accuracy.
