# African ape fibroblasts

**Could probe binding explain part of an apparent species difference?**

[Analysis ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/african_apes-analysis.zip) · [Supplied ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/african_apes.zip) · [Notebooks](../../notebooks/README.md) · [All studies](../../README.md#study-catalog)

Study code `african_apes` · Analysis units **log2 intensity** · [Scale and file definitions](../../curated/DICTIONARY.md)

Compare cultured fibroblast expression across three species. Human array probes can introduce species-dependent binding bias.

| Attribute | Curated release 2026-12-18.2 |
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

[Sample distributions, PCA and review flags](../../qc/README.md#african_apes) · [Evidence and analysis units](../../qc/normalization.tsv)

## Curation and interpretation

Retained primary profiles and removed the second copy of two identical profiles (Human3). Restored the full platform before excluding controls. The cause of duplication is unknown. Removed 67 AFFX control probes to separate assay controls from biological features.

Feature IDs are probe sets. The GEO platform annotation preserves multiple assignments separated by ///. Retain the probe ID when a symbol is ambiguous or missing. 399 rows lack a symbol and 664 rows contain multiple annotated assignments.

[Sample table](../../curated/african_apes.samples.csv) · [Source mapping](../../provenance/README.md) · [Processing log](../../AUDIT-LOG.md)

## Citation

Karaman MW et al., 2003. Comparative analysis of gene-expression patterns in human and African great ape cultured fibroblasts. Genome Res. [PMID 12840040](https://pubmed.ncbi.nlm.nih.gov/12840040/) · [Reuse guidance](../../REUSE.md)

## Earlier matrix

[Archived TSV](https://media.githubusercontent.com/media/ahmedmoustafa/gene-expression-datasets/main/datasets/african_apes/african_apes.tsv) · [Original checksums](../../matrix-manifest.csv)

- **Shape:** 12,252 probe sets × 39 samples
- **Scale:** Linear intensity (inspect before transforming)

### Archived measurements

The Human2 and Human3 columns are identical across all 12,252 rows. Check source records before treating them as independent. Count the profile once in a sensitivity analysis and report the difference. Human probes can hybridize differently across species. A signal difference alone cannot distinguish sequence mismatch from expression change.
