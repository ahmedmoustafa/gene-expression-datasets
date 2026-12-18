# Huntington’s disease in blood

**What can a small blood study tell us about previously proposed markers?**

[Analysis ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/huntingtons-analysis.zip) · [Supplied ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/huntingtons.zip) · [Notebooks](../../notebooks/README.md) · [All studies](../../README.md#study-catalog)

Study code `huntingtons` · Analysis units **log2** · [Scale and file definitions](../../curated/DICTIONARY.md)

Blood profiles from 12 participants with Huntington’s disease and ten controls allow evaluation of previously proposed markers.

| Attribute | Curated release 2026-12-18.2 |
|---|---|
| Organism | Human |
| Tissue | Peripheral blood lymphocytes |
| Source | [GSE8762](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE8762) |
| Platform | [GPL570](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL570) |
| Expression | 54,613 features × 22 profiles |
| Groups | Ctrl (10), HD (12) |
| Scale | log2 |

## Normalization

RMA quantile normalization (documented). The correlation screen identifies profiles in both groups. Review the three listed accessions and compare group estimates with each left out in turn. Use individual accession IDs.

[Sample distributions, PCA and review flags](../../qc/README.md#huntingtons) · [Evidence and analysis units](../../qc/normalization.tsv)

## Curation and interpretation

Used unique GEO accessions to distinguish samples with repeated condition labels. Removed 62 AFFX control probes to separate assay controls from biological features.

Feature IDs are probe sets. The GEO platform annotation preserves multiple assignments separated by ///. Retain the probe ID when a symbol is ambiguous or missing. 9,505 rows lack a symbol and 2,214 rows contain multiple annotated assignments.

[Sample table](../../curated/huntingtons.samples.csv) · [Source mapping](../../provenance/README.md) · [Processing log](../../AUDIT-LOG.md)

## Citation

Analysis of potential transcriptomic biomarkers for Huntington’s disease in peripheral blood (2007). [PMID 17724341](https://pubmed.ncbi.nlm.nih.gov/17724341/) · [Reuse guidance](../../REUSE.md)

## Earlier matrix

[Archived TSV](https://media.githubusercontent.com/media/ahmedmoustafa/gene-expression-datasets/main/datasets/huntingtons/huntingtons.tsv) · [Original checksums](../../matrix-manifest.csv)

- **Shape:** 54,675 probe sets × 22 samples
- **Scale:** $\log_2$ (no transformation needed)

### Archived measurements

The headers repeat Ctrl ten times and HD twelve times. Use [the sample key](huntingtons.samples.csv) in file order before reordering any columns. The feature identifiers and 22 measurements in each of the 54,675 rows agree with the [GSE8762 series matrix](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE8nnn/GSE8762/matrix/GSE8762_series_matrix.txt.gz). The sample accessions follow that file. The accompanying Borovecki et al. [paper](https://pubmed.ncbi.nlm.nih.gov/16043692/) is earlier related work. For this matrix, cite PMID 17724341.
