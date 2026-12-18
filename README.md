# Curated gene expression datasets

This collection brings together **12 published studies and 481 expression profiles** for teaching and for method evaluation: 11 microarray studies and one RNA sequencing study, covering five organisms. Each study is distributed as a ZIP archive that contains the measurements, a sample table, a feature table and a record of the source. Every archive has the same layout, so one piece of code reads all twelve.

[First study](first_study.md) · [Study catalog](#study-catalog) · [Worked examples](worked_examples.md) · [Notebooks](notebooks/README.md) · [Teaching guide](teaching_guide.md) · [Glossary](glossary.md) · [Citation and reuse](reuse_and_citation.md)

## Where to begin

| Your goal | Start here |
|---|---|
| Read an expression matrix for the first time | [Compare six mouse samples](first_study.md). The example needs no software and takes about 20 minutes. |
| Analyze a study in R or Python | Download an **Analysis** archive from the catalog and open it in the [R](notebooks/explore_r.ipynb) or [Python](notebooks/explore_python.ipynb) notebook. |
| Learn how design changes the analysis | Follow the [worked examples](worked_examples.md) on batch, time series, covariates and standardized units. |
| Teach with real data | Choose an exercise by learning objective in the [teaching guide](teaching_guide.md). |
| Change the preprocessing or review a publication | Download a **Supplied** archive, which keeps the scale of the public deposit. |

> [!IMPORTANT]
> Each study has two archives with identical sample and feature IDs. **Analysis** (`<study>_analysis.zip`) is ready for plots and models. **Supplied** (`<study>.zip`) keeps the deposited scale. A course or notebook expects one of the two, so check its instructions before you download. The public notebooks read the Analysis archive.

## Study catalog

Each row describes one study, and the study name links to its record. A **profile** is one column of the expression matrix, which holds the measurements of one sample. A **feature** is one row, such as a probe set or a gene. The scale column shows the supplied edition.

| Study | Organism | Profiles | Features | Supplied scale | ZIP downloads |
|---|---|---:|---:|---|---|
| [African ape fibroblasts](datasets/african_apes/README.md) | Human, bonobo and gorilla | 38 | 12,558 | linear | [Analysis](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/african_apes_analysis.zip) · [Supplied](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/african_apes.zip) |
| [BRCA1 and BRCA2 carrier status](datasets/breast_cancer/README.md) | Human | 26 | 22,215 | log2 | [Analysis](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/breast_cancer_analysis.zip) · [Supplied](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/breast_cancer.zip) |
| [Yeast cell cycle](datasets/cell_cycle/README.md) | Saccharomyces cerevisiae | 14 | 4,830 | signed log ratio | [Analysis](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/cell_cycle_analysis.zip) · [Supplied](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/cell_cycle.zip) |
| [Hippocampal aging](datasets/cognitive_aging/README.md) | Rat | 49 | 15,866 | linear | [Analysis](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/cognitive_aging_analysis.zip) · [Supplied](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/cognitive_aging.zip) |
| [COVID-19 and intensive care](datasets/covid19/README.md) | Human | 126 | 18,318 | log2(TPM + 1) | [Analysis](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/covid19_analysis.zip) · [Supplied](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/covid19.zip) |
| [HDAC1 knockout in embryonic stem cells](datasets/hdac1/README.md) | Mouse | 6 | 12,422 | linear | [Analysis](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/hdac1_analysis.zip) · [Supplied](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/hdac1.zip) |
| [Huntington’s disease in blood](datasets/huntingtons/README.md) | Human | 22 | 54,613 | log2 | [Analysis](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/huntingtons_analysis.zip) · [Supplied](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/huntingtons.zip) |
| [Irf6 knockout in embryonic skin](datasets/irf6/README.md) | Mouse | 6 | 45,037 | linear | [Analysis](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/irf6_analysis.zip) · [Supplied](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/irf6.zip) |
| [Acute leukemia](datasets/leukemia/README.md) | Human | 38 | 7,071 | within-array z score | [Analysis](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/leukemia_analysis.zip) · [Supplied](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/leukemia.zip) |
| [Medulloblastoma subgroups](datasets/medulloblastoma/README.md) | Human | 73 | 54,613 | natural log | [Analysis](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/medulloblastoma_analysis.zip) · [Supplied](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/medulloblastoma.zip) |
| [Parkinson’s disease in blood](datasets/parkinsons/README.md) | Human | 59 | 22,215 | log2 | [Analysis](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/parkinsons_analysis.zip) · [Supplied](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/parkinsons.zip) |
| [Diet and liver expression](datasets/primates_diet/README.md) | Mouse | 24 | 45,037 | log2 RMA | [Analysis](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/primates_diet_analysis.zip) · [Supplied](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/primates_diet.zip) |

## Read the data

The measurements pass through three stages, and the collection keeps all of them.

```mermaid
flowchart TD
    G["Public deposit<br/>GEO series or golubEsets"] --> S
    G -. "earlier export, kept for provenance" .-> R["Archived matrix<br/>datasets/&lt;study&gt;/&lt;study&gt;.tsv"]
    S["Supplied edition<br/>curated/&lt;study&gt;.zip<br/>deposited scale, control probes removed"] --> Q{"Already on a<br/>log2-based scale?"}
    Q -- "yes: 7 studies, values unchanged" --> A["Analysis edition<br/>analysis/&lt;study&gt;_analysis.zip"]
    Q -- "no: 5 studies<br/>log2(x), log2(x + 1) or x / ln(2)" --> A
    S --> C["Choose Supplied to apply<br/>your own transformation"]
    A --> N["Choose Analysis for the<br/>notebooks and worked examples"]
```

The [analysis edition](analysis/README.md) uses log₂-based values wherever a logarithm is meaningful. Two studies are exceptions: the yeast series keeps its signed log₂ ratios, and the leukemia study keeps standardized scores. The [supplied edition](curated/README.md) preserves the scale of the public deposit. Both editions are tab-separated text, and the [data dictionary](curated/data_dictionary.md) defines every file and column. The archived matrices under [datasets](datasets/README.md) are earlier exports that remain available for provenance only.

> [!WARNING]
> Check the units before you interpret a difference. The analysis files need no further logarithm. Values from different studies cannot be pooled, because the platforms and processing methods differ. The COVID-19 archive contains transformed TPM values, which are unsuitable as input for count-based models such as DESeq2 or edgeR.

## Check the evidence

- The [quality reports](qc/README.md) show the distribution of each sample, the relationships between samples and the 22 profiles that deserve a closer look.
- The [biological checks](validation/README.md) compare selected results with the original publications and measure how much individual samples influence them.
- The [source records](provenance/README.md) connect every archive to its public deposit, with checksums and sample mappings.
- The [audit log](docs/audit_log.md) records each curation decision and each correction.

## Reuse and reproduce

The current release is **collection v1.0.1**. It changes documentation, notebooks, file names and the analysis archives. The supplied archives are byte-identical to v1.0.0, and each carries its own input revision (2026-12-18.2, or 2026-12-18.3 for medulloblastoma). When you report an analysis, record the collection version, the study code, the edition and the archive checksum, and cite the original investigators together with the collection.

[Citation and reuse](reuse_and_citation.md) · [Reproduce the release](reproducibility.md) · [Changes](CHANGELOG.md) · [Contribute](CONTRIBUTING.md) · [Report an issue](https://github.com/ahmedmoustafa/gene-expression-datasets/issues)
