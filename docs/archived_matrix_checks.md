# Archived matrix validation

For current ZIP files use the [portable release checks](../reproducibility.md).

Run `git lfs pull` and then `python3 scripts/check_matrices.py` from the repository root. Python 3 and Git LFS are sufficient. A directory of downloaded files with their original basenames can also be supplied as the script argument.

The [manifest](../provenance/archived_matrix_manifest.csv) records SHA-256 digests of the original data files, including line endings. The checks verify dimensions, complete finite values, unique feature identifiers, sample labels and auxiliary files. They also flag changes to the known duplicate profile and zero count. Update the manifest and study record together if a matrix changes.

For Huntington’s disease, all 54,675 data rows were compared with the [GSE8762 series matrix](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE8nnn/GSE8762/matrix/GSE8762_series_matrix.txt.gz) after parsing tab-delimited fields and removing quotation marks. Feature identifiers and values agreed in the original column order. The [key](../datasets/huntingtons/huntingtons_sample_key.csv) supplies those GEO accessions. Column indices are one-based and exclude the feature ID field.

For other datasets, successful structural validation alone does not establish a one-to-one match to a public deposit or prove that the supplied values reproduce a paper. See the individual study notes for interpretation.
