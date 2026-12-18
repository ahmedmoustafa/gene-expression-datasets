# First study: does the loricrin signal change when Irf6 is absent?

[Study catalog](README.md#study-catalog) · [Download the six profiles](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/irf6_analysis.zip) · [R notebook](notebooks/irf6_analysis_r.ipynb) · [Python notebook](notebooks/irf6_analysis_python.ipynb) · [Glossary](glossary.md)

You can complete this example with a calculator. No software is required, and it takes about 20 minutes.

**After this example you will be able to**

1. name the four tables in an archive and say what each one contributes;
2. tell a normalized value from a log-transformed value;
3. read the values of one feature across the samples of two groups;
4. compute a difference between group means on a log₂ scale and convert it to a ratio;
5. explain why reversing a comparison changes the sign but not the finding;
6. state what a single difference can and cannot support.

## 1. Understand what was measured

The researchers studied the skin of mouse embryos at embryonic day 17.5. A **knockout** disables a gene. Three samples came from embryos in which the gene Irf6 was knocked out (KO), and three came from embryos with the usual genotype, called wild type (WT).

IRF6 is a transcription factor. In mice that lack it, the outer layer of the skin does not mature: skin cells continue to divide and fail to differentiate. Loricrin is a major protein of fully differentiated skin cells. If differentiation fails, the gene for loricrin (Lor) should be less active in knockout skin. This example tests that expectation.

A microarray measures RNA abundance with short DNA sequences called probes. Each row of the matrix is a **probe set**, a group of probes designed for one target transcript. Several probe sets can measure the same gene. The feature table maps probe set `1448745_s_at` to Lor.

| File in the archive | What it holds | Why you need it |
|---|---|---|
| `samples.tsv` | One row for each of the six samples, with its group | It connects each column of measurements to KO or WT. |
| `features.tsv` | One row for each of the 45,037 probe sets | It tells you which gene a probe set measures. |
| `analysis.tsv.gz` | One ID column and six columns of measurements | It contains the values you analyze. |
| `units.tsv` | The supplied scale, the transformation and the resulting units | It confirms that the values are already log₂ intensities. |

> [!NOTE]
> **Predict before you calculate.** Given what happens to the skin, do you expect the Lor signal to be higher or lower in KO? If the three KO values lie below the three WT values, what sign will "KO minus WT" have? What happens to the sign if you compute "WT minus KO" instead?

## 2. Read one row

The table shows the six values for `1448745_s_at`. The first row gives the supplied intensities. The second row gives their base-2 logarithms, rounded to three decimals. The analysis archive contains the second row.

| Measurement | KO1 | KO2 | KO3 | WT1 | WT2 | WT3 |
|---|---:|---:|---:|---:|---:|---:|
| Supplied intensity | 16,358.1 | 10,809.1 | 14,699.8 | 123,180.3 | 117,544.6 | 103,568.2 |
| Analysis value (log₂) | 13.998 | 13.400 | 13.844 | 16.910 | 16.843 | 16.660 |

**Normalized is not the same as log-transformed.** The supplied intensities are already normalized: the original investigators scaled each array so that the six arrays are comparable. They are still on a linear scale, where a doubling from 100 to 200 and a doubling from 10,000 to 20,000 look very different. The logarithm is a second, separate step that turns every doubling into a step of one unit. Apply it once. The analysis archive has already applied it.

Using the second row, compute the mean of each group. Then subtract the WT mean from the KO mean.

<details>
<summary>Check the calculation and its interpretation</summary>

At full precision, the KO mean is 13.7471 and the WT mean is 16.8045, so KO minus WT is **−3.0574**.

On a log₂ scale, a difference of one unit corresponds to a doubling. Raising 2 to the power −3.0574 gives about **0.12**. This number is the ratio of the two **geometric means**: the geometric mean of the KO intensities is 0.12 times that of the WT intensities. (The geometric mean of three values is the cube root of their product. Averaging logarithms and then reversing the logarithm produces it.)

Reversing the comparison gives +3.0574 and a ratio of about 8.3, which is 1 divided by 0.12. Both statements describe the same six values. The sign depends only on which group you name first, so always state the direction, for example "KO minus WT".

</details>

## 3. Test the result against other evidence

One row is a small amount of evidence. Three checks make it more convincing or expose its limits.

**Look at every value.** All three KO values lie below all three WT values, and the gap between the groups (about 2.7 units) is far larger than the spread within either group. The difference does not depend on a single sample.

**Compare other probe sets for the same gene.** The array carries two more Lor probe sets. Their analysis values are:

| Probe set | KO1 | KO2 | KO3 | WT1 | WT2 | WT3 |
|---|---:|---:|---:|---:|---:|---:|
| `1420183_at` | 13.470 | 13.316 | 13.390 | 15.969 | 16.134 | 15.962 |
| `1420184_at` | 8.407 | 8.180 | 7.976 | 8.238 | 8.597 | 8.909 |

Compute KO minus WT for each.

<details>
<summary>Compare the three probe sets</summary>

The differences are −2.6299 for `1420183_at` and −0.3938 for `1420184_at`. All three probe sets point in the same direction, but their sizes differ (−3.06, −2.63 and −0.39). The third probe set also reads about 8 log₂ units lower than the other two in wild-type skin, so it detects the transcript weakly, and for this probe set one KO value (8.407) lies above one WT value (8.238). Probe sets can target different regions of a transcript and can differ in sensitivity, so disagreement in size is common.

The three probe sets were measured in the same six samples. They are repeated measurements of one gene, not additional biological replicates, and they do not make the sample size nine per group.

</details>

**Run the notebook.** Open the [R](notebooks/irf6_analysis_r.ipynb) or [Python](notebooks/irf6_analysis_python.ipynb) notebook with the archive in the same folder. It repeats this calculation, plots the six values and continues with the whole array.

> [!TIP]
> **What you can conclude.** In these samples, Lor probe signals are lower in the knockout group, which agrees with the loss of loricrin that the paper reports. The experiment alone does not show that IRF6 acts directly on Lor: a tissue that fails to differentiate contains fewer loricrin-producing cells, whatever regulates the gene. The original analysis paired each knockout embryo with a littermate. The deposit does not identify the pairs, so the six samples are treated here as two independent groups. This row was chosen as an illustration. A search across all 45,037 probe sets needs a statistical test for each one and an adjustment for multiple testing.

## 4. Continue with the whole array

The [worked example](worked_examples.md) stays with the same six samples and takes the next steps: it checks the scale and the samples, tests every probe set, adjusts for multiple testing, reads the biology and asks what three replicates per group can support.

The same five steps apply to every study in the collection: understand the design, predict, verify the tables, compute with all values visible, and challenge the result. The design changes what "compute" means. The other eleven studies are supplied without worked results, so that they can be used for exercises and projects. Each [study record](README.md#study-catalog) names a starter feature and a comparison.

[Study record and citation](datasets/irf6/README.md) · [Quality report](qc/README.md#irf6) · [Biological checks](validation/README.md)
