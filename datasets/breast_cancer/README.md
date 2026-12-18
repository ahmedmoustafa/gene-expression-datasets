# BRCA1 and BRCA2 carrier status

**How do irradiated lymphocytes from BRCA2 carriers compare with those from noncarriers?**

[Analysis ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/breast_cancer-analysis.zip) · [Supplied ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/breast_cancer.zip) · [Notebooks](../../notebooks/README.md) · [All studies](../../README.md#study-catalog)

Study code `breast_cancer` · Analysis units **log2** · [Scale and file definitions](../../curated/DICTIONARY.md)

Irradiated lymphocytes from carriers and noncarriers were assayed for expression differences. These measurements describe a blood-derived response to irradiation.

| Attribute | Curated release 2026-12-18.2 |
|---|---|
| Organism | Human |
| Tissue | Irradiated lymphocytes |
| Source | [GSE39976](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE39976) |
| Platform | [GPL571](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL571) |
| Expression | 22,215 features × 26 profiles |
| Groups | Ctrl (9), BRCA1 (9), BRCA2 (8) |
| Scale | log2 |

## Normalization

RMA quantile normalization (documented). GEO identifies the deposited values as RMA signals. The methods also describe later gene-wise median adjustment. Keep the deposited matrix and check whether Ctrl_6 influences comparisons with controls.

[Sample distributions, PCA and review flags](../../qc/README.md#breast_cancer) · [Evidence and analysis units](../../qc/normalization.tsv)

## Curation and interpretation

Retained all 26 profiles. The published filter for unchanged probes is incompletely specified. No filter was inferred from reported discovery counts. Removed 62 AFFX control probes to separate assay controls from biological features.

Feature IDs are probe sets. The GEO platform annotation preserves multiple assignments separated by ///. Retain the probe ID when a symbol is ambiguous or missing. 1,071 rows lack a symbol and 1,223 rows contain multiple annotated assignments.

[Sample table](../../curated/breast_cancer.samples.csv) · [Source mapping](../../provenance/README.md) · [Processing log](../../AUDIT-LOG.md)

## Citation

Salmon AY et al., 2013. Determination of molecular markers for BRCA1 and BRCA2 heterozygosity using gene expression profiling. Cancer Prev Res (Phila). [PMID 23341570](https://pubmed.ncbi.nlm.nih.gov/23341570/) · [Reuse guidance](../../REUSE.md)

## Earlier matrix

[Archived TSV](https://media.githubusercontent.com/media/ahmedmoustafa/gene-expression-datasets/main/datasets/breast_cancer/breast_cancer.tsv) · [Original checksums](../../matrix-manifest.csv)

- **Shape:** 22,277 probe sets × 26 samples
- **Scale:** $\log_2$ (no transformation needed)

### Archived measurements

This study examined gene expression in irradiated lymphocytes. The groups describe carrier status. Choose a planned contrast or an omnibus test. If the inferential family covers several contrasts, apply the adjustment to the combined set of P values. Separate adjustments within each contrast answer a different question.
