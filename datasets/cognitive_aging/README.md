# Hippocampal aging

**Is an age-related change gradual across all five groups?**

[Analysis ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/cognitive_aging_analysis.zip) · [Supplied ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/cognitive_aging.zip) · [Notebooks](../../notebooks/README.md) · [All studies](../../README.md#study-catalog)

> [!IMPORTANT]
> **Two editions, same IDs.** The Analysis archive (`cognitive_aging_analysis.zip`) is ready for the [notebooks](../../notebooks/README.md) and the worked examples. The Supplied archive (`cognitive_aging.zip`) keeps the deposited scale. If a course or another notebook asks for the study ZIP by its code, download the Supplied archive.

Study code `cognitive_aging` · Analysis units **log2(intensity + 1)** · [Scale and file definitions](../../curated/data_dictionary.md)

Independent groups of animals at five ages were profiled in hippocampal CA1. The source reports the oldest group as both 23 and 25 months.

## About the study

Kadish and colleagues measured gene expression in the CA1 region of the hippocampus in rats of five ages, from young adults to aged animals, and related the changes to memory performance. Each age group consists of different animals, so the design compares groups and does not follow individuals over time.

## Start here

| Starter feature | Comparison | Analysis units |
|---|---|---|
| `1370862_at` (Apoe) | M23 minus M3 | log2(intensity + 1) |

**Predict.** Apoe takes part in cholesterol transport. Do you expect a large or a small change between the youngest and the oldest group, and do you expect it to be gradual?

<details>
<summary>Check what the data show</summary>

The group means are 13.721 (M3), 13.817 (M6), 13.747 (M9), 13.885 (M12) and 13.918 (M23) in log₂(intensity + 1), so M23 minus M3 is **+0.20**. The change is small and not strictly gradual, and it does not pass adjustment for multiple testing. A second Apoe probe set, `1371288_at`, has values near 2, which is close to background, so its larger difference (+0.33) deserves less trust.

</details>

Both notebooks open with this feature when you enter the study code `cognitive_aging`.

## Study record

| Attribute | Supplied edition, input revision 2026-12-18.2 |
|---|---|
| Organism | Rat |
| Tissue | Hippocampus, CA1 region (microdissected) |
| Source | [GSE9990](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE9990) |
| Platform | [GPL341](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL341) |
| Expression | 15,866 features × 49 profiles |
| Groups | M3 (9), M6 (9), M9 (9), M12 (9), M23 (13) |
| Scale | linear |

## Normalization

MAS5 global scaling to 500 (documented). Three zeros motivate log₂(x + 1). Compare an offset of 0.5 for low signals. Check M6_3 within its age group. Keep the deposited age labels.

[Sample distributions, PCA and review flags](../../qc/README.md#cognitive_aging) · [Evidence and analysis units](../../qc/qc_normalization.tsv)

## Curation and interpretation

We preserved the M23 group label and three zeros. A logarithmic transformation requires an explicit treatment of zeros. We removed 57 AFFX control probes to separate assay controls from biological features.

Feature IDs are probe sets. The GEO platform annotation preserves multiple assignments separated by ///. Retain the probe ID when a symbol is ambiguous or missing. 2,298 rows lack a symbol, and 670 rows carry multiple assignments.

[Sample table](../../curated/cognitive_aging_samples.csv) · [Source mapping](../../provenance/README.md) · [Processing log](../../docs/audit_log.md)

## Citation

Kadish I et al., 2009. Hippocampal and cognitive aging across the lifespan: a bioenergetic shift precedes and increased cholesterol trafficking parallels memory impairment. J Neurosci. [PMID 19211887](https://pubmed.ncbi.nlm.nih.gov/19211887/) · [Reuse guidance](../../reuse_and_citation.md)

## Earlier matrix

<details>
<summary>Earlier archived matrix (kept for provenance only)</summary>

[Archived TSV](https://media.githubusercontent.com/media/ahmedmoustafa/gene-expression-datasets/main/datasets/cognitive_aging/cognitive_aging.tsv) · [Original checksums](../../provenance/archived_matrix_manifest.csv)

- **Shape:** 15,923 probe sets × 49 samples
- **Scale:** Linear intensity (inspect before transforming)

**Notes on the archived measurements.**

Three entries are zero. A direct logarithm yields nonfinite values. Document an offset or a filtering rule and check how the choice affects estimates. Treat M3, M6, M9, M12 and M23 as separate groups of animals. Preserve the original IDs. The oldest group has 13 profiles. [GSE9990](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE9990) initially describes 15 animals aged 25 months. Its exclusion note identifies E2 and E12 and calls the remaining 13 animals 23 months old. The corresponding M23 suffixes 2 and 12 are absent. Use M23 as a categorical label. For a numeric trend, compare the results using 23 and 25 months.

</details>
