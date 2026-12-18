# COVID-19 and intensive care

**How does the comparison change after accounting for intensive care status?**

[Analysis ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/covid19_analysis.zip) · [Supplied ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/covid19.zip) · [Notebooks](../../notebooks/README.md) · [All studies](../../README.md#study-catalog)

> [!IMPORTANT]
> **Two editions, same IDs.** The Analysis archive (`covid19_analysis.zip`) is ready for the [notebooks](../../notebooks/README.md) and the worked examples. The Supplied archive (`covid19.zip`) keeps the deposited scale. If a course or another notebook asks for the study ZIP by its code, download the Supplied archive.

Study code `covid19` · Analysis units **log2(TPM + 1)** · [Scale and file definitions](../../curated/data_dictionary.md)

Hospitalized patients are grouped by COVID-19 status. ICU status is observational. Age and sex are incompletely recorded.

## About the study

Overmyer and colleagues measured RNA in blood leukocytes from 126 hospitalized patients, 100 with COVID-19 and 26 without, as part of a study that also measured proteins, lipids and metabolites. About half of the patients were treated in intensive care. Patients were not assigned to groups, so differences in age, sex and severity between the groups can influence any comparison.

## Start here

| Starter feature | Comparison | Analysis units |
|---|---|---|
| `DEFA4` | COVID minus NONCOVID | log2(TPM + 1) |

**Predict.** DEFA4 is produced by neutrophils. If severe illness of any kind raises neutrophil transcripts, how should the comparison look inside the ICU group?

<details>
<summary>Check what the data show</summary>

The mean is 6.421 in patients with COVID-19 and 4.182 in the others, a difference of **+2.24** in log₂(TPM + 1). The difference remains within the ICU (+2.55) and outside it (+2.21). The [covariate example](../../worked_examples.md#3-covariates-does-severity-explain-the-difference) works through the comparison.

</details>

Both notebooks open with this feature when you enter the study code `covid19`.

## Study record

> [!WARNING]
> **987 genes cannot be tested within ICU strata.** They have zero TPM in every sample of two or more of the four cells formed by COVID-19 status and ICU status. The comparison of all COVID-19 with all other patients is unaffected. For a stratified comparison, exclude them by ID with [qc_untestable_features.tsv](../../qc/qc_untestable_features.tsv). See the [quality guide](../../qc/README.md#features-that-a-two-sample-test-cannot-evaluate).

| Attribute | Supplied edition, input revision 2026-12-18.2 |
|---|---|
| Organism | Human |
| Tissue | Leukocytes (isolated from whole blood) |
| Source | [GSE157103](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE157103) |
| Platform | [GPL24676](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL24676) |
| Expression | 18,318 features × 126 profiles |
| Groups | COVID (100), NONCOVID (26) |
| Scale | log2(TPM + 1) |

## Normalization

RSEM transcripts per million (documented). TPM scales each transcript by its length and each library to a total of one million. It does not correct for differences in RNA composition between samples. Zero fractions range from 14.4% to 24.8%. Check severity, cell composition and covariates before interpreting differences. Use counts and an appropriate count workflow for count-based inference. Do not quantile normalize the TPM matrix.

[Sample distributions, PCA and review flags](../../qc/README.md#covid19) · [Evidence and analysis units](../../qc/qc_normalization.tsv)

## Curation and interpretation

We computed log2(TPM + 1) from the deposited supplement at full precision. We excluded 1,154 all-zero genes. We retained all participants without imputing covariates.

The gene symbols are the supplied row labels. No additional gene ID mapping was inferred. Every row has a symbol, and no row carries multiple assignments.

[Sample table](../../curated/covid19_samples.csv) · [Source mapping](../../provenance/README.md) · [Processing log](../../docs/audit_log.md)

## Citation

Overmyer KA et al., 2021. Large-Scale Multi-omic Analysis of COVID-19 Severity. Cell Syst. [PMID 33096026](https://pubmed.ncbi.nlm.nih.gov/33096026/) · [Reuse guidance](../../reuse_and_citation.md)

## Earlier matrix

<details>
<summary>Earlier archived matrix (kept for provenance only)</summary>

[Archived TSV](https://media.githubusercontent.com/media/ahmedmoustafa/gene-expression-datasets/main/datasets/covid19/covid19.tsv) · [Original checksums](../../provenance/archived_matrix_manifest.csv)

- **Shape:** 18,318 genes × 126 samples
- **Scale:** log₂(TPM + 1) (no transformation needed)

**Notes on the archived measurements.**

Match [the metadata](covid19_metadata.csv) by sample. The matrix includes 100 COVID and 26 NONCOVID profiles. One age is missing and a different profile has unknown sex. A complete-case analysis requiring age and recorded male or female sex has 124 observations. Report the analytic denominator. Model the supplied log2(TPM + 1) values as continuous measurements. ICU status is observational. A comparison within one stratum differs from an interaction test.

</details>
