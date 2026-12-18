# Does the Peg3 signal change when Hdac1 is absent?

[Catalog](README.md#study-catalog) · [Download the six profiles](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/hdac1-analysis.zip) · [Python](notebooks/explore-python.ipynb) · [R](notebooks/explore-r.ipynb)

You can work through the example below without installing software. By the end, you should be able to read a matrix, check which samples belong to each group and interpret a difference on a log₂ scale.

## 1. Identify what was measured

The researchers studied mouse embryonic stem cells. A **knockout** disables a gene. Three samples came from cells with an Hdac1 knockout (KO) and three from cells with the usual genotype, called wild type (WT). The question concerns a different gene, Peg3.

A microarray measures a signal using short DNA sequences called probes. Each row here represents a **probe set**, a group of probes designed to measure a target. Several probe sets can refer to one gene. The feature table maps `101451_at` to Peg3.

| File | What to find | Why it matters |
|---|---|---|
| `samples.tsv` | One row for each of six sample IDs and its group | Connect a measurement to the correct group. |
| `features.tsv` | One row for each of 12,422 feature IDs | Distinguish probes that share a gene name. |
| `analysis.tsv.gz` | One ID column followed by six measurement columns | Follow the same probe across the samples. |
| `units.tsv` | Supplied scale, operation and result | The file already contains log₂ values. |

**Predict.** If the three KO signals exceed the three WT signals, what sign should KO minus WT have? What would happen if you switched the group names?

## 2. Read one row

These are the six values for `101451_at`. The supplied measurements were already scaled by the original investigators. The second row shows their base-2 logarithms, rounded for display.

| Measurement | WT1 | WT2 | WT3 | KO1 | KO2 | KO3 |
|---|---:|---:|---:|---:|---:|---:|
| Supplied intensity | 279.5 | 276.9 | 263.9 | 740.3 | 752.4 | 779.3 |
| Analysis value | 8.127 | 8.113 | 8.044 | 9.532 | 9.555 | 9.606 |

Compute a mean for each group using the second row. Then subtract the WT mean from the KO mean. Compare your answer with the calculation below.

<details>
<summary>Check the calculation and its interpretation</summary>

Using full precision, the WT mean is 8.0946 and the KO mean is 9.5645. Their difference is +1.4699. A change of one log₂ unit means a doubling of intensity. Raising two to the power 1.4699 gives about **2.77**. The geometric mean signal for KO is therefore 2.77 times the WT signal. A geometric mean is the result of multiplying the observations and taking the appropriate root, here the cube root.

Reversing the contrast gives −1.4699 and a ratio of about 0.36. Both comparisons describe the same observations. The sign depends on which group comes first.

</details>

## 3. Check the evidence

Run either [notebook](notebooks/README.md) with the ZIP in the same folder. Keep the study code `hdac1`. Verify the six IDs before interpreting the plots. Examine each sample and ask whether a single value explains the difference.

**Try a second probe.** Replace `101451_at` in the feature calculation with `96765_at`. Calculate the group means again.

<details>
<summary>Compare the probes</summary>

The second KO mean is 11.0412 and the WT mean is 10.0470. The difference is about +0.9942. Both probes point in the same direction, but their effect sizes differ. Probes can bind different transcript regions. Check the annotation before combining them. Two probes for Peg3 do not give two independent biological replicates.

</details>

**What can you conclude?** These samples show higher Peg3 probe signals in the knockout group. The experiment alone does not show that HDAC1 acts directly on Peg3. With three profiles per group, report individual values and uncertainty. For a screen of thousands of probes, define the family of tests and account for multiple testing. The selected row is an illustration.

## 4. Transfer the reasoning

- [Leukemia](datasets/leukemia/README.md) uses standardized scores. Why would raising two to a difference of scores give a misleading fold change?
- [Diet](datasets/primates_diet/README.md) has two processing batches. Does the direction agree in each batch?
- [Yeast](datasets/cell_cycle/README.md) has one observation at each time point. What can a peak tell you without a second time course?

<details>
<summary>Check your reasoning</summary>

Leukemia scores measure distance in standard deviations within each array. A difference is in standardized units. In the diet study, compare the same groups within each batch and check the sign before fitting a batch-adjusted model. In yeast, a peak identifies the largest measured value in this series. Reproducible timing requires additional observations.

</details>

[Review the study design and citation](datasets/hdac1/README.md) · [Inspect quality control](qc/README.md#hdac1) · [Compare the biological checks](validation/README.md)
