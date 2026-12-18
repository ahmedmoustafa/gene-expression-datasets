# Teaching with gene expression data

[Worked example](FIRST-STUDY.md) · [Downloads](analysis/README.md) · [Python and R](notebooks/README.md) · [Study records](README.md#study-catalog)

Begin with a biological prediction. Ask learners to identify the unit of observation, choose the comparison and state what evidence would change their minds. Have them record their reasoning before opening the [published comparisons](validation/README.md).

## Choose an investigation

| Learning objective | Study | Question to investigate | How to check the reasoning |
|---|---|---|---|
| Interpret a difference | [HDAC1](datasets/hdac1/README.md) | How does reversing the contrast change the answer? | The sign reverses and the ratio becomes its reciprocal. |
| Check replication | [IRF6](datasets/irf6/README.md) | Are similar sample numbers enough to match pairs? | Pairing needs a source key. Compare all three profiles per group. |
| Distinguish units | [Leukemia](datasets/leukemia/README.md) | Does one score unit mean a doubling? | Identify the standardization step. Explain the limits of a training set. |
| Interpret a time series | [Yeast](datasets/cell_cycle/README.md) | Is a peak evidence of a cycle? | Remove the peak and replot. A single observed series cannot establish recurring behavior. |
| Design a contrast | [BRCA carriers](datasets/breast_cancer/README.md) | Should the two carrier groups be combined? | State the hypothesis and inspect separate groups. These are irradiated lymphocytes. |
| Compare age groups | [Aging](datasets/cognitive_aging/README.md) | Do the endpoints describe the entire response? | Plot all ages. Keep the recorded M23 group and discuss the conflicting description. |
| Explain an offset | [Medulloblastoma](datasets/medulloblastoma/README.md) | What doubles when the analysis value rises by one? | Signal plus 20 doubles. A subgroup association does not establish a mutation. |
| Model batch | [Diet](datasets/primates_diet/README.md) | Do two batches show the same direction? | Cross-tabulate batch and diet. Compare within batches before adjusting. |
| Evaluate an assay | [African apes](datasets/african_apes/README.md) | Could a probe bind differently across species? | Inspect tied intensities and the independent assays in the paper. |
| Interpret a null screen | [Huntington’s disease](datasets/huntingtons/README.md) | Does a lack of discoveries exclude small effects? | Report uncertainty and discuss how many probes were tested. |
| Distinguish study cohorts | [Parkinson’s disease](datasets/parkinsons/README.md) | Can a discovery array confirm a result in a second cohort? | Identify which samples and technology each figure used. |
| Examine confounding | [COVID-19](datasets/covid19/README.md) | What changes when intensive care status is included? | Compare the same complete cases first. Explain how conditioning changes the question. |

## From a question to a defensible claim

1. **Predict.** Name a feature, group comparison or temporal pattern. Explain why the paper motivates it.
2. **Verify.** Match the IDs, count independent observations and read the units. Describe one reason the sample counts could differ from the paper.
3. **Visualize.** Show the individual values. Compare profile distributions and principal components with group and batch labels.
4. **Estimate.** Specify the direction of the contrast and its uncertainty. If screening many features, define the testing family. For yeast, summarize a trajectory and show how a single observation influences it.
5. **Challenge.** Change one defensible assumption. Report which part of the conclusion survives and what evidence would distinguish competing explanations.

### A short exercise with feedback

A student reports that removing an unusual sample increased the number of significant genes, so the sample was defective. What evidence is missing?

<details>
<summary>Discuss after making a prediction</summary>

A larger count can follow a change in variance, sample balance or the testing family. Check technical records, labels and the effect estimates with and without the profile. Keep both analyses visible. A defensible exclusion rule should be independent of whether it produces more discoveries.

</details>

**For instructors.** Ask for one labeled figure, one effect or trajectory summary, one sensitivity check and one limitation. Evaluate the reasoning even when no feature passes adjustment. Compare against the [influence table](validation/influence.tsv) only after learners have documented their own analysis.
