# Source verification

[Reproduce the complete collection](../reproducibility.md) · [Curation decisions](../docs/audit_log.md) · [Current downloads](../README.md#study-catalog)

These are original deposited processed measurements. The workflow starts from GEO series matrices and the COVID-19 TPM supplement. It does not repeat primary processing of CEL files or reads. The Golub leukemia matrix has no verified corresponding GEO deposit here. The [additional input manifest](curation_inputs.csv) now pins the historical Bioconductor training cohort and four more platform tables. See the [curated release](../curated/README.md) for the verified Golub transformation.

## Reproduce the checks

From a repository checkout with Git LFS data present, use Python 3 and base R. Choose a fresh output directory.

```sh
python3 scripts/fetch_geo.py ../geo-cache
Rscript --vanilla scripts/verify_geo.R ../geo-cache ../geo-results
diff provenance/geo_comparison.csv ../geo-results/geo_comparison.csv
diff provenance/cell_cycle_discordant_features.txt ../geo-results/cell_cycle_discordant_features.txt
```

[File URLs and SHA-256 hashes](geo_files.tsv) cover the first 16 of 21 compressed inputs, including platform annotations. If a file changes, inspect the revision before accepting a new hash. The [sample map](geo_samples.tsv) follows archived column order. Existing keys, titles and profile similarity guided matching. Verification aligns identifiers and compares every eligible measurement, with the rules below. Matching expression cannot independently authenticate donor identity. See [row and sample counts](geo_comparison.csv).

Each intermediate RDS from verify_geo.R contains a numeric matrix in archived sample order with source rows and precision subject to the selections below. Use readRDS to load an intermediate file. The optional [analysis helper](../scripts/analysis_view.R) accepts finite matrices with unique names. Review controls and duplicates before fitting. Retain the input for comparison.

## Evidence and decisions

HDAC1, Huntington’s disease, IRF6, cognitive aging and Parkinson’s disease match across all rows and columns. Retain zeros and the M23 label in aging because the GEO age descriptions differ. Keep repeated group names separate from individual identifiers. For annotation, GPL571 supports 209715_at (CBX5) and 209153_s_at (TCF3), GPL570 supports 201631_s_at (IER3), and GPL81 supports 98623_g_at (Igf2). GPL81 lists both Mir675 and H19 for 93028_at. Report this ambiguity.

- [primates_diet](../datasets/primates_diet): All 43,014 rows across 24 samples equal ceiling(2^RMA) from the log2 GSE6297 matrix. The reason for omitting 2,087 rows is unknown. Use the GEO values directly on their log2 scale when working from that source.
- [breast_cancer](../datasets/breast_cancer): All 22,277 probe sets agree exactly across 26 samples in [GSE39976](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE39976). Agreement of measurements does not imply identical statistical methods.
- [medulloblastoma](../datasets/medulloblastoma): All 73 retained profiles match by expression and subgroup. GEO labels the remaining three profiles SHH OUTLIER, U and U.
- [african_apes](../datasets/african_apes): GSM6348 and GSM6349 are identical across all 12,625 deposited rows. Their order follows the deposit because measurements cannot distinguish them. The cause is unknown. Seven additional regrowth or 50% profiles fall outside the archived comparison. The historical reason for dropping 373 rows is unknown.
- [covid19](../datasets/covid19): All 18,318 rows match log2(1 + TPM) rounded to four decimals. The other 1,154 genes are zero throughout the supplied cohort. The verification script preserves them and the full transformed precision for sensitivity checks.
- [cell_cycle](../datasets/cell_cycle): The [GSE24](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE24) elutriation samples span 0 to 6.5 hours at 30-minute intervals. Among 4,830 complete, uniquely mapped ORFs, 4,820 agree at every time point. Check the ten discrepancies before interpreting individual trajectories. The other 1,176 archived rows lack a complete one-to-one comparison.

The yeast output contains all 4,830 eligible deposited trajectories, including the [ten discordant ORFs](cell_cycle_discordant_features.txt). GPL59 spots without a unique, complete counterpart are excluded from this comparison to avoid arbitrary aggregation or imputation. The original archived file remains intact.
