# COVID-19 and intensive care

**How does the comparison change after accounting for intensive care status?**

[Analysis ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/covid19-analysis.zip) · [Supplied ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/covid19.zip) · [Notebooks](../../notebooks/README.md) · [All studies](../../README.md#study-catalog)

Study code `covid19` · Analysis units **log2(TPM + 1)** · [Scale and file definitions](../../curated/DICTIONARY.md)

Hospitalized patients are grouped by COVID-19 status. ICU status is observational. Age and sex are incompletely recorded.

| Attribute | Curated release 2026-12-18.2 |
|---|---|
| Organism | Human |
| Tissue | Leukocytes (isolated from whole blood) |
| Source | [GSE157103](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE157103) |
| Platform | [GPL24676](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL24676) |
| Expression | 18,318 features × 126 profiles |
| Groups | COVID (100), NONCOVID (26) |
| Scale | log2(TPM + 1) |

## Normalization

RSEM transcripts per million (documented). TPM accounts for transcript length and library composition through relative abundance. Zero fractions range from 14.4% to 24.8%. Check severity, cell composition and covariates before interpreting differences. Use counts and an appropriate count workflow for count-based inference. Do not quantile normalize the TPM matrix.

[Sample distributions, PCA and review flags](../../qc/README.md#covid19) · [Evidence and analysis units](../../qc/normalization.tsv)

## Curation and interpretation

Computed log2(TPM + 1) from the deposited supplement at full precision. Excluded 1,154 all-zero genes. Retained all participants without imputing covariates.

The gene symbols are the supplied row labels. No additional gene ID mapping was inferred. 0 rows lack a symbol and 0 rows contain multiple annotated assignments.

[Sample table](../../curated/covid19.samples.csv) · [Source mapping](../../provenance/README.md) · [Processing log](../../AUDIT-LOG.md)

## Citation

Overmyer KA et al., 2021. Large-Scale Multi-omic Analysis of COVID-19 Severity. Cell Syst. [PMID 33096026](https://pubmed.ncbi.nlm.nih.gov/33096026/) · [Reuse guidance](../../REUSE.md)

## Earlier matrix

[Archived TSV](https://media.githubusercontent.com/media/ahmedmoustafa/gene-expression-datasets/main/datasets/covid19/covid19.tsv) · [Original checksums](../../matrix-manifest.csv)

- **Shape:** 18,318 genes × 126 samples
- **Scale:** $\log_2(\text{TPM} + 1)$ (no transformation needed)

### Archived measurements

Match [the metadata](covid19.meta.csv) by sample. The matrix includes 100 COVID and 26 NONCOVID profiles. One age is missing and a different profile has unknown sex. A complete-case analysis requiring age and recorded male or female sex has 124 observations. Report the analytic denominator. Model the supplied log2(TPM + 1) values as continuous measurements. ICU status is observational. A comparison within one stratum differs from an interaction test.
