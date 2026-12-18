# Curated expression studies · 2026-12-18.1

Download one RDS file. It contains the measurements, sample table and feature map. No package installation or separate key is required. Each sample table is also available for inspection. The links below follow main. For a fixed release use the commit specified by your course.

| Study file | Metadata | Original |
|---|---|---|
| [cell_cycle.rds](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/cell_cycle.rds) | [Samples](cell_cycle.samples.csv) | [Archived files](../datasets/cell_cycle) |
| [leukemia.rds](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/leukemia.rds) | [Samples](leukemia.samples.csv) | [Archived files](../datasets/leukemia) |
| [hdac1.rds](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/hdac1.rds) | [Samples](hdac1.samples.csv) | [Archived files](../datasets/hdac1) |
| [african_apes.rds](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/african_apes.rds) | [Samples](african_apes.samples.csv) | [Archived files](../datasets/african_apes) |
| [cognitive_aging.rds](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/cognitive_aging.rds) | [Samples](cognitive_aging.samples.csv) | [Archived files](../datasets/cognitive_aging) |
| [primates_diet.rds](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/primates_diet.rds) | [Samples](primates_diet.samples.csv) | [Archived files](../datasets/primates_diet) |
| [breast_cancer.rds](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/breast_cancer.rds) | [Samples](breast_cancer.samples.csv) | [Archived files](../datasets/breast_cancer) |
| [parkinsons.rds](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/parkinsons.rds) | [Samples](parkinsons.samples.csv) | [Archived files](../datasets/parkinsons) |
| [covid19.rds](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/covid19.rds) | [Samples](covid19.samples.csv) | [Archived files](../datasets/covid19) |
| [huntingtons.rds](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/huntingtons.rds) | [Samples](huntingtons.samples.csv) | [Archived files](../datasets/huntingtons) |
| [medulloblastoma.rds](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/medulloblastoma.rds) | [Samples](medulloblastoma.samples.csv) | [Archived files](../datasets/medulloblastoma) |

```r
a = readRDS("primates_diet.rds")
x = a$expression
samples = a$samples
features = a$features
stopifnot(identical(colnames(x), samples$id), identical(rownames(x), features$id))
print(a$scale)
print(dim(x))
print(table(samples$group))
head(features)
```

Use the sample ID as the join key. The accession gives the GEO sample or original Golub sample number. Preserve gaps and case. Group describes the biological grouping. The yeast group describes synchronization, with hours and position specifying time. Batch and replicate describe the liver experiment. Age, sex and severity accompany COVID-19 status. Preserve missing and unknown values until the model is defined.

Keep the feature ID as the row key. Affymetrix maps use the GEO annotation snapshot named by platform, with symbol and NCBI Gene ID when available. Multiple mappings separated by /// remain intact and are flagged. Missing symbols do not warrant discarding a row. GPL59 supplies yeast ORFs and available gene names. For COVID-19 the deposited row names are used as symbols without a new gene ID assignment. The ape annotations refer to human probes. Sequence mismatch can affect hybridization.

[Inventory and annotation coverage](inventory.csv) · [File checksums](SHA256SUMS) · [Curation decisions](../AUDIT-LOG.md) · [Sources and sample crosswalks](../provenance/README.md)

## Rebuild independently

Use a checkout with the archived Git LFS objects present. From the repository root, run the following with Python 3 and base R. Use fresh directories for derived files.

```sh
python3 scripts/fetch_geo.py ../geo-cache
Rscript --vanilla scripts/verify_geo.R ../geo-cache ../geo-results
Rscript --vanilla scripts/curate.R ../geo-cache ../geo-results ../rebuilt
Rscript --vanilla scripts/check_curated.R ../rebuilt
(cd curated && shasum -a 256 -c SHA256SUMS)
```

The hashes describe the distributed files. Compression can differ by software version, so the R check compares the actual contents as well. The build used R 4.5.2. Without Biobase, R may warn while loading the historical training object. Only its stored measurements, sample numbers and class labels are used. The code checks the reconstructed matrix against the archive.
