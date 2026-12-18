# First study: does the Peg3 signal change when Hdac1 is absent?

[Study catalog](README.md#study-catalog) · [Download the six profiles](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/hdac1_analysis.zip) · [Python notebook](notebooks/explore_python.ipynb) · [R notebook](notebooks/explore_r.ipynb) · [Glossary](glossary.md)

You can complete this example with a calculator. No software is required, and it takes about 20 minutes.

**After this example you will be able to**

1. name the four tables in an archive and say what each one contributes;
2. read the values of one feature across the samples of two groups;
3. compute a difference between group means on a log₂ scale and convert it to a ratio;
4. explain why reversing a comparison changes the sign but not the finding;
5. state what a single difference can and cannot support.

## 1. Understand what was measured

The researchers studied mouse embryonic stem cells. A **knockout** disables a gene. Three samples came from cells in which the gene Hdac1 was knocked out (KO), and three came from cells with the usual genotype, called wild type (WT).

HDAC1 is a histone deacetylase. Enzymes of this family remove acetyl groups from histones, which usually makes the nearby DNA less accessible and reduces transcription. If HDAC1 helps to keep a gene switched off, that gene should become more active when HDAC1 is missing. This example tests that expectation for Peg3, an imprinted gene. The [biological checks](validation/README.md) compare the result with the original publication.

A microarray measures RNA abundance with short DNA sequences called probes. Each row of the matrix is a **probe set**, a group of probes designed for one target transcript. Several probe sets can measure the same gene. The feature table maps probe set `101451_at` to Peg3.

| File in the archive | What it holds | Why you need it |
|---|---|---|
| `samples.tsv` | One row for each of the six samples, with its group | It connects each column of measurements to WT or KO. |
| `features.tsv` | One row for each of the 12,422 probe sets | It tells you which gene a probe set measures. |
| `analysis.tsv.gz` | One ID column and six columns of measurements | It contains the values you analyze. |
| `units.tsv` | The supplied scale, the transformation and the resulting units | It confirms that the values are already log₂ intensities. |

> [!NOTE]
> **Predict before you calculate.** Given what HDAC1 does, do you expect the Peg3 signal to be higher or lower in KO? If the three KO values exceed the three WT values, what sign will "KO minus WT" have? What happens to the sign if you compute "WT minus KO" instead?

## 2. Read one row

The table shows the six values for `101451_at`. The first row gives the supplied intensities, which the original investigators had already scaled. The second row gives their base-2 logarithms, rounded to three decimals. The analysis archive contains the second row.

| Measurement | WT1 | WT2 | WT3 | KO1 | KO2 | KO3 |
|---|---:|---:|---:|---:|---:|---:|
| Supplied intensity | 279.5 | 276.9 | 263.9 | 740.3 | 752.4 | 779.3 |
| Analysis value (log₂) | 8.127 | 8.113 | 8.044 | 9.532 | 9.555 | 9.606 |

Using the second row, compute the mean of each group. Then subtract the WT mean from the KO mean.

<details>
<summary>Check the calculation and its interpretation</summary>

At full precision, the WT mean is 8.0946 and the KO mean is 9.5645, so KO minus WT is **+1.4699**.

On a log₂ scale, a difference of one unit corresponds to a doubling. Raising 2 to the power 1.4699 gives about **2.77**. This number is the ratio of the two **geometric means**: the geometric mean of the KO intensities is 2.77 times that of the WT intensities. (The geometric mean of three values is the cube root of their product. Averaging logarithms and then reversing the logarithm produces it.)

Reversing the comparison gives −1.4699 and a ratio of about 0.36, which is 1 divided by 2.77. Both statements describe the same six values. The sign depends only on which group you name first, so always state the direction, for example "KO minus WT".

</details>

## 3. Test the result against other evidence

One row is a small amount of evidence. Three checks make it more convincing or expose its limits.

**Look at every value.** All three KO values exceed all three WT values, and the values within each group are close together. The difference does not depend on a single sample.

**Compare other probe sets for the same gene.** The array carries two more Peg3 probe sets. Their analysis values are:

| Probe set | WT1 | WT2 | WT3 | KO1 | KO2 | KO3 |
|---|---:|---:|---:|---:|---:|---:|
| `96765_at` | 10.139 | 10.117 | 9.884 | 11.229 | 10.916 | 10.979 |
| `161316_f_at` | 8.881 | 8.885 | 8.900 | 9.073 | 9.291 | 9.059 |

Compute KO minus WT for each.

<details>
<summary>Compare the three probe sets</summary>

The differences are +0.9942 for `96765_at` and +0.2528 for `161316_f_at`. All three probe sets point in the same direction, but their sizes differ (+1.47, +0.99 and +0.25). Probe sets can target different regions of a transcript and can differ in sensitivity, so disagreement in size is common.

The three probe sets were measured in the same six samples. They are repeated measurements of one gene, not additional biological replicates, and they do not make the sample size nine per group.

</details>

**Run the notebook.** Open either [notebook](notebooks/README.md) with the archive in the same folder and keep the study code `hdac1`. It repeats this calculation, plots the six values and shows how the samples relate to each other.

> [!TIP]
> **What you can conclude.** In these samples, Peg3 probe signals are higher in the knockout group. The experiment alone does not show that HDAC1 acts directly on Peg3. This row was chosen as an illustration. A search across all 12,422 probe sets needs a statistical test for each one and an adjustment for multiple testing, as described in the [biological checks](validation/README.md#methods).

## 4. Transfer the reasoning

The same five steps apply to every study: understand the design, predict, verify the tables, compute with all values visible, and challenge the result. The design changes what "compute" means. Each question below has a full [worked example](worked_examples.md).

| Study | Question | Worked example |
|---|---|---|
| [Diet and liver](datasets/primates_diet/README.md) | The samples were processed in two batches. Does a diet difference hold within each batch? | [Batch](worked_examples.md#1-batch-does-a-diet-effect-hold-in-both-batches) |
| [Yeast cell cycle](datasets/cell_cycle/README.md) | There is one sample at each time point. What can a peak tell you? | [Time series](worked_examples.md#2-time-series-what-can-one-peak-tell-you) |
| [COVID-19](datasets/covid19/README.md) | Patients differ in severity. Does the comparison change within each severity group? | [Covariates](worked_examples.md#3-covariates-does-severity-explain-the-difference) |
| [Leukemia](datasets/leukemia/README.md) | The values are standardized scores. Why is 2 raised to a difference not a fold change? | [Standardized units](worked_examples.md#4-standardized-units-why-a-z-score-difference-is-not-a-fold-change) |

[Study record and citation](datasets/hdac1/README.md) · [Quality report](qc/README.md#hdac1) · [Biological checks](validation/README.md)
