# COVID-19 severity blood transcriptomics

**Source:** Overmyer KA et al., 2021. *Large-Scale Multi-omic Analysis of COVID-19 Severity*. Cell Syst. PMID: [33096026](https://pubmed.ncbi.nlm.nih.gov/33096026/) | GEO: [GSE157103](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE157103)

## Background

The original study examined several molecular measurements in hospitalized patients. This file contains the leukocyte transcriptomic subset.

## Experimental design

| | |
|---|---|
| Organism | Human |
| Tissue | Leukocytes (isolated from whole blood) |
| Conditions | 2x2 factorial: ICU+COVID (50), NonICU+COVID (50), ICU+NonCOVID (16), NonICU+NonCOVID (10) |
| Samples | 126 |
| Platform | Illumina NovaSeq 6000 (RNA-seq, polyA, TruSeq Stranded mRNA) ([GPL24676](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL24676)) |

## File: `covid19.tsv`

- **Shape:** 18,318 genes × 126 samples
- **Scale:** $\log_2(\text{TPM} + 1)$ (no transformation needed)

## Notes

Match [the metadata](covid19.meta.csv) by sample. The matrix includes 100 COVID and 26 NONCOVID profiles. One age is missing and a different profile has unknown sex. A complete-case analysis requiring age and recorded male or female sex has 124 observations. Report the analytic denominator. Model the supplied log2(TPM + 1) values as continuous measurements. ICU status is observational. A comparison within one stratum differs from an interaction test.

## Load

### Python

```python
import pandas as pd

URL = ("https://media.githubusercontent.com/media/ahmedmoustafa/"
       "gene-expression-datasets/main/datasets/covid19/covid19.tsv")
data = pd.read_table(URL, index_col=0)
data.shape
```

### R

```r
url <- paste0("https://media.githubusercontent.com/media/ahmedmoustafa/",
              "gene-expression-datasets/main/datasets/covid19/covid19.tsv")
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

All 18,318 rows match log2(1 + TPM) rounded to four decimals. The other 1,154 genes are zero throughout the supplied cohort. The verification script preserves them and the full transformed precision for sensitivity checks.
