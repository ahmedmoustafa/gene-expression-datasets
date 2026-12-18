# HDAC1 knockout in embryonic stem cells

**Do different Peg3 probes agree about the effect of the knockout?**

[Analysis ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/hdac1_analysis.zip) · [Supplied ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/hdac1.zip) · [Notebooks](../../notebooks/README.md) · [All studies](../../README.md#study-catalog)

> [!IMPORTANT]
> **Two editions, same IDs.** The Analysis archive (`hdac1_analysis.zip`) is ready for the [notebooks](../../notebooks/README.md) and the worked examples. The Supplied archive (`hdac1.zip`) keeps the deposited scale. If a course or another notebook asks for the study ZIP by its code, download the Supplied archive.

Study code `hdac1` · Analysis units **log2 intensity** · [Scale and file definitions](../../curated/data_dictionary.md)

Three knockout and three wild-type embryonic stem cell profiles support a comparison of Hdac1 genotypes.

## About the study

Zupkovitz and colleagues compared mouse embryonic stem cells that lack the gene Hdac1 with wild-type cells. HDAC1 is a histone deacetylase, an enzyme that usually reduces transcription of the genes it acts on, so the loss of HDAC1 was expected to increase the expression of some genes. The study found that expression of other genes decreased as well.

## Start here

| Starter feature | Comparison | Analysis units |
|---|---|---|
| `101451_at` (Peg3) | KO minus WT | log2 intensity |

**Predict.** If HDAC1 helps to keep Peg3 switched off, will the Peg3 signal be higher or lower in knockout cells?

<details>
<summary>Check what the data show</summary>

The mean log₂ intensity is 9.5645 in KO and 8.0946 in WT, so KO minus WT is **+1.47**, a ratio of about 2.77. The [first study](../../first_study.md) works through this calculation and compares the three Peg3 probe sets.

</details>

Both notebooks open with this feature when you enter the study code `hdac1`.

## Study record

| Attribute | Supplied edition, input revision 2026-12-18.2 |
|---|---|
| Organism | Mouse |
| Tissue | Embryonic stem cells |
| Source | [GSE5583](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE5583) |
| Platform | [GPL81](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL81) |
| Expression | 12,422 features × 6 profiles |
| Groups | WT (3), KO (3) |
| Scale | linear |

## Normalization

MAS5 global scaling to 500 (documented). All retained intensities are positive. The full profiles have trimmed means close to 500. With three arrays per condition, inspect individual profiles and repeat contrasts leaving one out.

[Sample distributions, PCA and review flags](../../qc/README.md#hdac1) · [Evidence and analysis units](../../qc/qc_normalization.tsv)

## Curation and interpretation

We preserved all six profiles on the deposited intensity scale. We removed 66 AFFX control probes to separate assay controls from biological features.

Feature IDs are probe sets. The GEO platform annotation preserves multiple assignments separated by ///. Retain the probe ID when a symbol is ambiguous or missing. 459 rows lack a symbol, and 491 rows carry multiple assignments.

[Sample table](../../curated/hdac1_samples.csv) · [Source mapping](../../provenance/README.md) · [Processing log](../../docs/audit_log.md)

## Citation

Zupkovitz G et al., 2006. Negative and positive regulation of gene expression by mouse histone deacetylase 1. Mol Cell Biol. [PMID 16940178](https://pubmed.ncbi.nlm.nih.gov/16940178/) · [Reuse guidance](../../reuse_and_citation.md)

## Earlier matrix

<details>
<summary>Earlier archived matrix (kept for provenance only)</summary>

[Archived TSV](https://media.githubusercontent.com/media/ahmedmoustafa/gene-expression-datasets/main/datasets/hdac1/hdac1.tsv) · [Original checksums](../../provenance/archived_matrix_manifest.csv)

- **Shape:** 12,488 probe sets × 6 samples
- **Scale:** Linear intensity (inspect before transforming)

**Notes on the archived measurements.**

The six arrays compare KO with WT. The supplied intensities are positive. A difference of mean log2 intensities gives the log2 ratio of geometric means. With three arrays per group, show the individual measurements and check sensitivity to influential observations.

</details>
