# Diet and liver expression

**Does a dietary difference persist in each processing batch?**

[Analysis ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/primates_diet_analysis.zip) · [Supplied ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/primates_diet.zip) · [Notebooks](../../notebooks/README.md) · [All studies](../../README.md#study-catalog)

> [!IMPORTANT]
> **Two editions, same IDs.** The Analysis archive (`primates_diet_analysis.zip`) is ready for the [notebooks](../../notebooks/README.md) and the worked examples. The Supplied archive (`primates_diet.zip`) keeps the deposited scale. If a course or another notebook asks for the study ZIP by its code, download the Supplied archive.

Study code `primates_diet` · Analysis units **log2 RMA** · [Scale and file definitions](../../curated/data_dictionary.md)

Four dietary groups each contain three animals in each of two batches. The organism is mouse and the tissue is liver.

## About the study

Somel and colleagues asked whether diet can explain some of the expression differences between humans and chimpanzees. They fed laboratory mice one of four diets: food given to captive chimpanzees (mainly raw fruit and vegetables), human cafeteria food, human fast food, or standard mouse pellets. All samples in this archive are mouse liver. The group names, and the historical study code `primates_diet`, refer to the diets and not to the species measured. The arrays were processed in two batches, with three mice per diet in each.

## Start here

| Starter feature | Comparison | Analysis units |
|---|---|---|
| `1425645_s_at` (Cyp2b10) | PelletDiet minus ChimpanzeeDiet | log2 RMA |

**Predict.** If the two batches differ only by a constant shift, should the difference between two diets be the same in each batch?

<details>
<summary>Check what the data show</summary>

PelletDiet minus ChimpanzeeDiet is **+3.02** in batch 1 and **+2.32** in batch 2. The direction agrees and the size differs. The [batch example](../../worked_examples.md#1-batch-does-a-diet-effect-hold-in-both-batches) gives the full table and explains why the model needs a batch term.

</details>

Both notebooks open with this feature when you enter the study code `primates_diet`.

## Study record

| Attribute | Supplied edition, input revision 2026-12-18.2 |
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

[Sample distributions, PCA and review flags](../../qc/README.md#primates_diet) · [Evidence and analysis units](../../qc/qc_normalization.tsv)

## Curation and interpretation

We used GSE6297 log2 RMA measurements without rounding or further log transformation. We restored the full platform before excluding controls. We retained batch and replicate identifiers. We removed 64 AFFX control probes to separate assay controls from biological features.

Feature IDs are probe sets. The GEO platform annotation preserves multiple assignments separated by ///. Retain the probe ID when a symbol is ambiguous or missing. 5,190 rows lack a symbol, and 1,196 rows carry multiple assignments.

[Sample table](../../curated/primates_diet_samples.csv) · [Source mapping](../../provenance/README.md) · [Processing log](../../docs/audit_log.md)

## Citation

Somel M et al., 2008. Human and chimpanzee gene expression differences replicated in mice fed different diets. PLoS One. [PMID 18231591](https://pubmed.ncbi.nlm.nih.gov/18231591/) · [Reuse guidance](../../reuse_and_citation.md)

## Earlier matrix

<details>
<summary>Earlier archived matrix (kept for provenance only)</summary>

[Archived TSV](https://media.githubusercontent.com/media/ahmedmoustafa/gene-expression-datasets/main/datasets/primates_diet/primates_diet.tsv) · [Original checksums](../../provenance/archived_matrix_manifest.csv)

- **Shape:** 43,014 probe sets × 24 samples
- **Scale:** Linear intensity (inspect before transforming)

**Notes on the archived measurements.**

The digit before the period indicates processing batch and the final digit identifies a replicate within that combination. All four diets occur in both batches. Include batch in the analysis and check within-batch agreement. The measured tissue is mouse liver. Albumin, Apoa1 and transthyretin probe sets are among the most abundant rows, and neuronal and glial markers are at background. The brain profiles from the same experiment are in [GSE6285](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE6285). Most intensities are low: three quarters are 20 or below. State a low-intensity rule before testing.

All 43,014 archived rows across 24 profiles match `ceiling(2^RMA)` from GSE6297. The reason for the historical omission of 2,087 rows is unknown. The ZIP restores the source platform before control removal and uses the deposited log₂ values.

</details>
