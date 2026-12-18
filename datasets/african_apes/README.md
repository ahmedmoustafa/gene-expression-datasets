# African ape fibroblasts

**Could probe binding explain part of an apparent species difference?**

[Analysis ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/african_apes_analysis.zip) · [Supplied ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/african_apes.zip) · [Notebooks](../../notebooks/README.md) · [All studies](../../README.md#study-catalog)

> [!IMPORTANT]
> **Two editions, same IDs.** The Analysis archive (`african_apes_analysis.zip`) is ready for the [notebooks](../../notebooks/README.md) and the worked examples. The Supplied archive (`african_apes.zip`) keeps the deposited scale. If a course or another notebook asks for the study ZIP by its code, download the Supplied archive.

Study code `african_apes` · Analysis units **log2 intensity** · [Scale and file definitions](../../curated/data_dictionary.md)

Compare cultured fibroblast expression across three species. Human array probes can introduce species-dependent binding bias.

## About the study

Karaman and colleagues grew skin fibroblasts from humans, bonobos and gorillas in culture and measured all of them on an array designed for human genes. The aim was to find genes whose expression differs between humans and the African great apes. Because the probes match human sequences, a lower signal in an ape sample can mean lower expression or weaker binding of the ape RNA to a human probe.

## Start here

| Starter feature | Comparison | Analysis units |
|---|---|---|
| `39350_at` (GPC3) | Bonobo minus Human | log2 intensity |

**Predict.** Is GPC3 higher or lower in bonobo fibroblasts than in human fibroblasts?

<details>
<summary>Check what the data show</summary>

The mean log₂ intensity is 9.748 in bonobo, 8.503 in gorilla and 6.731 in human samples, so Bonobo minus Human is **+3.02**. Both ape species exceed the human samples, which agrees with the direction reported in the paper. Before interpreting the size, ask whether sequence differences could affect this probe set. They would usually lower the ape signal, so they are unlikely to explain a higher one.

</details>

Both notebooks open with this feature when you enter the study code `african_apes`.

## Study record

> [!WARNING]
> **368 probe sets cannot be tested between species.** The deposited intensities have a floor of 100, and these probe sets sit at the floor in every sample of two or three species. A t test on such a row stops with an error. Exclude them by ID with [qc_untestable_features.tsv](../../qc/qc_untestable_features.tsv) before testing, and report the number removed. See the [quality guide](../../qc/README.md#features-that-a-two-sample-test-cannot-evaluate).

| Attribute | Supplied edition, input revision 2026-12-18.2 |
|---|---|
| Organism | Human, bonobo and gorilla |
| Tissue | Cultured fibroblasts |
| Source | [GSE426](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE426) |
| Platform | [GPL8300](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL8300) |
| Expression | 12,558 features × 38 profiles |
| Groups | Human (17), Bonobo (10), Gorilla (11) |
| Scale | linear |

## Normalization

Scaled array intensity (partial). GEO labels human and bonobo signals as scaled. The algorithm and target remain unspecified. Between 27.2% and 48.8% of values per profile equal 100. Ties limit the value of further distribution matching. Median centering changes the Bonobo minus Human mean contrast by −0.0122 log₂ units across features. Treat it as a sensitivity check. Probe sequence differences can still bias species comparisons.

[Sample distributions, PCA and review flags](../../qc/README.md#african_apes) · [Evidence and analysis units](../../qc/qc_normalization.tsv)

## Curation and interpretation

We retained primary profiles and removed the second copy of two identical profiles (Human3). We restored the full platform before excluding controls. The cause of duplication is unknown. We removed 67 AFFX control probes to separate assay controls from biological features.

Feature IDs are probe sets. The GEO platform annotation preserves multiple assignments separated by ///. Retain the probe ID when a symbol is ambiguous or missing. 399 rows lack a symbol, and 664 rows carry multiple assignments.

[Sample table](../../curated/african_apes_samples.csv) · [Source mapping](../../provenance/README.md) · [Processing log](../../docs/audit_log.md)

## Citation

Karaman MW et al., 2003. Comparative analysis of gene-expression patterns in human and African great ape cultured fibroblasts. Genome Res. [PMID 12840040](https://pubmed.ncbi.nlm.nih.gov/12840040/) · [Reuse guidance](../../reuse_and_citation.md)

## Earlier matrix

<details>
<summary>Earlier archived matrix (kept for provenance only)</summary>

[Archived TSV](https://media.githubusercontent.com/media/ahmedmoustafa/gene-expression-datasets/main/datasets/african_apes/african_apes.tsv) · [Original checksums](../../provenance/archived_matrix_manifest.csv)

- **Shape:** 12,252 probe sets × 39 samples
- **Scale:** Linear intensity (inspect before transforming)

**Notes on the archived measurements.**

The Human2 and Human3 columns are identical across all 12,252 rows. Check source records before treating them as independent. Count the profile once in a sensitivity analysis and report the difference. Human probes can hybridize differently across species. A signal difference alone cannot distinguish sequence mismatch from expression change.

</details>
