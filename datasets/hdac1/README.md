# HDAC1 knockout in embryonic stem cells

**Do different Peg3 probes agree about the effect of the knockout?**

[Analysis ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/hdac1-analysis.zip) · [Supplied ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/hdac1.zip) · [Notebooks](../../notebooks/README.md) · [All studies](../../README.md#study-catalog)

Study code `hdac1` · Analysis units **log2 intensity** · [Scale and file definitions](../../curated/DICTIONARY.md)

Three knockout and three wild-type embryonic stem cell profiles support a comparison of Hdac1 genotypes.

| Attribute | Curated release 2026-12-18.2 |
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

[Sample distributions, PCA and review flags](../../qc/README.md#hdac1) · [Evidence and analysis units](../../qc/normalization.tsv)

## Curation and interpretation

Preserved all six profiles on the deposited intensity scale. Removed 66 AFFX control probes to separate assay controls from biological features.

Feature IDs are probe sets. The GEO platform annotation preserves multiple assignments separated by ///. Retain the probe ID when a symbol is ambiguous or missing. 459 rows lack a symbol and 491 rows contain multiple annotated assignments.

[Sample table](../../curated/hdac1.samples.csv) · [Source mapping](../../provenance/README.md) · [Processing log](../../AUDIT-LOG.md)

## Citation

Zupkovitz G et al., 2006. Negative and positive regulation of gene expression by mouse histone deacetylase 1. Mol Cell Biol. [PMID 16940178](https://pubmed.ncbi.nlm.nih.gov/16940178/) · [Reuse guidance](../../REUSE.md)

## Earlier matrix

[Archived TSV](https://media.githubusercontent.com/media/ahmedmoustafa/gene-expression-datasets/main/datasets/hdac1/hdac1.tsv) · [Original checksums](../../matrix-manifest.csv)

- **Shape:** 12,488 probe sets × 6 samples
- **Scale:** Linear intensity (inspect before transforming)

### Archived measurements

The six arrays compare KO with WT. The supplied intensities are positive. A difference of mean log2 intensities gives the log2 ratio of geometric means. With three arrays per group, show the individual measurements and check sensitivity to influential observations.
