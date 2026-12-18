# Gene Expression Datasets

![DNA](images/microarray.png)

A collection of published gene expression datasets, mostly from [microarray](https://en.wikipedia.org/wiki/DNA_microarray) and [RNA-seq](https://en.wikipedia.org/wiki/RNA-Seq) studies, packaged for teaching and reproducible analysis.

## Start here for student projects

[Download one curated RDS file per study](curated/README.md). Each file contains the matrix, matching sample records, feature annotations and measurement scale. See the [inventory](curated/inventory.csv) and [curation decisions](AUDIT-LOG.md). IRF6 keeps its separate classroom files for the sample matching exercise.

## Working with the archived matrices

After matching the sample key, supply a numeric matrix with unique feature and sample IDs in the original column order. This optional base R step preserves the input, sets aside AFFX controls and retains one copy of each exact expression profile. Review each flagged profile before using the result. See the [decision log and expected dimensions](AUDIT-LOG.md).

```r
source("scripts/analysis_view.R")
view = analysis_view(x)
view$controls
view$repeated
analysis_matrix = view$expression
# For a sample table with a unique id column
stopifnot(!anyDuplicated(samples$id), setequal(samples$id, colnames(x)))
analysis_samples = samples[match(view$retained, samples$id), , drop=FALSE]
stopifnot(identical(analysis_samples$id, colnames(analysis_matrix)))
```

## Layout

Each dataset lives in `datasets/{name}/` and contains:

- `{name}.tsv`: the canonical expression matrix (features as rows, samples as columns)
- PDF readings where supplied. Use the dataset notes to identify the study associated with each matrix
- `README.md`: dataset-level documentation, including the source citation, experimental design, sample breakdown, platform, the scale of the matrix (raw intensity, log2, log-ratio), and a one-line `pandas.read_table` snippet for loading
- Sample sheets / metadata files where applicable (`*.samples.tsv`, `*.meta.csv`)

## Archived datasets and original scales

Sorted approximately by analytical complexity. The first few are clean two-condition studies that drop into a standard differential-expression pipeline; the later ones include multi-condition designs, large cohorts with covariates, time courses, and RNA-seq.

| Dataset | Description | Organism | Samples | Scale | PMID | GEO |
|---------|-------------|----------|--------:|-------|------|-----|
| [IRF6](datasets/irf6) | Cleft lip and palate / IRF6 knockout | Mouse | 6 (3+3) | Linear intensity | [17041601](https://pubmed.ncbi.nlm.nih.gov/17041601/) | [GSE5800](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE5800) |
| [HDAC1](datasets/hdac1) | Histone deacetylase 1 KO in mouse ES cells | Mouse | 6 (3+3) | Linear intensity | [16940178](https://pubmed.ncbi.nlm.nih.gov/16940178/) | [GSE5583](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE5583) |
| [Huntington's](datasets/huntingtons) | HD blood transcriptomics | Human | 22 (10+12) | log2 | [17724341](https://pubmed.ncbi.nlm.nih.gov/17724341/) | [GSE8762](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE8762) |
| [Leukemia (Golub)](datasets/leukemia) | AML vs ALL classification | Human | 38 (27+11) | Signed, centered globally | [10521349](https://pubmed.ncbi.nlm.nih.gov/10521349/) |   |
| [Breast cancer](datasets/breast_cancer) | BRCA1/BRCA2 heterozygosity markers | Human | 26 (9+9+8) | log2 | [23341570](https://pubmed.ncbi.nlm.nih.gov/23341570/) | [GSE39976](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE39976) |
| [Primates diet](datasets/primates_diet) | Diet effects on mouse liver expression | Mouse | 24 (4 diets × 2 batches × 3) | Linear intensity | [18231591](https://pubmed.ncbi.nlm.nih.gov/18231591/) | [GSE6297](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE6297) |
| [Parkinson's](datasets/parkinsons) | Drug-naive PD blood transcriptomics | Human | 59 (19+40) | log2 | [26510930](https://pubmed.ncbi.nlm.nih.gov/26510930/) | [GSE72267](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE72267) |
| [Cognitive aging](datasets/cognitive_aging) | Hippocampal aging time course | Rat | 49 (5 ages) | Linear intensity | [19211887](https://pubmed.ncbi.nlm.nih.gov/19211887/) | [GSE9990](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE9990) |
| [Medulloblastoma](datasets/medulloblastoma) | Pediatric brain tumor subgroups | Human | 73 (4 subgroups) | log2 | [22722829](https://pubmed.ncbi.nlm.nih.gov/22722829/) | [GSE37418](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE37418) |
| [African apes](datasets/african_apes) | Human and African great ape fibroblasts | Multi-species | 39 (18+10+11) | Linear intensity | [12840040](https://pubmed.ncbi.nlm.nih.gov/12840040/) | [GSE426](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE426) |
| [COVID-19](datasets/covid19) | COVID-19 severity (RNA-seq, leukocytes) | Human | 126 (2×2 factorial) | log2(TPM+1) | [33096026](https://pubmed.ncbi.nlm.nih.gov/33096026/) | [GSE157103](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE157103) |
| [Cell cycle (Spellman)](datasets/cell_cycle) | Yeast cell cycle time course | Yeast | 14 time points | Log-ratio | [9843569](https://pubmed.ncbi.nlm.nih.gov/9843569/) | [GSE24](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE24) |

## Loading archived files

Every dataset loads with one URL pattern:

```python
import pandas as pd

DATASET = "irf6"  # or any name from the table above
URL = (f"https://media.githubusercontent.com/media/ahmedmoustafa/"
       f"gene-expression-datasets/main/datasets/{DATASET}/{DATASET}.tsv")
data = pd.read_table(URL, index_col=0)
```

Check the study record and dataset notes before transforming values. Array rows can represent probe sets or controls. The range alone cannot identify a transformation. See [matrix checks](MATRIX-CHECKS.md) for dimensions, file checksums and a reproducible validation command.

See the [audit and decision log](AUDIT-LOG.md) for study-specific corrections, evidence and open questions.

[Reproduce the NCBI GEO comparisons and build matrices at deposited precision](provenance/README.md).
