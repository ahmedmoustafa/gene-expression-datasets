# Curated gene expression datasets

Explore how gene activity varies across organisms, tissues and experimental conditions. This collection brings together **12 published studies and 481 expression profiles**, including 11 microarray studies and one RNA sequencing study. Each download includes measurements, sample information, feature annotations and a source record.

[First study](FIRST-STUDY.md) · [Study catalog](#study-catalog) · [R and Python notebooks](notebooks/README.md) · [Quality control](qc/README.md) · [Biological checks](validation/README.md) · [Citation and reuse](REUSE.md)

## Where to begin

| Your goal | A useful starting point |
|---|---|
| Read an expression matrix for the first time | [Compare six mouse samples](FIRST-STUDY.md). Predict the direction of a change and check your calculation without software. |
| Analyze a dataset | Choose **Analysis** below. Open the ZIP in the [Python](notebooks/explore-python.ipynb) or [R](notebooks/explore-r.ipynb) notebook, or extract the tables for other software. |
| Review a publication or adapt the preprocessing | Choose **Supplied** for the curated measurements before the optional analysis step. Follow the study title to the paper, sample selection and limitations. |
| Teach with real data | [Choose an exercise](TEACHING.md) by learning objective. Each includes a question, a check and a common interpretation error. |

## Study catalog

Each row describes one study. Profiles are columns of the expression matrix. Features are measured rows, such as probe sets or genes. A participant can contribute more than one profile in an expression study. Use the study record to identify the experimental unit.

| Study | Organism | Profiles | Features | Supplied scale | ZIP downloads |
|---|---|---:|---:|---|---|
| [African ape fibroblasts](datasets/african_apes/README.md) | Human, bonobo and gorilla | 38 | 12,558 | linear | [Analysis](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/african_apes-analysis.zip) · [Supplied](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/african_apes.zip) |
| [BRCA1 and BRCA2 carrier status](datasets/breast_cancer/README.md) | Human | 26 | 22,215 | log2 | [Analysis](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/breast_cancer-analysis.zip) · [Supplied](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/breast_cancer.zip) |
| [Yeast cell cycle](datasets/cell_cycle/README.md) | Saccharomyces cerevisiae | 14 | 4,830 | signed log ratio | [Analysis](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/cell_cycle-analysis.zip) · [Supplied](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/cell_cycle.zip) |
| [Hippocampal aging](datasets/cognitive_aging/README.md) | Rat | 49 | 15,866 | linear | [Analysis](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/cognitive_aging-analysis.zip) · [Supplied](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/cognitive_aging.zip) |
| [COVID-19 and intensive care](datasets/covid19/README.md) | Human | 126 | 18,318 | log2(TPM + 1) | [Analysis](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/covid19-analysis.zip) · [Supplied](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/covid19.zip) |
| [HDAC1 knockout in embryonic stem cells](datasets/hdac1/README.md) | Mouse | 6 | 12,422 | linear | [Analysis](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/hdac1-analysis.zip) · [Supplied](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/hdac1.zip) |
| [Huntington’s disease in blood](datasets/huntingtons/README.md) | Human | 22 | 54,613 | log2 | [Analysis](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/huntingtons-analysis.zip) · [Supplied](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/huntingtons.zip) |
| [Irf6 knockout in embryonic skin](datasets/irf6/README.md) | Mouse | 6 | 45,037 | linear | [Analysis](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/irf6-analysis.zip) · [Supplied](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/irf6.zip) |
| [Acute leukemia](datasets/leukemia/README.md) | Human | 38 | 7,071 | within-array z score | [Analysis](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/leukemia-analysis.zip) · [Supplied](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/leukemia.zip) |
| [Medulloblastoma subgroups](datasets/medulloblastoma/README.md) | Human | 73 | 54,613 | natural log | [Analysis](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/medulloblastoma-analysis.zip) · [Supplied](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/medulloblastoma.zip) |
| [Parkinson’s disease in blood](datasets/parkinsons/README.md) | Human | 59 | 22,215 | log2 | [Analysis](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/parkinsons-analysis.zip) · [Supplied](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/parkinsons.zip) |
| [Diet and liver expression](datasets/primates_diet/README.md) | Mouse | 24 | 45,037 | log2 RMA | [Analysis](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/primates_diet-analysis.zip) · [Supplied](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/primates_diet.zip) |

## Read the data

The two editions have matching sample and feature IDs. The [analysis edition](analysis/README.md) uses log₂-based values where appropriate. Yeast retains signed log ratios and leukemia retains standardized scores. The [supplied edition](curated/README.md) preserves the scale used in curation. Both use portable tab-separated text. [Earlier R objects](curated/README.md#rds-compatibility) remain available.

> [!NOTE]
> Check the units before interpreting a difference. The analysis files are ready to use without a second logarithm. Processed values from different platforms cannot be pooled directly. The COVID-19 archive contains transformed TPM measurements, which are unsuitable as input to count-based models.

## Check the evidence

- [Data dictionary](curated/DICTIONARY.md) explains identifiers, missing values and measurement scales.
- [Quality reports](qc/README.md) show distributions, sample relationships and profiles worth reviewing.
- [Biological checks](validation/README.md) compare selected results with published evidence and show how much individual samples matter.
- [Sources and sample mappings](provenance/README.md) connect the [archived files](datasets/README.md) to public deposits.

## Reuse and reproduce

Collection **v1.0.0** retains the earlier input versions listed in the [source catalog](curated/catalog.json). Record the collection version, study code, edition and checksum. Cite the investigators and the original deposit alongside the collection.

[Analysis index](analysis/index.tsv) · [Reproduce the release](REPRODUCIBILITY.md) · [Changes](CHANGELOG.md) · [Audit log](AUDIT-LOG.md) · [Contribute](CONTRIBUTING.md) · [Report an issue](https://github.com/ahmedmoustafa/gene-expression-datasets/issues)
