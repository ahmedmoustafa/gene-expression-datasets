# Reproducing the collection

**Collection v1.1.3** · [Source records](provenance/README.md) · [Study inventory](curated/supplied_catalog.json) · [Decision history](docs/audit_log.md)

The documentation patch reuses the v1.1.0 archives. The build script and analysis index retain that archive version so rebuilding does not change provenance labels. Record the repository revision with `git rev-parse HEAD` or use GitHub’s copy-commit control. Use the same revision for data, scripts and manifests. The commands below run from the repository root. Choose the check appropriate to your use.

## Verify a single download

Download the [verification script](scripts/verify_download.py) and the checksum list of the edition you use, and place both beside the ZIP. The lists are [supplied_checksums.sha256](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/supplied_checksums.sha256) for Supplied archives and [analysis_checksums.sha256](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/analysis_checksums.sha256) for Analysis archives. The script uses only the Python standard library and does not extract files.

```sh
python3 verify_download.py primates_diet.zip supplied_checksums.sha256
python3 verify_download.py primates_diet_analysis.zip analysis_checksums.sha256
```

Alternatively, compare `shasum -a 256 primates_diet.zip` or `Get-FileHash primates_diet.zip -Algorithm SHA256` with the corresponding published digest. The checksum list inside the archive covers its six data and documentation files.

## Verify the release

