# BRCA1 / BRCA2 heterozygosity expression markers

**Source:** Salmon AY et al., 2013. *Determination of molecular markers for BRCA1 and BRCA2 heterozygosity using gene expression profiling*. Cancer Prev Res (Phila). PMID: [23341570](https://pubmed.ncbi.nlm.nih.gov/23341570/)

## Background

The study compared responses to irradiation in lymphocytes from BRCA1 and BRCA2 mutation carriers and controls.

## Experimental design

| | |
|---|---|
| Organism | Human |
| Tissue | Irradiated lymphocytes |
| Conditions | Ctrl (9), BRCA1 (9), BRCA2 (8) |
| Samples | 26 |
| Platform | Affymetrix Human Genome U133A Array |

## File: `breast_cancer.tsv`

- **Shape:** 22,277 probe sets × 26 samples
- **Scale:** $\log_2$ (no transformation needed)

## Notes

This study examined gene expression in irradiated lymphocytes. The groups describe carrier status. Choose a planned contrast or an omnibus test. If the inferential family covers several contrasts, apply the adjustment to the combined set of P values. Separate adjustments within each contrast answer a different question.

## Load

### Python

```python
import pandas as pd

URL = ("https://media.githubusercontent.com/media/ahmedmoustafa/"
       "gene-expression-datasets/main/datasets/breast_cancer/breast_cancer.tsv")
data = pd.read_table(URL, index_col=0)
data.shape
```

### R

```r
url <- paste0("https://media.githubusercontent.com/media/ahmedmoustafa/",
              "gene-expression-datasets/main/datasets/breast_cancer/breast_cancer.tsv")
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

## [GEO verification](../../provenance/README.md)

All 22,277 probe sets agree exactly across 26 samples in [GSE39976](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE39976). Agreement of measurements does not imply identical statistical methods.
