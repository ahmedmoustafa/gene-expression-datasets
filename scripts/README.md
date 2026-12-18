# Processing and verification

[Reproduction commands](../reproducibility.md) · [Data dictionary](../curated/data_dictionary.md) · [Contributing](../CONTRIBUTING.md)

Use `verify_download.py` to check a single ZIP with the Python standard library. Use `reproduce.py` from the repository root for the complete validation or source rebuild. The driver writes only to the requested cache and a new output directory.

The R scripts reconstruct study profiles and check the optional RDS representation. The Python scripts create platform-independent TSV and JSON distributions and check the archive contents. To read the distributed data, use [these examples](../curated/README.md) or any software supporting delimited text.

`check_testable.py` lists the features that a two-sample test cannot evaluate because they are constant within two or more groups, and it fails when the published list is out of date.

`check_analysis_views.R` and the root `provenance/archived_analysis_views.csv` describe an earlier optional subset of eleven archived matrices. They do not define the current release. Use the [current inventory](../curated/supplied_inventory.csv) for all twelve studies.

[Normalization audit](../reproducibility.md#normalization-audit) explains how to regenerate the figures and tables with `normalization.py` and independently check the results with `check_normalization.R`. Use `analysis.py` or `analysis.R` for the common preparation step.

[Release checks](../reproducibility.md#release-checks) cover the analysis builder, notebook tests and biological checks. `validate_biology.R` computes the published checks for IRF6, the one study with worked results. `check_covid.R` uses the GEO cache to verify the COVID-19 labels and the TPM transformation, and it publishes nothing.
