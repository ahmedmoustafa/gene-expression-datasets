# Supplied measurements

For prepared matrices, use the [analysis edition](../analysis/README.md). The instructions below apply to the supplied ZIPs.

[Browse the 12 studies](../README.md#study-catalog) · [Field definitions](data_dictionary.md) · [Machine-readable catalog](supplied_catalog.json) · [SHA-256 checksums](supplied_checksums.sha256)

Choose one study ZIP and extract it. Each archive contains one folder named for the study. The examples below use [mouse liver expression](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/primates_diet.zip). Run either example from the directory containing the extracted `primates_diet` folder. Change only the folder name for a different study. Save [analysis.py](../scripts/analysis.py) for Python or [analysis.R](../scripts/analysis.R) for R in your working directory. Python uses pandas and NumPy. R uses base packages. To read just the supplied tables, omit the last three lines of either example.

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
from analysis import prepare_expression
analysis = prepare_expression(x, meta["study"], meta["scale"])
print(analysis.rule, analysis.scale, analysis.values.shape)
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
source("analysis.R")
analysis = prepare_expression(x, meta$study, meta$scale)
print(c(analysis$rule, analysis$scale, dim(analysis$values)))
```

The mouse liver example returns 45,037 rows, 24 profiles and four groups of six. The values are already on a log₂ scale. The examples read metadata as text to preserve IDs. Convert numerical fields such as age or hours explicitly before analysis.

## Analysis scales

Review [normalization evidence and profile diagnostics](../qc/README.md) before applying any additional preprocessing.

Keep `x` for checking the source. Use `analysis.values` in Python or `analysis$values` in R for within-study plots, sample quality checks and comparisons. Record the rule and resulting units. Always start from the supplied values, even after filtering. The rule depends on documented processing, never on a guess from the observed range.

| Studies | Preparation | Interpretation |
|---|---|---|
| African apes, HDAC1, IRF6 | log₂(x) | All intensities are positive. A one-unit increase represents twice the intensity. |
| Cognitive aging | log₂(x + 1) | Three zeros require a defined treatment. Adding one preserves zeros after transformation and affects low signals most. Check sensitivity to the offset. |
| Breast cancer, Huntington’s disease, Parkinson’s disease, primate diets | Keep supplied values | Already log₂, including RMA in the diet study. |
| Medulloblastoma | x / ln(2) | Convert ln(signal + 20) to log₂(signal + 20). The offset remains in the result. |
| COVID-19 | Keep log₂(TPM + 1) | A difference is on the shifted TPM scale. Do not use count-based models on these values. |
| Yeast cell cycle | Keep signed log ratios | Zero means no change from the reference. Negative values represent decreases. |
| Acute leukemia | Keep within-array z scores | Differences are in standardized units. Do not report them as log fold changes. |

This step compresses the dynamic range of linear intensities. It does not normalize across platforms or correct batch effects. Analyze each study separately. For example, a change from 4 to 8 becomes 1 on log₂ intensity and about 0.85 with the offset. A row z score for a heatmap is a separate display choice. Keep it separate from effect estimation.

## Other software

Use a gzip reader for the matrix, or decompress it once to obtain a plain TSV. Import all tables as UTF-8 with a header, a tab delimiter and no quote interpretation. Treat row and column IDs as text. Preserve sample order or realign by ID. The [dictionary](data_dictionary.md) lists field types and missing-value conventions.

## Programmatic access

Each entry in [supplied_catalog.json](supplied_catalog.json) gives the archive filename relative to this directory, its size in bytes, SHA-256 digest, dimensions, measurement scale, group sizes, source URL and publication. For a fixed analysis, replace `main` in the raw download URL with the full commit hash. Save the release and digest with the results.

## RDS compatibility

The RDS files contain equivalent measurements for existing R workflows. The portable tables are the reference format. RDS version 2026-12-18.1 identifies the object schema. Collection 2026-12-18.3 updates only the medulloblastoma ZIP and RDS. Other archives retain version 2026-12-18.2. Replace older medulloblastoma files, including any RDS labeled log2. Confirm the [file digests](rds_checksums.sha256). Load a downloaded object with `a = readRDS("primates_diet.rds")` and access `a$expression`, `a$samples` and `a$features`.

| Study | R object | Sample preview |
|---|---|---|
| African ape fibroblasts | [RDS](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/african_apes.rds) | [CSV](african_apes_samples.csv) |
| BRCA1 and BRCA2 carrier status | [RDS](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/breast_cancer.rds) | [CSV](breast_cancer_samples.csv) |
| Yeast cell cycle | [RDS](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/cell_cycle.rds) | [CSV](cell_cycle_samples.csv) |
| Hippocampal aging | [RDS](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/cognitive_aging.rds) | [CSV](cognitive_aging_samples.csv) |
| COVID-19 and intensive care | [RDS](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/covid19.rds) | [CSV](covid19_samples.csv) |
| HDAC1 knockout in embryonic stem cells | [RDS](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/hdac1.rds) | [CSV](hdac1_samples.csv) |
| Huntington’s disease in blood | [RDS](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/huntingtons.rds) | [CSV](huntingtons_samples.csv) |
| Irf6 knockout in embryonic skin | [RDS](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/irf6.rds) | [CSV](irf6_samples.csv) |
| Acute leukemia | [RDS](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/leukemia.rds) | [CSV](leukemia_samples.csv) |
| Medulloblastoma subgroups | [RDS](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/medulloblastoma.rds) | [CSV](medulloblastoma_samples.csv) |
| Parkinson’s disease in blood | [RDS](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/parkinsons.rds) | [CSV](parkinsons_samples.csv) |
| Diet and liver expression | [RDS](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/primates_diet.rds) | [CSV](primates_diet_samples.csv) |

[RDS checksums](rds_checksums.sha256) · [Annotation coverage](supplied_inventory.csv) · [Rebuild instructions](../reproducibility.md)
