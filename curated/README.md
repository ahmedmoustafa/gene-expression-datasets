# Data access

[Browse the 12 studies](../README.md#study-catalog) · [Field definitions](DICTIONARY.md) · [Machine-readable catalog](catalog.json) · [SHA-256 checksums](checksums.sha256)

Choose one study ZIP and extract it. Each archive contains one folder named for the study. The examples below use [mouse liver expression](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/primates_diet.zip). Run either example from the directory containing the extracted `primates_diet` folder. Change only the folder name for a different study.

## Python

```python
from pathlib import Path
import csv
import json
import pandas as pd

folder = Path("primates_diet")
meta = json.loads((folder / "metadata.json").read_text(encoding="utf-8"))
options = dict(sep="\t", quoting=csv.QUOTE_NONE, keep_default_na=False, na_values=[""])
samples = pd.read_csv(folder / "samples.tsv", dtype=str, **options)
features = pd.read_csv(folder / "features.tsv", dtype=str, **options)
x = pd.read_csv(folder / "expression.tsv.gz", dtype={"id": str},
                float_precision="round_trip", **options).set_index("id")
assert x.columns.tolist() == samples["id"].tolist()
assert x.index.tolist() == features["id"].tolist()
print(meta["scale"], x.shape)
print(samples["group"].value_counts())
```

## R

```r
folder = "primates_diet"
tab = function(name, types="character") {
  read.delim(file.path(folder, name), check.names=FALSE, quote="",
             colClasses=types, na.strings="", stringsAsFactors=FALSE)
}
meta = tab("study.tsv")
samples = tab("samples.tsv")
features = tab("features.tsv")
d = tab("expression.tsv.gz", c("character", rep("numeric", nrow(samples))))
x = as.matrix(d[-1])
rownames(x) = d$id
stopifnot(identical(colnames(x), samples$id), identical(rownames(x), features$id))
print(meta$scale)
print(dim(x))
print(table(samples$group))
```

The mouse liver example returns 45,037 rows, 24 profiles and four groups of six. The values are already on a log₂ scale. The examples read metadata as text to preserve IDs. Convert numerical fields such as age or hours explicitly before analysis.

## Other software

Use a gzip reader for the matrix, or decompress it once to obtain a plain TSV. Import all tables as UTF-8 with a header, a tab delimiter and no quote interpretation. Treat row and column IDs as text. Preserve sample order or realign by ID. The [dictionary](DICTIONARY.md) lists field types and missing-value conventions.

## Programmatic access

Each entry in [catalog.json](catalog.json) gives the archive filename relative to this directory, its size in bytes, SHA-256 digest, dimensions, measurement scale, group sizes, source URL and publication. For a fixed analysis, replace `main` in the raw download URL with the full commit hash. Save the release and digest with the results.

## RDS compatibility

The RDS files contain equivalent measurements for existing R workflows. The portable tables are the reference format. RDS version 2026-12-18.1 identifies the object schema. The portable release is 2026-12-18.2. Load a downloaded object with `a = readRDS("primates_diet.rds")` and access `a$expression`, `a$samples` and `a$features`.

| Study | R object | Sample preview |
|---|---|---|
| African ape fibroblasts | [RDS](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/african_apes.rds) | [CSV](african_apes.samples.csv) |
| BRCA1 and BRCA2 carrier status | [RDS](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/breast_cancer.rds) | [CSV](breast_cancer.samples.csv) |
| Yeast cell cycle | [RDS](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/cell_cycle.rds) | [CSV](cell_cycle.samples.csv) |
| Hippocampal aging | [RDS](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/cognitive_aging.rds) | [CSV](cognitive_aging.samples.csv) |
| COVID-19 and intensive care | [RDS](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/covid19.rds) | [CSV](covid19.samples.csv) |
| HDAC1 knockout in embryonic stem cells | [RDS](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/hdac1.rds) | [CSV](hdac1.samples.csv) |
| Huntington’s disease in blood | [RDS](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/huntingtons.rds) | [CSV](huntingtons.samples.csv) |
| Irf6 knockout in embryonic skin | [RDS](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/irf6.rds) | [CSV](irf6.samples.csv) |
| Acute leukemia | [RDS](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/leukemia.rds) | [CSV](leukemia.samples.csv) |
| Medulloblastoma subgroups | [RDS](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/medulloblastoma.rds) | [CSV](medulloblastoma.samples.csv) |
| Parkinson’s disease in blood | [RDS](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/parkinsons.rds) | [CSV](parkinsons.samples.csv) |
| Diet and liver expression | [RDS](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/primates_diet.rds) | [CSV](primates_diet.samples.csv) |

[RDS checksums](SHA256SUMS) · [Annotation coverage](inventory.csv) · [Rebuild instructions](../REPRODUCIBILITY.md)
