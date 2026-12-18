# Diet and liver expression

**Does a dietary difference persist in each processing batch?**

[Analysis ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/primates_diet-analysis.zip) · [Supplied ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/primates_diet.zip) · [Notebooks](../../notebooks/README.md) · [All studies](../../README.md#study-catalog)

Study code `primates_diet` · Analysis units **log2 RMA** · [Scale and file definitions](../../curated/DICTIONARY.md)

Four dietary groups each contain three animals in each of two batches. The organism is mouse and the tissue is liver.

| Attribute | Curated release 2026-12-18.2 |
|---|---|
| Organism | Mouse |
| Tissue | Liver |
| Source | [GSE6297](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE6297) |
| Platform | [GPL1261](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL1261) |
| Expression | 45,037 features × 24 profiles |
| Groups | ChimpanzeeDiet (6), FastFoodDiet (6), HumanCafeDiet (6), PelletDiet (6) |
| Scale | log2 RMA |

## Normalization

RMA quantile normalization (documented). Batch explains 77.1% of variation in PC1 scores in a one-factor model. This percentage applies to PC1 alone. Both flagged profiles are in batch 2. Include batch in the design and check effect directions within each batch. Repeating quantile normalization cannot substitute for modeling batch.

[Sample distributions, PCA and review flags](../../qc/README.md#primates_diet) · [Evidence and analysis units](../../qc/normalization.tsv)

## Curation and interpretation

Used GSE6297 log2 RMA measurements without rounding or further log transformation. Restored the full platform before excluding controls. Retained batch and replicate identifiers. Removed 64 AFFX control probes to separate assay controls from biological features.

Feature IDs are probe sets. The GEO platform annotation preserves multiple assignments separated by ///. Retain the probe ID when a symbol is ambiguous or missing. 5,190 rows lack a symbol and 1,196 rows contain multiple annotated assignments.

[Sample table](../../curated/primates_diet.samples.csv) · [Source mapping](../../provenance/README.md) · [Processing log](../../AUDIT-LOG.md)

## Citation

Somel M et al., 2008. Human and chimpanzee gene expression differences replicated in mice fed different diets. PLoS One. [PMID 18231591](https://pubmed.ncbi.nlm.nih.gov/18231591/) · [Reuse guidance](../../REUSE.md)

## Earlier matrix

[Archived TSV](https://media.githubusercontent.com/media/ahmedmoustafa/gene-expression-datasets/main/datasets/primates_diet/primates_diet.tsv) · [Original checksums](../../matrix-manifest.csv)

- **Shape:** 43,014 probe sets × 24 samples
- **Scale:** Linear intensity (inspect before transforming)

### Archived measurements

The digit before the period indicates processing batch and the final digit identifies a replicate within that combination. All four diets occur in both batches. Include batch in the analysis and check within-batch agreement. The measured tissue is mouse liver. Albumin, Apoa1 and transthyretin probe sets are among the most abundant rows, and neuronal and glial markers are at background. The brain profiles from the same experiment are in [GSE6285](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE6285). Most intensities are low: three quarters are 20 or below. State a low-intensity rule before testing.

All 43,014 archived rows across 24 profiles match `ceiling(2^RMA)` from GSE6297. The reason for the historical omission of 2,087 rows is unknown. The ZIP restores the source platform before control removal and uses the deposited log₂ values.
