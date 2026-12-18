# Processing and verification

[Reproduction commands](../REPRODUCIBILITY.md) · [Data dictionary](../curated/DICTIONARY.md) · [Contributing](../CONTRIBUTING.md)

Use `verify_download.py` to check a single ZIP with the Python standard library. Use `reproduce.py` from the repository root for the complete validation or source rebuild. The driver writes only to the requested cache and a new output directory.

The R scripts reconstruct study profiles and check the optional RDS representation. The Python scripts create platform-independent TSV and JSON distributions and check the archive contents. To read the distributed data, use [these examples](../curated/README.md) or any software supporting delimited text.

`check_analysis_views.R` and the root `analysis-views.csv` describe an earlier optional subset of eleven archived matrices. They do not define the current release. Use the [current inventory](../curated/inventory.csv) for all twelve studies.

[Normalization audit](../REPRODUCIBILITY.md#normalization-audit) explains how to regenerate the figures and tables with `normalization.py` and independently check the results with `check_normalization.R`. Use `analysis.py` or `analysis.R` for the common preparation step.

[Release checks](../REPRODUCIBILITY.md#version-100-checks) cover the analysis builder, notebook tests and biological checks. The two R scripts that use the GEO cache verify COVID-19 labels and investigate additional demographic covariates. They publish aggregate results only.