For a full checkout, run `git clone https://github.com/ahmedmoustafa/gene-expression-datasets.git` and `cd gene-expression-datasets`. For equivalent imports in R and Python, use base R and a Python environment with NumPy and pandas. The tested versions are in [requirements.txt](scripts/requirements.txt). A fresh environment avoids changing other projects.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r scripts/requirements.txt
python scripts/check_catalog.py
python scripts/reproduce.py
```

On Windows, activate the environment using `.venv\Scripts\Activate.ps1` in PowerShell. Ensure `Rscript` is on PATH. This check reads the committed ZIP and RDS files locally. It verifies SHA-256 digests, archive members, dimensions, row and column order, annotation and metadata fields, finite values and every measurement. Python uses round-trip decimal conversion. The R comparison allows an absolute difference below 1e-14 to account for decimal parsing.

## Rebuild from the source records

The reconstruction starts from deposited processed data and curated sample mappings. It does not process CEL files or align sequence reads. Git LFS is needed for archived matrices. The portable ZIP downloads themselves require no Git software.

```sh
git lfs pull
python scripts/reproduce.py --cache ../expression-source-cache --out ../expression-rebuild
```

Use a new output path each time. The source cache is reusable. On first use, the script retrieves the [16 GEO inputs](provenance/geo_files.tsv) and [five additional inputs](provenance/curation_inputs.csv). An altered input stops the build. Investigate its provenance before revising a hash. If the primary Bioconductor server is unavailable, the downloader tries the Dortmund mirror for the same package and verifies the original SHA-256 digest. If neither server responds, supply the exact checksummed file in the cache.

| Stage | Evidence |
|---|---|
| Verify the archive and source inputs | [Original hashes](provenance/archived_matrix_manifest.csv), [checks](scripts/check_matrices.py) and [retrieval](scripts/fetch_geo.py) |
| Match deposited profiles | [Sample map](provenance/geo_samples.tsv), [comparison rules](scripts/verify_geo.R) and [expected results](provenance/geo_comparison.csv) |
| Curate | [Study rules](scripts/curate.R), [control and duplicate handling](scripts/analysis_view.R) and [checks](scripts/check_curated.R) |
| Export | [TSV export](scripts/export_tables.R), [decimal formatting](scripts/matrices.py) and [study descriptions](scripts/studies.json) |
| Distribute | [Packaging](scripts/package_studies.py), [Python checks](scripts/check_portable.py) and [R checks](scripts/check_portable.R) |

The output includes intermediate R objects for the source comparison and compatibility, staged tables and distributable archives. Only the TSV files, metadata and documentation belong in the ZIP. A missing Biobase installation can produce a namespace warning while reading the historical Golub object. The script reads its stored arrays and labels and checks every reconstructed value against the archived matrix.

## Reproducing exact bytes

For a comparison across operating systems, add `--portable` to the reconstruction command. The released ZIPs must still match their published checksums. Each export must reproduce its own R object's numbers exactly when read in Python. The two builds must agree on row and column identifiers, ordering and all metadata. Only the comparison between the released and rebuilt expression values permits an absolute difference up to 10⁻¹³ for eleven matrices. The leukemia study uses 10⁻¹², the existing R object comparison tolerance. Its within-array standardization depends on reductions across thousands of values. The Linux reconstruction differed by at most 3.80 × 10⁻¹³ on that scale. This exception does not apply to distributed file checksums, within-build exports or identifier comparisons. The script reports the count and maximum difference for each affected matrix. Without this flag, the uncompressed tables must match byte for byte.

Add `--strict` to the full command to compare the finished ZIP files and catalog byte for byte. The default rebuild also checks each uncompressed table and document. Compression libraries, serialization and numerical implementations can vary by platform. A byte mismatch requires investigation even if the numeric checks pass.

The 18 December 2026 verification used R 4.5.2, Python 3.11.15, NumPy 2.4.6, pandas 3.0.3 and zlib 1.3.2 on macOS. All 12 archives and the catalog matched in strict mode using the 21 verified cached inputs. Across 12,401,176 measurements the largest observed absolute R versus Python difference was 3.56 × 10⁻¹⁵ or less. Sample IDs, feature IDs and metadata agreed. The archive digest protects the actual distributed bytes.

## Reproduce the analysis matrices

From the repository root, run `python3 scripts/check_analysis.py` with the same dependencies. It runs both [examples](curated/README.md) on every archive. It checks labels, transformations, units and agreement to absolute tolerance 1e-13. Save the Git revision of the helpers with your analysis. The supplied ZIP files remain unchanged.

## Normalization audit

The supplied edition retains input revision 2026-12-18.3. Only the medulloblastoma ZIP has version 2026-12-18.3. The other eleven ZIPs remain at 2026-12-18.2. Use the current checksums for both ZIP and RDS files. All supplied expression tables are identical to the [previous revision](https://github.com/ahmedmoustafa/gene-expression-datasets/tree/2597d191d3236c79a7219f369afbc3dda39d8782).

Run these commands in the release environment after the source rebuild above. Matplotlib is used to regenerate the plots. The optional output directory keeps the published reports intact.

```sh
python -m pip install matplotlib==3.11.0
python scripts/check_catalog.py
python scripts/normalization.py ../expression-rebuild/qc
Rscript --vanilla scripts/check_normalization.R ../expression-rebuild/geo
```

Compare the regenerated studies.tsv and samples.tsv to the published [QC files](qc/README.md). The R command independently checks published profile statistics against the RDS data and evaluates full profiles before control removal. It reports intensity grids, trimmed means, the fraction of ape values at the intensity floor and the TPM zero fraction. The published tables carry PCA scores and review flags for IRF6 only, and one figure, `irf6_qc.svg`. PCA signs are oriented by the largest absolute score. Small numerical or rendering differences can occur across linear algebra and font libraries. The release check for identical bytes applies to ZIPs and the catalog. The normalization evidence table records a human review of processing records. Regenerating figures cannot establish upstream methods.

## Release checks

Run from the repository root with R and Python on the path. Use the supplied requirements above and install Matplotlib, SciPy, seaborn and nbformat in the same Python environment. The release checks read the distributed files. Only the COVID-19 source check needs the verified input cache from the full rebuild.

```sh
python -m pip install matplotlib scipy seaborn nbformat
python scripts/check_catalog.py
python scripts/check_release.py
python scripts/check_irf6_tables.py
python scripts/check_testable.py
python scripts/build_analysis.py ../prepared-check
Rscript --vanilla scripts/validate_biology.R ../biology-check
python scripts/compare_validation.py ../biology-check
Rscript --vanilla scripts/check_covid.R ../expression-source-cache
```

Use fresh output directories. Compare the regenerated checksums in ../prepared-check with [the analysis digest list](analysis/analysis_checksums.sha256). The v1.1.0 analysis archives were built on Linux with Python 3.13.18, NumPy 2.5.3, pandas 3.0.5 and zlib-ng 1.3.1, so a build with another compression library can produce different bytes from identical tables. Compression and last-bit arithmetic can vary by platform. For each prepared matrix the release test checks that every label matches and every measurement agrees with independent R and Python preparation to absolute tolerance 1e-13. The seven identity transformations retain the original compressed matrix. The five transformed matrices use 13 digits after the decimal point.

The [workflow](.github/workflows/validate.yml) runs the notebook code cells in order using Python and Rscript locally on the runner. It runs the R and Python notebooks on IRF6 and checks that both give the same main results. It reads all 12 analysis archives directly and checks every value. It also recomputes the IRF6 tests from the release. The source-level COVID-19 label check is separate because it uses the original downloads. A successful run verifies the specified calculations. It cannot establish the validity of every claim in the papers.
