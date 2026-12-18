# Curated gene expression datasets

Expression matrices, sample metadata and feature annotations from **12 published studies** covering 481 profiles. The collection includes 11 microarray studies and one RNA sequencing study. Each study is distributed independently as tab-separated text in a ZIP archive.

[Python and R examples](curated/README.md) · [Data dictionary](curated/DICTIONARY.md) · [JSON catalog](curated/catalog.json) · [Citations and reuse](REUSE.md) · [Reproduce the release](REPRODUCIBILITY.md)

**Start an analysis** · The [Python and R examples](curated/README.md) return the supplied matrix and a separate analysis matrix. The same call works for every study. Ten studies use log₂-based values after preparation. Yeast retains signed ratios and leukemia retains standardized scores. [See the rules and interpretation](curated/README.md#analysis-scales).

[Normalization and quality control](qc/README.md) covers every study. **Medulloblastoma users** should replace earlier downloads. The supplied values are ln(signal + 20). The [updated readers](curated/README.md#analysis-scales) convert the base for analysis.

## Study catalog

Select a study title for its design, source, processing history and limitations. Download a ZIP for the complete dataset. No account, repository clone or specific programming language is required.

| Study | Organism | Profiles | Features | Supplied scale | Download |
|---|---|---:|---:|---|---|
| [African ape fibroblasts](datasets/african_apes/README.md) | Human, bonobo and gorilla | 38 | 12,558 | linear | [ZIP · 0.7 MB](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/african_apes.zip) |
| [BRCA1 and BRCA2 carrier status](datasets/breast_cancer/README.md) | Human | 26 | 22,215 | log2 | [ZIP · 3.4 MB](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/breast_cancer.zip) |
| [Yeast cell cycle](datasets/cell_cycle/README.md) | Saccharomyces cerevisiae | 14 | 4,830 | signed log ratio | [ZIP · 0.2 MB](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/cell_cycle.zip) |
| [Hippocampal aging](datasets/cognitive_aging/README.md) | Rat | 49 | 15,866 | linear | [ZIP · 1.9 MB](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/cognitive_aging.zip) |
| [COVID-19 and intensive care](datasets/covid19/README.md) | Human | 126 | 18,318 | log2(TPM + 1) | [ZIP · 9.2 MB](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/covid19.zip) |
| [HDAC1 knockout in embryonic stem cells](datasets/hdac1/README.md) | Mouse | 6 | 12,422 | linear | [ZIP · 0.3 MB](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/hdac1.zip) |
| [Huntington’s disease in blood](datasets/huntingtons/README.md) | Human | 22 | 54,613 | log2 | [ZIP · 10.1 MB](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/huntingtons.zip) |
| [Irf6 knockout in embryonic skin](datasets/irf6/README.md) | Mouse | 6 | 45,037 | linear | [ZIP · 1.3 MB](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/irf6.zip) |
| [Acute leukemia](datasets/leukemia/README.md) | Human | 38 | 7,071 | within-array z score | [ZIP · 1.5 MB](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/leukemia.zip) |
| [Medulloblastoma subgroups](datasets/medulloblastoma/README.md) | Human | 73 | 54,613 | natural log | [ZIP · 14.0 MB](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/medulloblastoma.zip) |
| [Parkinson’s disease in blood](datasets/parkinsons/README.md) | Human | 59 | 22,215 | log2 | [ZIP · 7.4 MB](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/parkinsons.zip) |
| [Diet and liver expression](datasets/primates_diet/README.md) | Mouse | 24 | 45,037 | log2 RMA | [ZIP · 9.0 MB](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/primates_diet.zip) |

## Using the data

Extract a ZIP and open its study folder. The first column of `expression.tsv.gz` contains feature IDs. The remaining column names match `samples.tsv` in order. Use `features.tsv` to look up annotations. Preserve feature IDs when symbols are ambiguous or absent.

**Check the scale before analysis.** Values may be linear intensities, log-transformed expression, log ratios or standardized scores. The COVID-19 study contains transformed TPM measurements. Count-based RNA sequencing models require a different input. Matching column layouts do not make measurements from different platforms directly comparable.

## Provenance and versions

Collection **2026-12-18.3** (medulloblastoma archive .3, eleven unchanged archives .2) uses the authors’ deposited processed measurements or the historical Golub training data. Study pages identify the source publication and describe each selection or transformation. Cite the original investigators and record the release and [archive checksum](curated/checksums.sha256).

- [Source files and sample mappings](provenance/README.md) document how the profiles were identified.
- [Curation log](AUDIT-LOG.md) records changes, justifications and unresolved discrepancies.
- [Archived matrices](datasets/README.md) and [RDS downloads](curated/README.md#rds-compatibility) support earlier analyses.

[Report a data issue](https://github.com/ahmedmoustafa/gene-expression-datasets/issues) · [Contribute a study](CONTRIBUTING.md)
