# IRF6 worked example

[Study catalog](README.md#study-catalog) · [Notebooks](notebooks/README.md) · [Teaching guide](teaching_guide.md) · [Glossary](glossary.md)

This page works through one study, [Irf6 knockout in embryonic skin](datasets/irf6/README.md), from the data files to a biological conclusion. It starts with one gene that you can compute by hand and then extends the comparison to all 45,037 probe sets. Each step asks a question first and hides the answer until you open it.

The [R](notebooks/irf6_analysis_r.ipynb) and [Python](notebooks/irf6_analysis_python.ipynb) notebooks run the same steps as code and reproduce every number on this page. You can download [the six profiles](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/irf6_analysis.zip) to follow along.

The current collection presents worked results for IRF6. Earlier releases also reported results for other studies.

Before calculating a difference, ask what else might vary between the groups. The sample records do not identify littermate pairs or record sex. Later we use two expression markers to examine a possible imbalance. Interpret the first comparison as a description of these six samples.

**After this example you will be able to**

1. name the four tables in an archive and say what each one contributes;
2. tell a normalized value from a log-transformed value;
3. check the samples before testing, including the knocked-out gene itself;
4. compute a difference between group means on a log₂ scale, state its direction and convert it to a ratio;
5. test every feature and apply an adjustment for multiple testing;
6. report an effect size beside each adjusted P value;
7. relate a list of genes to the biology of the tissue;
8. state what three replicates per group can and cannot support.

## 1. Understand what was measured

The researchers studied the skin of mouse embryos at embryonic day 17.5. A **knockout** disables a gene. Three samples came from embryos in which the gene Irf6 was knocked out (KO), and three came from embryos with the usual genotype, called wild type (WT).

IRF6 is a transcription factor. In mice that lack it, the outer layer of the skin does not mature: skin cells continue to divide and fail to differentiate. Loricrin is a major protein of fully differentiated skin cells. If differentiation fails, the gene for loricrin (Lor) should be less active in knockout skin. This example tests that expectation first for one probe set and then for the whole array.

A microarray measures RNA abundance with short DNA sequences called probes. Each row of the matrix is a **probe set**, a group of probes designed for one target transcript. Several probe sets can measure the same gene. The feature table maps probe set `1448745_s_at` to Lor.

| File in the archive | What it holds | Why you need it |
|---|---|---|
| `samples.tsv` | One row for each of the six samples, with its group | It connects each column of measurements to KO or WT. |
| `features.tsv` | One row for each of the 45,037 probe sets | It tells you which gene a probe set measures. |
| `analysis.tsv.gz` | One ID column and six columns of measurements | It contains the values you analyze. |
| `units.tsv` | The supplied scale, the transformation and the resulting units | It confirms that the values are already log₂ intensities. |

## 2. Check the scale

**Predict.** The supplied intensities are normalized. Does that mean they are ready for a t test?

| Supplied intensity | KO1 | KO2 | KO3 | WT1 | WT2 | WT3 |
|---|---:|---:|---:|---:|---:|---:|
| Median | 413.5 | 466.8 | 382.4 | 446.3 | 404.3 | 425.2 |
| Mean | 2,352.9 | 2,358.2 | 2,360.4 | 2,337.8 | 2,366.7 | 2,321.3 |

<details>
<summary>Check the scale</summary>

The six means are nearly equal, which is what a global scaling normalization produces. Normalization makes the arrays comparable with each other. It does not change the shape of the distribution.

The shape is strongly skewed. In every sample the mean is five to six times the median, and the values run from 0.4 to 153,870.5. On this scale a few very bright probe sets dominate any mean or variance, and the spread of a probe set grows with its intensity.

Taking log₂ of each value makes the distribution roughly symmetric (medians 8.58 to 8.87, means 8.65 to 8.92) and turns a ratio into a difference. The analysis archive contains these log₂ values. The logarithm must be applied exactly once: a log₂ value of 14 that is logged again becomes 3.8, and all differences shrink.

Twenty of the 270,222 supplied values are below 1, so their logarithms are negative. They are valid measurements near the detection floor, and they remain in the matrix.

</details>

**Common error.** Reading "normalized" as "log-transformed", or applying the logarithm a second time to the analysis archive.

## 3. Check the samples

**Predict.** If the sample labels are correct, what should the Irf6 probe set itself show?

| Probe set | KO1 | KO2 | KO3 | WT1 | WT2 | WT3 |
|---|---:|---:|---:|---:|---:|---:|
| `1418301_at` (Irf6) | 7.222 | 8.795 | 8.793 | 12.668 | 12.103 | 12.008 |

<details>
<summary>Check the labels and the sample relationships</summary>

KO minus WT for the Irf6 probe set is **−3.99**, and every KO value lies below every WT value. The labels agree with the genotypes.

The pairwise Pearson correlations between samples range from 0.896 to 0.930. Correlations within a genotype (0.910 to 0.930) are only slightly higher than correlations between genotypes (0.896 to 0.914). In a principal component analysis, the first component carries 27.0% of the variation and separates the three KO samples from the three WT samples. The second component carries 21.0% and the third 18.6%, and neither separates the genotypes. No sample stands apart from its group, and the [quality report](qc/README.md#irf6) flags none.

With six samples, centering each probe set leaves at most five principal components with nonzero variance. The first component can still explain all the variation if the six samples lie on a single straight line. In these data, it explains 27.0%. The first two components together explain about 48%, so the two-dimensional plot leaves out more than half of the variation.

</details>

**Common error.** Starting the tests before confirming that the columns carry the groups you think they carry.

## 4. Compare one gene by hand

**Predict.** Given what happens to the skin, do you expect the Lor signal to be higher or lower in KO? If the three KO values lie below the three WT values, what sign will "KO minus WT" have? What happens to the sign if you compute "WT minus KO" instead?

You can do this step with a calculator. The table shows the six values for `1448745_s_at`, the Lor probe set. The first row gives the supplied intensities. The second row gives their base-2 logarithms, rounded to three decimals. The analysis archive contains the second row.

| Measurement | KO1 | KO2 | KO3 | WT1 | WT2 | WT3 |
|---|---:|---:|---:|---:|---:|---:|
| Supplied intensity | 16,358.1 | 10,809.1 | 14,699.8 | 123,180.3 | 117,544.6 | 103,568.2 |
| Analysis value (log₂) | 13.998 | 13.400 | 13.844 | 16.910 | 16.843 | 16.660 |

Using the second row, compute the mean of each group. Then subtract the WT mean from the KO mean.

<details>
<summary>Check the calculation and its interpretation</summary>

At full precision, the KO mean is 13.7471 and the WT mean is 16.8045, so KO minus WT is **−3.0574**.

On a log₂ scale, a difference of one unit corresponds to a doubling. Raising 2 to the power −3.0574 gives about **0.12**. This number is the ratio of the two **geometric means**: the geometric mean of the KO intensities is 0.12 times that of the WT intensities. (The geometric mean of three values is the cube root of their product. Averaging logarithms and then reversing the logarithm produces it.)

Reversing the comparison gives +3.0574 and a ratio of about 8.3, which is 1 divided by 0.12. Both statements describe the same six values. The sign depends only on which group you name first, so always state the direction, for example "KO minus WT".

</details>

One row is a small amount of evidence. Two checks make it more convincing or expose its limits.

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

**What you can conclude.** In these samples, Lor probe signals are lower in the knockout group, which agrees with the loss of loricrin that the paper reports. This row was chosen as an illustration. The rest of the page searches across all 45,037 probe sets.

**Common error.** Stating a difference without its direction, or counting three probe sets of one gene as three replicates.

## 5. Test every probe set

For each probe set, a two-sample t test compares the three KO values with the three WT values. The test used here is Welch's t test, the default of `t.test` in R. It does not assume that the two groups have the same variance.

**Predict.** If the knockout changed nothing at all, how many of the 45,037 probe sets would have a raw P value below 0.05?

<details>
<summary>Check the raw P values</summary>

If all 45,037 null hypotheses were true and the null P values were uniform, we would expect about 2,252 results below 0.05 on average (45,037 × 0.05). We observed 5,097. The excess suggests differences between the groups. We do not know how many of the 5,097 are false positives. The comparison alone cannot separate genotype from differences in sample composition.

</details>

**Common error.** Reporting every probe set with P below 0.05 as differentially expressed.

## 6. Adjust for multiple testing

The Benjamini and Hochberg (BH) procedure targets the **false discovery rate**. In each repetition of the analysis, divide the number of false discoveries by the number of discoveries. Use zero if there are no discoveries. With valid P values and independence or certain forms of positive dependence, BH at 0.05 keeps the average of this fraction at or below 5%. The fraction in this particular list of nine is unknown. The procedure sorts the raw P values and compares the value at rank *i* with 0.05 × *i* / 45,037.

| Rule | Probe sets that pass |
|---|---:|
| Raw P below 0.05 | 5,097 |
| BH adjusted P at or below 0.05 | 9 |
| Bonferroni adjusted P at or below 0.05 | 2 |

<details>
<summary>Interpret the three counts</summary>

The last raw P value that passes BH is 0.000009, at rank 9. A probe set therefore needs a raw P value about 5,000 times smaller than 0.05 to enter the list. Of the nine, five are higher in KO and four are lower.

Bonferroni controls a stricter error rate (the chance of even one false entry) and leaves two probe sets. Neither count is "the" number of affected genes. Each answers a different question, and both count probe sets, not genes.

Compare three rows:

| Probe set | KO minus WT | Raw P | BH adjusted P | Passes |
|---|---:|---:|---:|---|
| `1427700_x_at` (Krt6a) | +6.92 | 0.00000004 | 0.0020 | Yes |
| `1448745_s_at` (Lor) | −3.06 | 0.0010 | 0.16 | No |
| `1418301_at` (Irf6) | −3.99 | 0.0091 | 0.28 | No |

Irf6, the gene that was knocked out, does not pass, and neither does the Lor probe set from step 4, although every KO value lies below every WT value in both rows. With three samples per group, a failure to pass is not evidence that a gene is unchanged.

</details>

**Common error.** Reading "not significant after adjustment" as "not different".

## 7. Report the size of each effect

A P value measures how surprising a difference is, given the spread within the groups. It does not measure how large the difference is.

| Probe set | KO1 | KO2 | KO3 | WT1 | WT2 | WT3 | KO minus WT | BH adjusted P |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `1427447_a_at` (Triobp) | 11.58 | 11.57 | 11.54 | 12.22 | 12.20 | 12.17 | −0.63 | 0.045 |
| `1453218_at` (Lce1c) | 4.36 | 7.42 | 4.81 | 16.14 | 16.28 | 16.11 | −10.65 | 0.27 |

**Predict.** Which of these two rows describes the larger biological change? Which one passes the adjustment?

<details>
<summary>Compare size with significance</summary>

`1427447_a_at` passes with a difference of −0.63, a ratio of about 0.65. Its six values are so tightly grouped that even a small shift is detectable. `1453218_at` differs by −10.65, a KO/WT ratio of about 0.000623 (WT/KO ≈ 1,605), and does not pass, because one KO value (7.42) is far from the other two.

In total, 6,623 probe sets differ by at least one log₂ unit (a doubling), and only 8 of them pass. A list built on adjusted P values alone and a list built on fold change alone would therefore be very different lists. Report both numbers for every feature.

Nine probe sets are too few to show which processes change. To describe patterns, define a wider list of **candidates** with a rule stated before looking at the results. The notebook uses raw P below 0.05 and a change of at least 2-fold, which gives 1,463 probe sets (707 higher and 756 lower in KO). The paper used a similar rule. A candidate list does not control the false discovery rate. It is a description of the data, not a list of confirmed genes.

</details>

**Common error.** Ranking by P value and describing the top of the list as "the most changed genes".

### Why did an earlier exercise select 276 probe sets?

An earlier classroom exercise kept rows with an absolute KO minus WT log2 difference of at least 2 and a two-sided Welch P value of at most 0.01. A difference of +2 means four times the WT geometric mean. A difference of −2 means one quarter of it. Predict whether this rule will retain the *Irf6* probe before checking the overlap.

| Selection rule | Biological probe sets |
|---|---:|
| Absolute log2 difference ≥ 2 | 1,051 |
| Raw P ≤ 0.01 | 1,563 |
| Both cutoffs | 276 |
| Welch BH adjusted P ≤ 0.05 | 9 |
| Both cutoffs and BH adjusted P ≤ 0.05 | 6 |

Of the 276 exploratory candidates, 95 have higher and 181 have lower signal in KO. Probe `1418301_at` passes the two exploratory cutoffs. Its adjusted P value of about 0.279 keeps it out of the nine BH discoveries. Conversely, the small change for *Triobp* passes BH but misses the effect cutoff. The two lists answer different questions.

The original 45,101-row table contains 64 technical controls. One control meets the raw P cutoff alone, giving 1,564 rows at that step. The curated matrix excludes controls and already uses log2 values. The final 276 IDs agree in both versions. Adjust P values across the full biological family before inspecting selected rows.

**Try the comparison.** Rank all 45,037 probe sets by absolute effect and then by raw P value. Retain the sign and break ties by probe ID. Only `1449959_x_at` (*Lce1h*) appears in both top tens. Inspect the individual embryo values to explain how a large change can have weaker statistical evidence.

## 8. Read the biology

A list of probe sets is not yet a result. Ask whether related genes change together and whether the changes fit the phenotype.

**Predict.** The paper reports that knockout epidermis has a basal layer and an expanded spinous layer, but no granular or cornified layer, and that cells keep dividing above the basal layer. Which kinds of genes should be lower in knockout skin, and which should be higher?

<details>
<summary>Check the gene families and the paper</summary>

Genes of the outermost layers are lost. Eleven candidate probe sets of the late cornified envelope family (Lce1) are lower in knockout skin by 7 to 11 log₂ units, and loricrin and filaggrin are lower as well. Genes of activated, dividing epidermis are gained: keratins 6a, 6b and 16 and S100a8 and S100a9 are higher by about 6 log₂ units.

Table 1 of the paper lists fold changes for selected genes. The direction agrees for every one, and most sizes are close:

| Gene | Paper | Here (probe sets) |
|---|---:|---|
| Irf6 | −20.4 | −15.9 |
| Loricrin | −7.3 | −8.3, −6.2, −1.3 |
| Filaggrin | −2.6 | −3.4 |
| Keratin 14 | 2.4 | 1.8 to 2.3 |
| Stratifin | 3.3 | 3.6 |
| S100a8 | 61.8 | 62.5 |
| S100a9 | 85.1 | 79.3 |
| Keratin 6b | 156.1 | 123.4 |

The paper used a different model and paired each knockout with a littermate, so exact agreement is not expected. Most of these probe sets do not pass the BH adjustment one by one. Several related genes change in the expected direction. These measurements come from the same embryos, so they provide correlated evidence. The evidence for any single gene is weaker.

</details>

**Common error.** Reporting a list of significant probe sets without asking what the genes have in common.

## 9. Ask what three replicates can support

**The choice of test changes the list.** Repeat the screen with the classical t test, which assumes equal variances in the two groups (`var.equal = TRUE` in R).

<details>
<summary>Compare the two tests</summary>

The equal-variance test gives **253** probe sets after BH adjustment, against 9 for Welch's test. With three values per group, a variance estimate rests on two degrees of freedom and is very unstable. The classical test pools the two variances and always has four degrees of freedom. Welch's test reduces its degrees of freedom when the two estimated variances differ, and the resulting P values are larger. Welch's test is the safer default, because six values cannot check the assumption of equal variance. The comparison shows that a discovery count from six samples depends heavily on the model. Methods that borrow information about variance across probe sets, such as limma, were designed for this situation.

</details>

**How small can the exact rank-sum P value be?** With three samples per group there are 20 ways to split six values into two groups of three. The most extreme split has a two-sided probability of 2 in 20, so an exact two-sided Wilcoxon rank-sum test without ties can never give a P value below 0.1, however large the difference. In this study 9,932 probe sets have complete separation between the groups, when about 4,504 are expected by chance.

**An unrecorded variable.** The sample table records genotype only. Look at two more probe sets:

| Probe set | KO1 | KO2 | KO3 | WT1 | WT2 | WT3 |
|---|---:|---:|---:|---:|---:|---:|
| `1436936_s_at` (Xist) | 7.95 | 8.00 | 8.25 | 8.53 | 15.26 | 15.44 |
| `1417210_at` (Eif2s3y) | 12.31 | 12.33 | 12.28 | 12.36 | 4.48 | 3.28 |

<details>
<summary>Interpret the two rows</summary>

High Xist and low Eif2s3y expression in WT2 and WT3 suggest that these embryos were female and the other four were male. We inferred sex from expression. The sample records do not confirm it. All three knockouts and only one wild type appear to be male. The mean Lor signal in knockouts is 3.16 log₂ units below WT1. This comparison preserves the direction of the difference, but a single reference embryo cannot rule out an effect of sex.

</details>

**Pairing.** The original analysis paired each knockout embryo with a littermate. The deposit does not say which WT sample belongs with which KO sample, and matching by number (KO1 with WT1) is a guess. The analysis above treats the samples as two independent groups.

**What you can conclude.** Knockout skin shows lower signals for late differentiation genes and higher signals for genes of proliferating epidermis, in agreement with the phenotype. The list of individual probe sets is unstable: it changes from 9 to 253 with the choice of test. Report the model, the adjustment, the effect sizes and the individual values, and treat any list as a set of candidates.

## Run the analysis

The [R notebook](notebooks/irf6_analysis_r.ipynb) and the [Python notebook](notebooks/irf6_analysis_python.ipynb) carry out every step of this page in order, with the figures: scale check, sample clustering and PCA, the tests, a volcano plot, the candidate list, a heatmap and the comparison with the paper. The [biological checks](validation/README.md) report the same model.
