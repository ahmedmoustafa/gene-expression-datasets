# Yeast cell cycle time course

**Source:** Spellman PT et al., 1998. *Comprehensive identification of cell cycle-regulated genes of the yeast Saccharomyces cerevisiae by microarray hybridization*. Mol Biol Cell. PMID: [9843569](https://pubmed.ncbi.nlm.nih.gov/9843569/)

## Background

The linked study examined cell cycle regulation in budding yeast. This teaching file contains 14 ordered profiles, T0.0 through T6.5. Treat Spellman et al. as the biological reference until an exact sample crosswalk is available.

## Experimental design

| | |
|---|---|
| Organism | Saccharomyces cerevisiae (budding yeast) |
| Tissue | Whole-cell yeast culture |
| Conditions | Time course: T0.0, T0.5, T1.0, ..., T6.5 (14 time points; no replicates per time point) |
| Samples | 14 |
| Platform | Custom yeast cDNA microarray |

## File: `cell_cycle.tsv`

- **Shape:** 6,006 genes × 14 time points
- **Scale:** Signed log-ratios

## Notes

There is one observation per time label. Preserve the order and analyze trajectories descriptively. Adjacent columns cannot serve as independent replicates. The teaching labels alone do not establish physical time units, synchronization method, or exact correspondence to a particular series from the linked paper. Report those limitations when comparing patterns.

## Load

### Python

```python
import pandas as pd

URL = ("https://media.githubusercontent.com/media/ahmedmoustafa/"
       "gene-expression-datasets/main/datasets/cell_cycle/cell_cycle.tsv")
data = pd.read_table(URL, index_col=0)
data.shape
```

### R

```r
url <- paste0("https://media.githubusercontent.com/media/ahmedmoustafa/",
              "gene-expression-datasets/main/datasets/cell_cycle/cell_cycle.tsv")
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
