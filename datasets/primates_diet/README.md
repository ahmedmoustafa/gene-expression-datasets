# Diet effects on liver expression in mice

**Source:** Somel M et al., 2008. *Human and chimpanzee gene expression differences replicated in mice fed different diets*. PLoS One. PMID: [18231591](https://pubmed.ncbi.nlm.nih.gov/18231591/) | GEO: [GSE6297](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE6297)

## Background

Tested whether expression differences observed between humans and chimpanzees could be reproduced in mice fed diets differing in composition. The study profiled liver and brain. This matrix contains the liver profiles. The four diets were: a chimpanzee-style diet (vegetables, fruit, yogurt), a McDonald's fast-food diet, an institute-cafeteria human diet, and a standard mouse pellet diet. The paper reports diet effects in liver and no significant effect in brain.

## Experimental design

| | |
|---|---|
| Organism | Mouse (NMR-1, female, 8 weeks old) |
| Tissue | Liver |
| Conditions | 4 diets (chimpanzee, fast-food, human-cafeteria, pellet) × 2 processing batches × 3 replicates |
| Samples | 24 |
| Platform | Affymetrix Mouse Genome 430 2.0 Array ([GPL1261](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL1261)) |

## File: `primates_diet.tsv`

- **Shape:** 43,014 probe sets × 24 samples
- **Scale:** Linear intensity (inspect before transforming)

## Notes

The digit before the period indicates processing batch and the final digit identifies a replicate within that combination. All four diets occur in both batches. Include batch in the analysis and check within-batch agreement. The measured tissue is mouse liver. Albumin, Apoa1 and transthyretin probe sets are among the most abundant rows, and neuronal and glial markers are at background. The brain profiles from the same experiment are in [GSE6285](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE6285). Most intensities are low: three quarters are 20 or below. State a low-intensity rule before testing. 

The first 20 displayed probe sets in [GSM144707](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM144707) all match ChimpanzeeDiet1.1 after converting GEO log2 RMA values with `ceiling(2^VALUE)`. No other column matches more than two. This spot check supports the liver assignment. It does not establish the transformation or sample mapping for the entire matrix. Analyze the supplied integers as linear intensities. Do not apply the conversion to them.

## Load

### Python

```python
import pandas as pd

URL = ("https://media.githubusercontent.com/media/ahmedmoustafa/"
       "gene-expression-datasets/main/datasets/primates_diet/primates_diet.tsv")
data = pd.read_table(URL, index_col=0)
data.shape
```

### R

```r
url <- paste0("https://media.githubusercontent.com/media/ahmedmoustafa/",
              "gene-expression-datasets/main/datasets/primates_diet/primates_diet.tsv")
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

All 43,014 rows across 24 samples equal ceiling(2^RMA) from the log2 GSE6297 matrix. The reason for omitting 2,087 rows is unknown. Use the GEO values directly on their log2 scale when working from that source.
