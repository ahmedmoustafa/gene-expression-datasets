# Expression dataset audit and decision log

Entries appear newest first. To maintain the log, add a dated entry whenever a study, key, checksum or interpretation changes. Record the source, prior and new values, evidence, remaining uncertainty, commit or PR, and validation outcome. Keep historical files available. The early comparison scope is historical. The current [source comparison](../provenance/geo_comparison.csv) lists the study-specific coverage and selection rules.

## 20 December 2026 · Validation runner maintenance

[Run 50647315690](https://github.com/ahmedmoustafa/gene-expression-datasets/actions/runs/50647315690) passed with a Node.js 20 deprecation warning for checkout v4 and setup-python v5. Updated the validation workflow to [checkout v7.0.1](https://github.com/actions/checkout/releases/tag/v7.0.1) and [setup-python v7.1.0](https://github.com/actions/setup-python/releases/tag/v7.1.0). Both pinned action manifests declare Node.js 24. Python 3.11, read-only permissions, disabled credential persistence, Git LFS checks and all validation commands remain unchanged.

This maintenance change leaves the v1.1.3 tag, study archives, notebooks and downstream release pins intact. The [validation history](https://github.com/ahmedmoustafa/gene-expression-datasets/actions/workflows/validate.yml) records the pull request and main runs. Check the job annotations as well as the exit status when reviewing runner changes.

## Collection v1.1.3 · 20 December 2026

The v1.1.2 tag (2fea27b) preceded the historical comparison merged in [PR #26](https://github.com/ahmedmoustafa/gene-expression-datasets/pull/26) at 0a3808a. Release v1.1.3 includes that text without changing the calculations. Updated the citation files, version checks, download guide and collection documentation. Verified the two archive sets against the preceding tag. The 12 studies and 481 profiles are unchanged. The fixed v1.1.0 archive links continue to identify the same bytes. The collection version identifies the documentation as well as the data. External study limitations and the documented yeast discrepancies remain unchanged. See the [release record](https://github.com/ahmedmoustafa/gene-expression-datasets/releases/tag/v1.1.3) for verification details.

## 19 December 2026 · Historical IRF6 selection

Added a comparison in [the worked example](../irf6_worked_example.md) to distinguish the earlier fourfold and raw Welch screen from multiplicity correction. Local R 4.5.0 reproduced the archived 276 probe identifiers in order on the original matrix and after excluding 64 controls. The lists contain 95 higher and 181 lower signals. Six of nine biological Welch BH discoveries also meet the exploratory cutoffs. The two top-ten rankings share one probe. The 2025 course archive is the historical reference. No curated values, input files, release tags or project assignments changed.

## 19 December 2026 · Collection v1.1.2

**PCA interpretation.** The IRF6 example incorrectly attributed the first component's 27.0% to a mathematical restriction imposed by six samples. Centering limits the rank to five. Six points on a line can still have 100% of their variance on the first component. The [release check](https://github.com/ahmedmoustafa/gene-expression-datasets/actions/runs/50450265459) tests this example and compares the R and Python notebooks across 45,037 probe sets. The comparison includes effects, Welch and pooled P values, BH and Bonferroni adjustments and PCA percentages. An [independent table check](https://github.com/ahmedmoustafa/gene-expression-datasets/actions/runs/50450486087) reproduced 79 displayed numerical entries at their reported precision. The paper column remains an attributed literature comparison.

**Archives.** The [initial audit](https://github.com/ahmedmoustafa/gene-expression-datasets/actions/runs/50450047599) verified the archived inputs, 12 Supplied ZIPs, 12 Analysis ZIPs, 481 profile records, transformations, feature and sample alignment, the list of untestable features and the biological comparison. All 24 ZIPs remain unchanged. The direct package request for golubEsets returned HTTP 403. The [mirror check](https://github.com/ahmedmoustafa/gene-expression-datasets/actions/runs/50450361307) retrieved the exact file from TU Dortmund and verified all 21 input hashes. That build stopped on a numeric equality check between separate R builds. Each portable table is now checked against its own generating R object. Cross-platform reconstruction is an explicit option and leaves both byte comparison modes available.

The [Linux comparison](https://github.com/ahmedmoustafa/gene-expression-datasets/actions/runs/50450756225) reproduced all 12 curated objects and exact Python round trips to their own R objects. Cross-build values differed by at most 1.78 × 10⁻¹⁵ in breast cancer, COVID-19 and Huntington's disease. The standardized leukemia data differed by up to 3.80 × 10⁻¹³. The first portable comparison rejected this result at 10⁻¹³. Only the leukemia comparison now uses the existing 10⁻¹² R object tolerance. The original Golub data, sample ordering, class labels, clipping and standardization checks remain in force. See [the complete reconstruction run](https://github.com/ahmedmoustafa/gene-expression-datasets/actions/runs/50451090697) and PR 25 for results.

The [source comparison](../provenance/geo_comparison.csv) records which rows were comparable. In particular, ten yeast features remain discordant. Their documented treatment is unchanged. Archived input checks do not establish that all external studies originally applied identical normalization. The public collection retains the Huntington's disease dataset. BIOT 5206 excludes it from classroom and assessed work.

**Navigation and maintenance.** The link check resolved 39 selected external references. The [rendering check](https://github.com/ahmedmoustafa/gene-expression-datasets/actions/runs/50450857707) tested five GitHub-rendered Markdown documents at 390 and 1,366 pixels in a responsive reading layout. All ten worked-example answers could be opened and closed with the keyboard. This does not test the entire GitHub interface or screen-reader behavior. Use the release tag, citation metadata and this log to identify the active edition. Historical validation branches are not distribution channels.

## 18 December 2026 · Collection v1.1.1

This patch records the interpretation changes in PR 23. Archive build labels and digests stay at their previous values. No study inputs, measurements or processing changed. Validation of 874b634 passed in [run 50368827696](https://github.com/ahmedmoustafa/gene-expression-datasets/actions/runs/50368827696). The new catalog checks require agreement among the citation, release notes and home page.

## 18 December 2026 · Interpretation and comparison eligibility

The worked example and both notebooks now distinguish the complete-null expectation from unknown false positives, explain BH across repetitions, and treat sex as inferred. The unrounded Lce1c difference (−10.64857) gives KO/WT ≈ 0.000623. The QC table flags possible zero standard errors for specific comparisons. Applying every flag globally could discard informative rows. Added fixed download links and checks for the ratio and all 24 URLs. No matrix, original release or notebook calculation changed. Local R checks reproduced 5,097 nominal, nine BH and two Bonferroni discoveries. The validation workflow tests both notebook languages.

## 2026-12-18 · Collection v1.1.0: worked results limited to IRF6

[Version history](../CHANGELOG.md)

The collection serves a course in which IRF6 is taught in class and the other studies are assigned as projects. Published solutions for the project studies defeat that use. We therefore limited worked results to IRF6. No supplied archive, RDS file, sample table or measurement changed. The analysis archives were rebuilt with the same measurements.

- **Teaching.** The first study and the worked examples were rewritten for IRF6 and merged into one page, `irf6_worked_example.md` (Lor by hand, then all 45,037 probe sets). The four earlier worked examples and the expected results in eleven study records were removed. Two notebooks, `notebooks/irf6_analysis_r.ipynb` and `notebooks/irf6_analysis_python.ipynb`, replace the two exploration notebooks. Each runs the complete IRF6 analysis with the same steps and the same numbers. The material aims to be complete as a gene expression analysis, not as a general tool: it has no branches for other studies or designs. `check_release.py` reads the twelve analysis archives directly and runs both notebooks.
- **Validation.** `validate_biology.R` computes IRF6 only, with Welch's t test: 5,097 raw, 9 BH and 2 Bonferroni discoveries, and the Lor and Irf6 probe sets. The equal-variance test gives 253 BH discoveries and is reported for comparison. The influence, design, COVID-19 and covariate tables and `check_covariates.R` were removed. `check_covid.R` keeps its audit of labels and the TPM transformation and writes no table.
- **Quality reports.** `normalization.py` still computes every study but publishes PCA scores, review flags and a figure for IRF6 only. `check_catalog.py` fails if these appear for another study. Distribution statistics for all 481 profiles remain.
- **Observation.** Xist and Y-linked probe sets indicate that WT2 and WT3 are female and the other four IRF6 embryos are male. The sample table does not record sex. The worked example reports this as a partial confound.
- **Analysis archives.** `qc/qc_normalization.tsv` and the README inside each analysis archive carried analysis advice for several studies, including the batch share in the diet study and the names of unusual profiles. The notes were shortened to the wording of the study records, and the twelve analysis archives were rebuilt under collection 1.1.0. A rebuild before the change reproduced the v1.0.1 archives byte for byte, so the only differences are the notes and the version field. The measurements, sample tables and feature tables are unchanged. The supplied archives were not touched.
- **Remaining.** Earlier revisions and the v1.0.0 and v1.0.1 tags are unchanged.

## 2026-12-18 · Collection v1.0.1: teaching materials, file names and independent audit

[Previous release](https://github.com/ahmedmoustafa/gene-expression-datasets/tree/v1.0.0) · [Version history](../CHANGELOG.md)

An independent audit of v1.0.0 reran every release check and reviewed the collection as teaching material. The checks passed. The findings below led to this release. No supplied archive, RDS file, sample table or measurement changed.

- **Rights.** Twelve publisher PDF files were stored under `datasets/`, and at least nine came from subscription journals. No document linked to them, and one (`huntingtons.pdf`) was a different article from the one cited. We removed all twelve. Study records link to PubMed. The files remain in the Git history of earlier revisions.
- **Repository state.** The Git LFS rule covered every TSV file, although nine small tables in `qc/` and `validation/` were stored as plain text. Every clone with Git LFS reported them as modified. The rule now covers `datasets/**/*.tsv` only, and CI fails if a checkout is not clean.
- **Statistics.** The marker table paired a two-group effect with an adjusted P value from the omnibus test across all groups. For the four studies with more than two groups, these answer different questions. The table now reports `contrast_q`, a test of the stated contrast adjusted across all features, beside `overall_q`. For two-group studies the two agree exactly, which confirms the implementation. IER3 was added for the Huntington’s disease study.
- **Untestable features.** A t test stops with an error when both groups are constant. 368 ape probe sets sit at the intensity floor of 100 in every sample of two or three species, and 987 COVID-19 genes are zero in two or more of the four cells of disease status by ICU status. The other ten studies have none. We publish the list as `qc/qc_untestable_features.tsv` and verify it in CI. The measurements stay in the archives, because removing them requires a new input revision built from the source cache. **Follow-up:** apply the rule in `scripts/curate.R` at the next input revision.
- **Corrections to text.** TPM does not correct for RNA composition. The collection has three Peg3 probe sets, not two. `YIL100W` is a single-point artifact and is now presented as a counterexample. The Huntington’s disease citation gained its authors (Runne H et al., 2007). An unverified DOI in the medulloblastoma check was removed. The yeast unit is a log₂ ratio.
- **Teaching.** Every study record now has a study description, a starter feature with a comparison, and a collapsed expected result. Both notebooks open each study with that starter, plot individual values, carry comments and saved outputs, and no longer depend on a fixed collection version. Added four worked examples (batch, time series, covariates, standardized units), a glossary, measurable objectives, levels and time estimates. The time estimates have not been measured in a classroom.
- **Figures.** QC figures label both axes, name flagged profiles and encode batch or ICU status by marker shape. The statistics tables are unchanged.
- **File names.** All files follow one convention, described in [CONTRIBUTING.md](../CONTRIBUTING.md#file-names). Analysis archives are now `<study>_analysis.zip` and were rebuilt with the same values under collection 1.0.1. The archives were built on Linux, so their bytes differ from a macOS build of the same tables.
- **Deferred.** Text inside the supplied archives still carries the earlier Huntington’s disease citation, the unit label "signed log ratio", and links to `REUSE.md` and `curated/DICTIONARY.md`, for which two pointer files remain. The study code `primates_diet` and the titles "HDAC1 knockout" and "Irf6 knockout" also stay. Changing any of these alters archive digests that downstream courses pin, so they wait for the next input revision.
- **Not verified in this audit.** The rebuild from the GEO cache, `check_covid.R` and `check_covariates.R` were not rerun, because the source cache was unavailable. Their published tables are unchanged.

## 2026-12-18 · Collection v1.0.0

[Review and verification record](release_review.md) · [Version history](../CHANGELOG.md) · [Biological evidence](../validation/README.md)

- Added separate analysis archives so a reader can start from one portable matrix while retaining all supplied files and original IDs. Five transformed matrices are written to 13 decimal places. This keeps the largest ZIP within the distribution limit. Every error was below 1e-13. The other seven matrix files are identical to the supplied ones.
- Rebuilt the landing page around study selection, first use, teaching, evidence and citation. Every study starts with a question and offers both editions. Added a no-install calculation and equivalent notebook activities with feedback. The review found that a fixed check on the first probe blocked exploration of another probe. Scoped the check to the selected example and tested the second exercise.
- Measured individual influence for all 22 QC flags. Kept every profile. Reported exploratory agreements, null results and limits of inference. Included batch-adjusted diet comparisons, severity and demographic checks and the effect of missing data. An early audit script used the alphabetical COVID group coefficient instead of the requested contrast. A separate numeric indicator and independent residual calculation corrected this before publication. GEO status, ICU strata and TPM were checked directly. Neither the source nor the input matrix changed.
- Added read-only CI. The initial branch run referenced a release check before its file was committed. After adding the scripts, the automated run passed. Source-dependent checks remain reproducible separately from the verified cache.
- Added collection version metadata, citation guidance, an upstream rights review and a Zenodo template. No external deposit or DOI is claimed. Version 1.0.0 identifies the collection. Earlier dates identify the supplied inputs.

## 2026-12-18 · Normalization audit and collection revision 2026-12-18.3

[Prior revision](https://github.com/ahmedmoustafa/gene-expression-datasets/tree/2597d191d3236c79a7219f369afbc3dda39d8782) · [Evidence and decisions for all 12 studies](../qc/README.md) · [Reproduction](../reproducibility.md#normalization-audit)

- Corrected a log-base error in the GSE37418 catalog, study page, compatibility object and portable metadata. [GSM918607](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM918607) specifies ln(signal + 20). Both readers now divide by ln(2) and reject the earlier label. Convert older estimates and standard errors by dividing by ln(2) when the model is linear on the supplied scale. Recalculate effect cutoffs. The reported MAS5 target conflicts with the reconstructed trimmed mean. Keep both findings visible rather than forcing agreement.
- Updated the medulloblastoma ZIP to 2026-12-18.3 and refreshed ZIP and RDS checksums. The compatibility schema stays at 2026-12-18.1. Eleven other ZIPs retain their previous bytes and versions. No expression values, annotations, sample labels, original records or sample selections changed.
- Added per-study evidence and per-profile statistics, distribution plots and PCA. Twenty-two profiles merit review. Distribution flags alone do not justify removal. The two groups of diet arrays show a batch association. Use a batch term where supported by the design. A second global normalization could remove biological variation and was not applied.
- Verified within-array standardization for leukemia before control removal. Distinguished the IRF6 paper’s dChip processing from the deposited MAS5 matrix. Recorded GEO scaling evidence and unresolved algorithm details for the ape data. The updated scale rules supersede the earlier tally below.
- Strict reconstruction from 21 verified inputs reproduced all archives and the catalog. R and Python agreed on analysis values within 1e-13. Independent R checks verified medians, IQRs and median correlations for 481 profiles within 1e-7.

## 2026-12-18 · Common analysis workflow

The [scale rules](../curated/README.md#analysis-scales) preserve all distributed matrices and digests. Three positive intensity matrices allow a direct logarithm. Three zeros among the aging measurements motivate a fixed offset of one for that study, including subsets. Six matrices already have log₂-based units. The two remaining studies have meaningful negative values and distinct interpretations. Keeping both representations makes each choice inspectable and avoids double transformation. The [cross-language test](../scripts/check_analysis.py) checks identities, labels, reversible transformations and agreement to absolute tolerance 1e-13.

## 2026-12-18 · Portable release 2026-12-18.2

[Previous release](https://github.com/ahmedmoustafa/gene-expression-datasets/tree/b3c7cb6edea590f0741fdadf08a1f3dc579e581a) · [New inventory](../curated/supplied_catalog.json) · [Verification](../reproducibility.md)

- Made gzip-compressed expression TSV and matching sample and feature TSV files the canonical data inside one ZIP per study. Text identifiers, explicit missing fields and round-trip decimal formatting allow independent analysis without R. Added study metadata in JSON and a one-row TSV, citations, usage examples, and archive and member checksums.
- Preserved prior RDS files, archived measurements and sample keys. Added GSE5800 on the same terms as other studies. Its six profiles retain their source order. Removing 64 AFFX controls leaves 45,037 biological features. No sample pairing is inferred. IRF6 is available in both formats.
- Reorganized public documentation by biological study, tissue, scale, source and limitations. The repository description and discovery topics now describe research reuse. Historical versions of the earlier project-specific wording remain in Git. The underlying decisions and input comparisons below are retained.
- Added standalone Python download verification and a reconstruction driver. A clean strict rebuild from all 21 cached source inputs reproduced all twelve archives and the catalog. The release checks compared 481 profiles and 12,401,176 measurements. All metadata agreed and the largest absolute R parsing difference was below 3.56e-15. No biological values were rounded for presentation or selected by significance.
- The repository license remains unchanged. [Reuse guidance](../reuse_and_citation.md) separates original contributions from upstream deposits and publications.

## 2026-12-18 · Curated RDS release 2026-12-18.1

This entry supersedes the analysis-copy recommendation for earlier analyses. [Baseline](https://github.com/ahmedmoustafa/gene-expression-datasets/tree/02398b349ec1dd414a25db45e4ea18dd0a9bb502) preserves the original archived matrices, keys and earlier comparisons. No archived data were overwritten. [Rebuild instructions](../curated/README.md), [dimensions and exclusion counts](../curated/supplied_inventory.csv), [source hashes](../provenance/geo_files.tsv), [additional inputs](../provenance/curation_inputs.csv) and [output hashes](../curated/rds_checksums.sha256) identify this release.

- **All project files.** Package aligned samples and features with the matrix to prevent manual joins and silent sample swaps. Preserve original labels or stable accessions. Remove AFFX controls from biological comparisons after checking duplicates on full profiles. Keep ambiguous mappings and unannotated rows. No imputation, significance screening or model-specific filtering. Only the stated rules below change the analysis inputs.
- **Mouse diet.** Restore all 45,101 GSE6297 liver rows at deposited log2 RMA precision before excluding 64 controls. This removes upward rounding and avoids an undocumented historical feature filter. Retain both batches. Do not take another logarithm.
- **African apes.** Restore all 12,625 probes before control removal. Use 39 primary profiles and omit seven regrowth or 50% profiles. Retain Human2 (GSM6348) once and omit its exact copy Human3 (GSM6349) to avoid double weighting. The cause and donor relationship remain uncertain. The original 39-column file remains available for sensitivity checks.
- **Yeast.** Use all 4,830 uniquely mapped complete GPL59 trajectories in the GSE24 elutriation series. For the [ten differences](../curated/cell_cycle_source_comparison.csv), the first 14 columns after id are archived values and the next 14 are the deposited replacements in the same order. Provenance determines precedence. The differences themselves are unexplained. [1,176 excluded IDs](../curated/cell_cycle_excluded_features.txt) lack a complete unique correspondence. This avoids arbitrary spot selection or interpolation. Preserve hours and time order.
- **Leukemia.** [Golub et al.](https://doi.org/10.1126/science.286.5439.531) training data were retrieved through [golubEsets 1.56.0](https://doi.org/10.18129/B9.bioc.golubEsets), a historical redistribution. Match by probe ID and sample number 1 to 38, accounting for the AML column permutation. Clip at 100 and 16,000, take log2 and standardize within each array using its sample SD before dropping controls. All 270,902 values match within 1e-10. This preserves the validated archived scale. No test cohort or additional clinical fields were joined.
- **BRCA.** All deposited values match. GSE39976 describes GeneSpring RMA, per-feature median normalization, filtering and Welch ANOVA with BH correction. The criterion for unchanged probes is unspecified. Neither equal-variance nor Welch reanalysis establishes exact reproduction of the [published screen](https://pubmed.ncbi.nlm.nih.gov/23341570/). Retain all biological probes to avoid reverse engineering a filter from a target count.
- **COVID-19.** Use full precision log2(1 + TPM) from the supplement. Omit 1,154 all-zero rows with no variation and preserve all 126 profiles so model choice determines exclusions.
- **Medulloblastoma.** Keep 73 classified samples, omitting SHH OUTLIER and two U labels to avoid unverified subgroup assignments. **Aging.** Retain the three zeros and M23 labels because the source age descriptions differ. **HDAC1 and Parkinson’s disease.** Retain all deposited sample profiles and original scales. **Huntington’s disease.** Use unique GEO accessions to disambiguate repeated condition names. **IRF6.** The earlier archive retains the control rows and sample key.

**Release checks.** All 21 cached input hashes passed. The 11 RDS files passed the content checks and their Git blob hashes matched the local objects. A second build from the verified source matrices produced identical RDS files, sample tables, inventory and yeast records. The [validation script](../scripts/check_curated.R) checks dimensions, sample identity, annotation alignment, finite measurements and absence of repeated profiles.

## 2026-12-18 · Original GEO deposits

The [verified sample map, results, transformation rules and exceptions](../provenance/README.md) supersede earlier provisional comparisons. Matched 11 series and left leukemia unresolved. Preserve every archived matrix and key so earlier work remains reproducible. Separate source matrices retain precision and allow investigators to assess historical filtering without assigning undocumented selection criteria. Never resolve conflicting yeast measurements by choosing the better result. No subject metadata were imputed. The optional analysis copy remains separate from both sources.

## 2026-12-18 · Optional analysis matrices

The [base R helper](../scripts/analysis_view.R) creates a separate matrix in memory. All canonical TSV files, identifiers, keys and checksums from [15323f3](https://github.com/ahmedmoustafa/gene-expression-datasets/tree/15323f3e2581c83428406b2496d3eff701ec8bd5) remain intact. Keep the original for quality checks.

- Exclude rows whose identifiers start with AFFX, ignoring case. These control probes measure assay performance and should not enter a biological testing family.
- Compare columns across all original rows before removing controls. In the original order, retain the first copy of each exact profile. Only Human3 matched a preceding profile, Human2, across all 12,252 rows. The remaining human count is 17. This is a sensitivity choice. Matching measurements alone do not establish why the duplicate arose.
- Do not impute missing metadata, renumber Parkinson’s samples, replace zeros, infer yeast sampling times, normalize or filter weak signals automatically. Those decisions depend on the model. The COVID-19 matrix keeps all 126 profiles. A model requiring recorded age and male or female sex uses 124. Repeated group headers in the Huntington’s matrix require the accession key before preparing a view.
- Validation in R 4.5.2 checked the eleven matrices below against the input checksums. Each retained value and identifier matched direct indexing of the original matrix. IRF6 was outside that earlier set. These are matrix sizes before any comparison, model-specific exclusions or variance checks.

| Dataset | Input rows | Input columns | Controls | Duplicate columns | Output rows | Output columns |
|---|---:|---:|---:|---:|---:|---:|
| hdac1 | 12488 | 6 | 66 | 0 | 12422 | 6 |
| leukemia | 7129 | 38 | 58 | 0 | 7071 | 38 |
| breast_cancer | 22277 | 26 | 62 | 0 | 22215 | 26 |
| primates_diet | 43014 | 24 | 62 | 0 | 42952 | 24 |
| cognitive_aging | 15923 | 49 | 57 | 0 | 15866 | 49 |
| medulloblastoma | 54675 | 73 | 62 | 0 | 54613 | 73 |
| parkinsons | 22277 | 59 | 62 | 0 | 22215 | 59 |
| african_apes | 12252 | 39 | 62 | 1 | 12190 | 38 |
| covid19 | 18318 | 126 | 0 | 0 | 18318 | 126 |
| cell_cycle | 6006 | 14 | 0 | 0 | 6006 | 14 |
| huntingtons | 54675 | 22 | 62 | 0 | 54613 | 22 |

Run `Rscript --vanilla scripts/check_analysis_views.R` from a checkout containing the full data objects. See [matrix checks](archived_matrix_checks.md) for input validation.

## 2026-12-18 · Sample and annotation checks

The first 20 displayed probe sets in [GSM144707](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM144707) all match ChimpanzeeDiet1.1 after converting GEO log2 RMA values with `ceiling(2^VALUE)`. No other column matches more than two. This spot check supports the liver assignment. It does not establish the transformation or sample mapping for the entire matrix. Analyze the supplied integers as linear intensities. Do not apply the conversion to them.

The GPL1261 annotation extract confirms 1425260_at (Alb), 1419232_a_at (Apoa1) and 1455913_x_at (Ttr). The respective means across the 24 columns are 6969.79, 5467.13 and 3007.46. The annotation check supersedes the earlier uncertainty about these three identifiers. No matrix or key changed.

[GSE9990](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE9990) initially describes 15 animals aged 25 months. Its exclusion note identifies E2 and E12 and calls the remaining 13 animals 23 months old. The corresponding M23 suffixes 2 and 12 are absent. Use M23 as a categorical label. For a numeric trend, compare the results using 23 and 25 months.

The [MM2S analysis of GSE37418](https://pmc.ncbi.nlm.nih.gov/articles/PMC4827218/) reports eight WNT, ten SHH, 16 Group 3 and 39 Group 4 profiles, plus three outliers outside these groups. The four counts match the 73 supplied samples. Group counts alone cannot verify individual accession identities.

## 2026-12-17 · Diet study tissue

The 2026-12-14 entry above described [the diet matrix](../datasets/primates_diet) as mouse brain and linked GSE6285. That was wrong. No measurement or header changed.

- **Prior value.** Tissue: brain. Series: [GSE6285](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE6285).
- **New value.** Tissue: liver. Series: [GSE6297](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE6297).
- **Evidence.** Mean intensities are about 7,000 for albumin (1425260_at), 5,400 for Apoa1 (1419232_a_at) and 3,000 for transthyretin (1455913_x_at). Selected brain markers have low mean values, including Snap25 (1416828_at, 5.6) and Gfap (1426508_at, 12.5). With batch in the model, every diet pair differs at BH 0.05 except cafeteria against fast food. [Somel et al.](https://pubmed.ncbi.nlm.nih.gov/18231591/) report that pattern for liver and no significant diet effect in brain. GEO titles GSE6297 as liver and GSE6285 as brain.
- **Remaining uncertainty.** The matrix was not compared row by row with the GSE6297 series matrix. Probe set to gene assignments were not checked against the platform table.
- **Validation.** The matrix checksum is unchanged. Only notes changed.

## 2026-12-14 · Archived release

Reviewed the [starting revision](https://github.com/ahmedmoustafa/gene-expression-datasets/tree/94802c0451e258a038ec29632aab72939d0e97d8). [PR 4](https://github.com/ahmedmoustafa/gene-expression-datasets/pull/4) merged as [6a0413c](https://github.com/ahmedmoustafa/gene-expression-datasets/commit/6a0413c3f4dcb40e0f9c381d5ff9a68fa61adb5c). Scope covers the twelve canonical TSV matrices, their notes and the associated study keys. The alternative cleaned, long, and transformed files have not been certified as equivalent. No original measurement, header, article, or existing sample file was replaced.

### How the evidence was checked

Locally checked out files included Git LFS pointers and older exports. We used the canonical data objects, compared SHA-256 digests, parsed the complete tables, and checked feature and sample labels, dimensions, missing values, and duplicate profiles. The [manifest](../provenance/archived_matrix_manifest.csv) identifies the inputs. All twelve passed [the validation script](../scripts/check_matrices.py). See [reproduction instructions](archived_matrix_checks.md). Treat a pointer, digest mismatch or incomplete download as an input error.

The old generic rule inferred measurement scale from minima and maxima. A range cannot identify prior processing. The revised notes distinguish linear intensities, log values, signed values, and transformed TPM. Microarray rows are probe sets, which may include controls or multiple probes for a gene. No global transformation or normalization was applied to the archived matrices.

### Findings, decisions, and residual issues

| Study | Evidence and action | Status or follow-up |
|---|---|---|
| [IRF6](../datasets/irf6) | [GSE5800](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE5800) contains processed array signals. Distinguish the supplied values from the CEL workflow described in the paper. | A verified pairing key remains unavailable. Never infer pairs from numeric suffixes. |
| [HDAC1](../datasets/hdac1) | All 12,488 rows have positive values across six arrays. Report the log scale if used and inspect each profile. | Three arrays per group limit precision. |
| [Huntington’s disease](../datasets/huntingtons) | The previous reference was Borovecki et al. [PMID 16043692](https://pubmed.ncbi.nlm.nih.gov/16043692/). [GSE8762](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE8762) cites [PMID 17724341](https://pubmed.ncbi.nlm.nih.gov/17724341/). All 54,675 parsed rows matched the GEO identifiers and all 22 measurements in order. Added [the accession key](../datasets/huntingtons/huntingtons_sample_key.csv) for repeated Ctrl and HD labels. | Corrected. Preserve the bundled article as related reading. Apply the key before reordering. |
| [Leukemia](../datasets/leukemia) | Row means span approximately −0.756 to 3.655. The global mean is near zero. Removed the claim of per-gene centering. | Treat as signed values. Exact historical scaling needs independent documentation. |
| [BRCA](../datasets/breast_cancer) | [Salmon et al.](https://pubmed.ncbi.nlm.nih.gov/23341570/) compared irradiated lymphocytes. Corrected the biological description and clarified the scope of multiple testing. | Separate adjustments per contrast do not control a single pooled family by construction. |
| [Diet](../datasets/primates_diet) | **Superseded on 17 December: the tissue is liver and the series is GSE6297.** [GSE6285](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE6285) is a mouse brain study. Four diets occur in both processing batches. Documented the two parts of each suffix. | Include batch in the comparison. |
| [Parkinson’s disease](../datasets/parkinsons) | The file contains 19 control and 40 PD columns. [GSE72267](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE72267) describes 20 controls in the design but lists 59 samples in total. | Keep 59, preserve nonconsecutive IDs, and do not impute missing participants or assume covariates. |
| [Cognitive aging](../datasets/cognitive_aging) | Three values are zero. The oldest label is M23 with 13 arrays. [GSE9990](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE9990) mentions both 25 and 23 months. | Retain the archived labels. Document a zero policy and clarify the age definition before fitting a continuous slope. |
| [Medulloblastoma](../datasets/medulloblastoma) | All 73 subgroup prefixes agree with the supplied key. [GSE37418](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE37418) describes 76 profiles. | Corrected the claim that prefixes were absent. The reason three profiles are absent remains unresolved. |
| [African apes](../datasets/african_apes) | Human2 and Human3 match across all 12,252 rows. There are 39 columns for three species, fewer than the full [GSE426](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE426) series. | Preserve both columns. Resolve donor provenance before counting them as independent. Consider cross-species hybridization bias. |
| [COVID-19](../datasets/covid19) | All 126 IDs match the metadata. One age is missing and another profile has unknown sex. Requiring both age and a male or female entry leaves 124. | Explain exclusions and model assumptions. Transformed TPM cannot serve as raw counts. |
| [Yeast](../datasets/cell_cycle) | Fourteen ordered profiles lack within-time replication. The supplied labels do not establish a physical interval or synchronization method. | Use descriptive trajectories. Treat [Spellman et al.](https://pubmed.ncbi.nlm.nih.gov/9843569/) as background pending an exact crosswalk. |
