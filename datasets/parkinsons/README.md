# Parkinson’s disease in blood

**Do independent probes for the same blood marker agree?**

[Analysis ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/parkinsons-analysis.zip) · [Supplied ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/parkinsons.zip) · [Notebooks](../../notebooks/README.md) · [All studies](../../README.md#study-catalog)

Study code `parkinsons` · Analysis units **log2** · [Scale and file definitions](../../curated/DICTIONARY.md)

Blood expression was measured in 40 people with drug-naive sporadic Parkinson’s disease and 19 controls.

| Attribute | Curated release 2026-12-18.2 |
|---|---|
| Organism | Human |
| Tissue | Whole blood |
| Source | [GSE72267](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE72267) |
| Platform | [GPL571](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL571) |
| Expression | 22,215 features × 59 profiles |
| Groups | Ctrl (19), PD (40) |
| Scale | log2 |

## Normalization

RMA normalization (documented). The authors describe RMA before subsequent filtering. Compare results with and without Ctrl19 and retain the recorded identifiers.

[Sample distributions, PCA and review flags](../../qc/README.md#parkinsons) · [Evidence and analysis units](../../qc/normalization.tsv)

## Curation and interpretation

Retained all 59 deposited profiles and the original gaps in the sample numbering. Removed 62 AFFX control probes to separate assay controls from biological features.

Feature IDs are probe sets. The GEO platform annotation preserves multiple assignments separated by ///. Retain the probe ID when a symbol is ambiguous or missing. 1,071 rows lack a symbol and 1,223 rows contain multiple annotated assignments.

[Sample table](../../curated/parkinsons.samples.csv) · [Source mapping](../../provenance/README.md) · [Processing log](../../AUDIT-LOG.md)

## Citation

Calligaris R et al., 2015. Blood transcriptomics of drug-naive sporadic Parkinson's disease patients. BMC Genomics. [PMID 26510930](https://pubmed.ncbi.nlm.nih.gov/26510930/) · [Reuse guidance](../../REUSE.md)

## Earlier matrix

[Archived TSV](https://media.githubusercontent.com/media/ahmedmoustafa/gene-expression-datasets/main/datasets/parkinsons/parkinsons.tsv) · [Original checksums](../../matrix-manifest.csv)

- **Shape:** 22,277 probe sets × 59 samples
- **Scale:** $\log_2$ (no transformation needed)

### Archived measurements

Use the 19 Ctrl and 40 PD columns present in this file. Preserve gaps in the numeric suffixes. A simple contrast describes an association. Verify any demographic covariates against original sample records before fitting an adjusted model.
