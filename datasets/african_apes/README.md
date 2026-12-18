# Cross-species expression in human and African great apes

**Source:** Karaman MW et al., 2003. *Comparative analysis of gene-expression patterns in human and African great ape cultured fibroblasts*. Genome Res. PMID: [12840040](https://pubmed.ncbi.nlm.nih.gov/12840040/) | GEO: [GSE426](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE426)

## Background

The supplied subset contains human, bonobo and gorilla fibroblast profiles. The original study included additional samples.

## Experimental design

| | |
|---|---|
| Organism | Human, Bonobo, Gorilla |
| Tissue | Cultured fibroblasts |
| Conditions | Human (18), Bonobo (10), Gorilla (11) |
| Samples | 39 |
| Platform | Affymetrix Human Genome U95 v2 Array ([GPL8300](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL8300)) |

## File: `african_apes.tsv`

- **Shape:** 12,252 probe sets × 39 samples
- **Scale:** Linear intensity (inspect before transforming)

## Notes

The Human2 and Human3 columns are identical across all 12,252 rows. Check source records before treating them as independent. Count the profile once in a sensitivity analysis and report the difference. Human probes can hybridize differently across species. A signal difference alone cannot distinguish sequence mismatch from expression change.

## Load

### Python

```python
import pandas as pd

URL = ("https://media.githubusercontent.com/media/ahmedmoustafa/"
       "gene-expression-datasets/main/datasets/african_apes/african_apes.tsv")
data = pd.read_table(URL, index_col=0)
data.shape
```

### R

```r
url <- paste0("https://media.githubusercontent.com/media/ahmedmoustafa/",
              "gene-expression-datasets/main/datasets/african_apes/african_apes.tsv")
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

GSM6348 and GSM6349 are identical across all 12,625 deposited rows. Their order follows the deposit because measurements cannot distinguish them. The cause is unknown. Seven additional regrowth or 50% profiles fall outside the teaching comparison. The historical reason for dropping 373 rows is unknown.
