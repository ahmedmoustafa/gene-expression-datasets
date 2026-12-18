# Medulloblastoma subgroups

[ZIP · 14.0 MB](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/medulloblastoma.zip) · [All studies](../../README.md#study-catalog) · [Import in Python or R](../../curated/README.md) · [Dictionary](../../curated/DICTIONARY.md)

Primary tumors represent the WNT, SHH, Group 3 and Group 4 subgroups. Expression alone cannot establish mutation status.

| Attribute | Curated release 2026-12-18.2 |
|---|---|
| Organism | Human |
| Tissue | Brain tumor (primary medulloblastoma) |
| Source | [GSE37418](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE37418) |
| Platform | [GPL570](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL570) |
| Expression | 54,613 features × 73 profiles |
| Groups | G3 (16), G4 (39), SHH (10), WNT (8) |
| Scale | log2 |

## Curation and interpretation

Retained 73 classified profiles. The three omitted GEO records carry SHH OUTLIER or U labels. Removed 62 AFFX control probes to separate assay controls from biological features.

Feature IDs are probe sets. The GEO platform annotation preserves multiple assignments separated by ///. Retain the probe ID when a symbol is ambiguous or missing. 9,505 rows lack a symbol and 2,214 rows contain multiple annotated assignments.

[Sample table](../../curated/medulloblastoma.samples.csv) · [Source mapping](../../provenance/README.md) · [Processing log](../../AUDIT-LOG.md)

## Citation

Robinson G et al., 2012. Novel mutations target distinct subgroups of medulloblastoma. Nature. [PMID 22722829](https://pubmed.ncbi.nlm.nih.gov/22722829/) · [Reuse guidance](../../REUSE.md)

## Earlier matrix

[Archived TSV](https://media.githubusercontent.com/media/ahmedmoustafa/gene-expression-datasets/main/datasets/medulloblastoma/medulloblastoma.tsv) · [Original checksums](../../matrix-manifest.csv)

- **Shape:** 54,675 probe sets × 73 samples
- **Scale:** $\log_2$ (no transformation needed)

### Archived measurements

Group prefixes are present in the matrix. Match [the sample sheet](medulloblastoma.samples.tsv) by Sample and verify the Condition column against each prefix. The archived matrix contains 73 of the 76 profiles described in GSE37418. The [MM2S analysis of GSE37418](https://pmc.ncbi.nlm.nih.gov/articles/PMC4827218/) reports eight WNT, ten SHH, 16 Group 3 and 39 Group 4 profiles, plus three outliers outside these groups. The four counts match the 73 supplied samples.
