# Change history

## v1.1.3 · 20 December 2026

Published the [historical IRF6 comparison](irf6_worked_example.md) from [PR #26](https://github.com/ahmedmoustafa/gene-expression-datasets/pull/26). The exploratory fourfold and raw Welch screen selected 276 probe sets. Nine passed the Benjamini–Hochberg threshold and six met both criteria. All 24 study ZIPs, measurements, annotations, notebooks and analysis code are unchanged from v1.1.2.

## v1.1.2 · 19 December 2026

Corrected the interpretation of the first principal component in the IRF6 example. Six centered samples permit up to five nonzero components. The observed 27.0% is specific to these data. Added checks of the numerical example and cross-language agreement. All 24 study archives, the notebook calculations and the study identifiers are unchanged.

## v1.1.1 · 18 December 2026

Corrected the IRF6 interpretation, clarified comparison-specific variance checks and added permanent download links. The R and Python notebooks now explain the complete-null expectation, false discovery rate and uncertainty in sex inferred from expression. The worked example gives the KO/WT ratio in the correct direction. Both archive editions and their SHA-256 digests are unchanged from v1.1.0.

## v1.1.0 · 18 December 2026

The collection now publishes worked results for one study, IRF6. Earlier versions include results for the other studies. The supplied archives are byte-identical to v1.0.0 and v1.0.1. The analysis archives were rebuilt: their measurements are the same, and their digests changed.

- **Changed** the worked material to one study. One page, the [IRF6 worked example](irf6_worked_example.md), replaces `first_study.md` and `worked_examples.md`. Two notebooks, `notebooks/irf6_analysis_r.ipynb` and `notebooks/irf6_analysis_python.ipynb`, replace the two exploration notebooks. Each runs the complete IRF6 analysis, from the scale check to a volcano plot, a heatmap and a comparison with the paper. The main test is Welch's t test, the default of `t.test`. The worked example tests every probe set and covers multiple testing, effect size and the limits of three replicates.
- **Removed** worked results for the other eleven studies, so that they can be used for exercises and projects: the expected results in the study records, the four earlier worked examples, the reference results and influence tables under `validation/`, and the QC figures, PCA scores and review flags under `qc/`.
- **Changed** `validation_groups.tsv` and `validation_markers.tsv`, which now hold IRF6 only. The marker table gained `p` and lost `omit` and `overall_q`.
- **Changed** the landing page: a short table replaces the diagram of editions.
- **Changed** the analysis archives and `qc/qc_normalization.tsv`. The notes for the project studies no longer give analysis advice, such as the share of variation explained by batch or the names of unusual profiles. Each archive records collection 1.1.0. Replace earlier analysis archives and update pinned digests. The file names did not change.
- **Removed** files: `first_study.md`, `worked_examples.md`, `notebooks/explore_r.ipynb`, `notebooks/explore_python.ipynb`, four tables under `validation/`, eleven figures under `qc/` and `scripts/check_covariates.R`.

## v1.0.1 · 18 December 2026

A documentation, teaching and naming release that follows an [independent audit](docs/audit_log.md). The supplied archives are byte-identical to v1.0.0, so analyses that pin their digests are unaffected.

- **Renamed files.** All files use lowercase snake case with self-describing names. Analysis archives changed from `<study>-analysis.zip` to `<study>_analysis.zip`, and their internal folder changed with them. Update download links and replace earlier analysis archives. Other renamed files include `irf6_worked_example.md`, `teaching_guide.md`, `reuse_and_citation.md`, `reproducibility.md`, `docs/audit_log.md`, `curated/data_dictionary.md`, `curated/supplied_checksums.sha256`, `curated/supplied_catalog.json`, `analysis/analysis_checksums.sha256`, and the tables in `qc/` and `validation/`, which now begin with `qc_` and `validation_`.
- **Removed** twelve publisher PDF files. Study records link to the articles.
- **Added** a study description and a starter feature to every study record, four [worked examples](irf6_worked_example.md), a [glossary](glossary.md), learning objectives, and notebooks with saved outputs and individual-value plots.
- **Added** `contrast_q` to the [marker table](validation/validation_markers.tsv). Use it beside an effect. `overall_q` remains for the test across all groups.
- **Added** a [list of features that a two-sample test cannot evaluate](qc/qc_untestable_features.tsv): 368 in the ape study and 987 in the COVID-19 study.
- **Corrected** the description of TPM, the number of Peg3 probe sets, the Huntington’s disease citation and the Git LFS rule that left clones modified.
- **Changed** QC figures: labeled axes, named flagged profiles, and marker shapes for batch and ICU status.

## v1.0.0 · 18 December 2026

First versioned collection of 12 studies and 481 profiles. Each study has a [supplied archive](curated/README.md) and a [prepared analysis archive](analysis/README.md). Existing filenames and supplied measurements remain unchanged. Separate archives let users choose the scale without overwriting earlier inputs.

- Added study questions, a six-profile worked example, paired R and Python notebooks and a teaching guide.
- Added [biological comparisons](validation/README.md), sample influence and covariate sensitivity results. Agreement varies by study and by endpoint.
- Added validation on GitHub Actions, archive digests, release citation metadata and reproducible build instructions.
- Retained the medulloblastoma correction. If you downloaded it before input revision 2026-12-18.3, replace the archive. Earlier labels incorrectly described the deposited natural logarithm as log₂.

## Earlier input revisions

| Revision | Scope |
|---|---|
| 2026-12-18.3 | GSE37418 scale metadata and log-base conversion, plus normalization evidence and profile diagnostics |
| 2026-12-18.2 | Portable ZIP archives, full-precision tables and matching sample and feature records |
| 2026-12-18.1 | R object schema for compatibility with earlier users |

[Decision log](docs/audit_log.md) · [Source comparison](provenance/README.md)
