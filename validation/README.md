# Biological checks

[Collection](../README.md) · [Profile QC](../qc/README.md) · [Methods](#methods) · [Reproduce](../reproducibility.md#release-checks)

The collection publishes worked results for one study, [Irf6 knockout in embryonic skin](../datasets/irf6/README.md). The other eleven studies are supplied without reference results, so that they can be used for exercises and projects. The check below is a retrospective analysis of the deposited IRF6 profiles. Agreement in direction is weaker evidence than reproducing a published model or validating it in a second cohort.

## IRF6

| Source | Comparison with published evidence | Scope and limitations |
|---|---|---|
| [Ingraham et al., 2006](https://pmc.ncbi.nlm.nih.gov/articles/PMC2082114/) | All three Lor probe sets were lower in knockout skin (−3.06, −2.63 and −0.39), consistent with the reported loss of loricrin. Two passed adjustment. The Irf6 probe set was lower in every knockout sample (−3.99) and did not pass adjustment. | Unpaired MAS5 analysis with three profiles per genotype. The deposited table does not supply a verified pairing key or the original dChip model. The expression values indicate that all three knockout embryos and one wild-type embryo are male, so sex is partly confounded with genotype. |

[Screen summary](validation_groups.tsv) · [Feature results](validation_markers.tsv) · [Worked example](../worked_examples.md)

The screen tested 45,037 probe sets. Raw P values below 0.05 were found for 6,557, and 253 passed BH adjustment at 0.05. Five passed Bonferroni adjustment. The [quality report](../qc/README.md#irf6) flags no profile in this study, so no influence analysis was run. With Welch's t test in place of the equal-variance test, nine probe sets pass BH adjustment. The [worked example](../worked_examples.md) explains each of these numbers.

The feature table lists every probe set whose symbol is exactly Lor or Irf6, including the one that disagrees in size. Each effect is KO minus WT in log₂ intensity. `p` is the raw two-sided P value and `contrast_q` is its BH adjustment across all 45,037 probe sets.

## Methods

The [base R script](../scripts/validate_biology.R) uses the same preparation rule as the analysis archive. It fits an ordinary least squares model to each feature separately, which for two groups is the equal-variance two-sample t test. This choice keeps the check free of dependencies, but it is not the standard for publication: with three samples per group, variance estimates for single features are unstable, and moderated methods such as limma are preferred. Discovery counts from those methods will differ from the counts here. Features with a residual sum of squares at or below 1e-18 are excluded. Benjamini and Hochberg (BH) adjustment at 0.05 applies across the eligible features. Results count features, not necessarily distinct genes. No effect threshold is imposed. The script checks each signed effect independently as a difference of group means. Marker selection was retrospective and the results are exploratory.

No latent batch was inferred from the principal components or subtracted. Doing so could erase the signal being studied.
