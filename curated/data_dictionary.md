# Data dictionary

The ZIP contains one folder named after the study. TSV files use UTF-8, a header row, tab separators and LF line endings. Fields are unquoted. Empty metadata cells represent unavailable values. A zero is an observed number. Treat identifiers as text, including purely numeric accessions. All curated expression values are finite.

## Two editions

The supplied ZIP uses `expression.tsv.gz`. The [analysis ZIP](../analysis/README.md) uses `analysis.tsv.gz` with the same labels. Its `units.tsv` records the input scale and transformation. The `provenance.json` record includes source metadata and normalization evidence. The files below describe the supplied edition.

## expression.tsv.gz

Rows represent features. The first field, `id`, matches `features.tsv` in order. Each remaining field contains measurements for the sample named in the header. Those names match the `id` column of `samples.tsv` in order. Parse values as double precision with a decimal point. Preserve signs. The study record specifies the scale.

| Scale | Interpretation |
|---|---|
| natural log | Medulloblastoma ln(signal + 20). Divide by ln(2) for log₂(signal + 20). |
| linear | Processed array intensity. Check zeros before applying a logarithm. |
| log2 or log2 RMA | Log₂ expression. RMA denotes robust multi-array average. Do not take a second logarithm. |
| signed log ratio | Relative expression across the yeast time series. |
| within-array z score | Clipped, log-transformed values centered and divided by the sample standard deviation within each array. Differences are in standardized units. |
| log2(TPM + 1) | Transformed transcripts per million. The counts before normalization are unavailable in this table. |

## samples.tsv

| Field | Type | Meaning |
|---|---|---|
| id | text | Unique column name within this study |
| accession | text | GEO sample accession or historical Golub sample number |
| group | category | Biological condition or subgroup. The study record lists observed labels and counts. |
| batch | category | Liver array processing batch, 1 or 2 |
| replicate | integer | Replicate within diet and batch |
| hours | decimal | Elapsed time from the start of the yeast series |
| position | integer | Chronological index starting at 1 |
| age | integer | Age in years, when recorded in the COVID-19 cohort |
| sex | category | Source label. The value unknown is retained explicitly. |
| severity | category | ICU or NonICU status in the observational cohort |

Only the first three columns are universal. Numeric suffixes do not establish pairing. A sample accession identifies a profile and does not by itself prove independence.

## features.tsv

| Field | Type | Meaning |
|---|---|---|
| id | text | Probe set, yeast ORF or deposited RNA sequencing gene label |
| symbol | text | Gene symbol or reported label where available |
| gene_id | text | NCBI Gene identifier or multiple assignments, where available |
| ambiguous | boolean | TRUE if the annotation contains the multiple-assignment separator `///`, otherwise FALSE |

A FALSE flag does not guarantee an up-to-date or unique biological mapping. Multiple probes can represent one gene. Retain IDs when joining tables. For enrichment analysis, record the mapping rule and the eligible background. The ape study uses a human platform.

## Features without variation

All values are finite, but a feature can have the same value in every sample of a group, for example at a detection floor or at zero. A two-sample test cannot evaluate a feature that is constant in both groups. [qc_untestable_features.tsv](../qc/qc_untestable_features.tsv) lists these features (368 in the ape study and 987 in the COVID-19 study), and the [quality guide](../qc/README.md#features-that-a-two-sample-test-cannot-evaluate) explains how to exclude them. The other ten studies have none.

## Normalization and diagnostics

Join [normalization metadata](../qc/qc_normalization.tsv) to the catalog on study and version. The method and evidence fields describe upstream processing. The analysis rule and units describe the helper output. [Study statistics](../qc/qc_studies.tsv) summarize ranges and PCA variance percentages. Join [profile statistics](../qc/qc_samples.tsv) by study and id. Position starts at one. Supplied median uses the stored matrix. Other percentiles, zeros, IQR, median correlation and PC scores use the analysis matrix. An empty review field means no flag under the [screening rule](../qc/README.md).

## Other files

- `metadata.json` records the citation, release, design, tissue, platform, source, scale, group sizes, annotation and processing. `rows` and `samples` give final dimensions. `controls` and `duplicates` count exclusions at the control and duplicate removal step only. `no_symbol` and `ambiguous` count affected retained features.
- `study.tsv` repeats the essential identifiers, scale and dimensions as one row for tools without a JSON reader.
- `README.md` contains study-specific interpretation and import examples.
- `checksums.sha256` covers the other six members in the folder. [External checksums](supplied_checksums.sha256) cover the ZIP archives.

[Catalog](../README.md) · [Python and R examples](README.md)
