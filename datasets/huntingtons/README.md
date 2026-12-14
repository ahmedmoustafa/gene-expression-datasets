# Huntington's disease blood transcriptomics

**Source:** *Analysis of potential transcriptomic biomarkers for Huntington’s disease in peripheral blood* (2007). PMID: [17724341](https://pubmed.ncbi.nlm.nih.gov/17724341/) | GEO: [GSE8762](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE8762)

## Background

Huntington's disease (HD) is a fatal neurodegenerative disorder caused by an expanded CAG repeat in the *HTT* gene. This study profiled blood from HD patients and matched controls to identify peripheral expression signatures that could serve as biomarkers for disease progression and therapeutic response.

## Experimental design

| | |
|---|---|
| Organism | Human |
| Tissue | Peripheral blood lymphocytes |
| Conditions | Ctrl (10), HD (12) |
| Samples | 22 |
| Platform | Affymetrix Human Genome U133 Plus 2.0 Array ([GPL570](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL570)) |

## File: `huntingtons.tsv`

- **Shape:** 54,675 probe sets × 22 samples
- **Scale:** $\log_2$ (no transformation needed)

## Notes

The headers repeat Ctrl ten times and HD twelve times. Use [the sample key](huntingtons.samples.csv) in file order before reordering any columns. The feature identifiers and 22 measurements in each of the 54,675 rows agree with the [GSE8762 series matrix](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE8nnn/GSE8762/matrix/GSE8762_series_matrix.txt.gz). The sample accessions follow that file. The accompanying Borovecki et al. [paper](https://pubmed.ncbi.nlm.nih.gov/16043692/) is earlier related work. For this matrix, cite PMID 17724341.

## Load

### Python

```python
import pandas as pd

URL = ("https://media.githubusercontent.com/media/ahmedmoustafa/"
       "gene-expression-datasets/main/datasets/huntingtons/huntingtons.tsv")
data = pd.read_table(URL, index_col=0)
data.shape
```

### R

```r
url <- paste0("https://media.githubusercontent.com/media/ahmedmoustafa/",
              "gene-expression-datasets/main/datasets/huntingtons/huntingtons.tsv")
data <- read.delim(url, row.names = 1, check.names = FALSE)
dim(data)
```

## First exploration

Beyond the load, get an immediate sense of the data:

### Python

```python
data.describe().T[["min", "50%", "max"]].head(8)
```

### R

```r
sapply(data[, 1:min(8, ncol(data))],
       function(x) c(min = min(x), median = median(x), max = max(x)))
```

Inspect the sample labels, missing values and range together with the documented processing history. Numeric ranges alone cannot determine the measurement scale.
