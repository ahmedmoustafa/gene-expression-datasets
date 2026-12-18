# Cognitive aging in rat hippocampus

**Source:** Kadish I et al., 2009. *Hippocampal and cognitive aging across the lifespan: a bioenergetic shift precedes and increased cholesterol trafficking parallels memory impairment*. J Neurosci. PMID: [19211887](https://pubmed.ncbi.nlm.nih.gov/19211887/) | GEO: [GSE9990](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE9990)

## Background

Hippocampal expression profiles were collected from rats at five ages spanning the lifespan (3, 6, 9, 12, and 23 months). Memory and cognitive testing was paired with the expression measurements to identify bioenergetic and lipid-trafficking shifts that precede memory impairment.

## Experimental design

| | |
|---|---|
| Organism | Rat |
| Tissue | Hippocampus, CA1 region (microdissected) |
| Conditions | 5 age points: M3 (9), M6 (9), M9 (9), M12 (9), M23 (13) |
| Samples | 49 |
| Platform | Affymetrix Rat Expression 230A Array ([GPL341](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL341)) |

## File: `cognitive_aging.tsv`

- **Shape:** 15,923 probe sets × 49 samples
- **Scale:** Linear intensity (inspect before transforming)

## Notes

Three entries are zero. A direct logarithm yields nonfinite values. Document an offset or a filtering rule and check how the choice affects estimates. Treat M3, M6, M9, M12 and M23 as separate groups of animals. Preserve the original IDs. The oldest group has 13 profiles. [GSE9990](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE9990) initially describes 15 animals aged 25 months. Its exclusion note identifies E2 and E12 and calls the remaining 13 animals 23 months old. The corresponding M23 suffixes 2 and 12 are absent. Use M23 as a categorical label. For a numeric trend, compare the results using 23 and 25 months.

## Load

### Python

```python
import pandas as pd

URL = ("https://media.githubusercontent.com/media/ahmedmoustafa/"
       "gene-expression-datasets/main/datasets/cognitive_aging/cognitive_aging.tsv")
data = pd.read_table(URL, index_col=0)
data.shape
```

### R

```r
url <- paste0("https://media.githubusercontent.com/media/ahmedmoustafa/",
              "gene-expression-datasets/main/datasets/cognitive_aging/cognitive_aging.tsv")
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
