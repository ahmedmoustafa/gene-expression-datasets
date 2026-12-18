# Medulloblastoma molecular subgroups

**Source:** Robinson G et al., 2012. *Novel mutations target distinct subgroups of medulloblastoma*. Nature. PMID: [22722829](https://pubmed.ncbi.nlm.nih.gov/22722829/) | GEO: [GSE37418](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE37418)

## Background

Medulloblastoma is a malignant pediatric brain tumor with four molecular subgroups (G3, G4, SHH, WNT). This study integrated whole-genome sequencing with expression profiling to identify subgroup-specific mutations and pathways.

## Experimental design

| | |
|---|---|
| Organism | Human |
| Tissue | Brain tumor (primary medulloblastoma) |
| Conditions | G3 (16), G4 (39), SHH (10), WNT (8) |
| Samples | 73 |
| Platform | Affymetrix Human Genome U133 Plus 2.0 Array ([GPL570](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL570)) |

## File: `medulloblastoma.tsv`

- **Shape:** 54,675 probe sets × 73 samples
- **Scale:** $\log_2$ (no transformation needed)

## Notes

Group prefixes are present in the matrix. Match [the sample sheet](medulloblastoma.samples.tsv) by Sample and verify the Condition column against each prefix. The teaching matrix contains 73 of the 76 profiles described in GSE37418. The [MM2S analysis of GSE37418](https://pmc.ncbi.nlm.nih.gov/articles/PMC4827218/) reports eight WNT, ten SHH, 16 Group 3 and 39 Group 4 profiles, plus three outliers outside these groups. The four counts match the 73 supplied samples.

## Load

### Python

```python
import pandas as pd

URL = ("https://media.githubusercontent.com/media/ahmedmoustafa/"
       "gene-expression-datasets/main/datasets/medulloblastoma/medulloblastoma.tsv")
data = pd.read_table(URL, index_col=0)
data.shape
```

### R

```r
url <- paste0("https://media.githubusercontent.com/media/ahmedmoustafa/",
              "gene-expression-datasets/main/datasets/medulloblastoma/medulloblastoma.tsv")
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

All 73 retained profiles match by expression and subgroup. GEO labels the remaining three profiles SHH OUTLIER, U and U.
