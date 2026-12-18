# Worked example: from one probe set to the whole array

[First study](first_study.md) · [Notebooks](notebooks/README.md) · [Teaching guide](teaching_guide.md) · [Glossary](glossary.md)

The [first study](first_study.md) compares one Lor probe set between three knockout and three wild-type skin samples. This example stays with the same study, [Irf6 knockout in embryonic skin](datasets/irf6/README.md), code `irf6`, and extends the comparison to all 45,037 probe sets. All numbers come from the analysis archive, and the [R code at the end](#reproduce-the-numbers-in-r) reproduces them.

IRF6 is the only study in the collection with worked results. The other eleven studies are supplied without solutions, so that they can be used for exercises and projects.

**After this example you will be able to**

1. check the scale of a matrix and decide whether a logarithm is needed;
2. check the samples before testing, including the knocked-out gene itself;
3. test every feature and explain why raw P values cannot be read one at a time;
4. apply and interpret an adjustment for multiple testing;
5. report an effect size beside each adjusted P value;
6. state what three replicates per group can and cannot support.

## 1. Check the scale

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

## 2. Check the samples

**Predict.** If the sample labels are correct, what should the Irf6 probe set itself show?

| Probe set | KO1 | KO2 | KO3 | WT1 | WT2 | WT3 |
|---|---:|---:|---:|---:|---:|---:|
| `1418301_at` (Irf6) | 7.222 | 8.795 | 8.793 | 12.668 | 12.103 | 12.008 |

<details>
<summary>Check the labels and the sample relationships</summary>

KO minus WT for the Irf6 probe set is **−3.99**, and every KO value lies below every WT value. The labels agree with the genotypes.

The pairwise Pearson correlations between samples range from 0.896 to 0.930. Correlations within a genotype (0.910 to 0.930) are only slightly higher than correlations between genotypes (0.896 to 0.914). In a principal component analysis, the first component carries 27.0% of the variation and separates the three KO samples from the three WT samples. The second component carries 21.0% and the third 18.6%, and neither separates the genotypes. No sample stands apart from its group, and the [quality report](qc/README.md#irf6) flags none.

With six samples, the first component cannot carry most of the variation: sample-to-sample noise across 45,037 probe sets is spread over all five available components.

</details>

**Common error.** Starting the tests before confirming that the columns carry the groups you think they carry.

## 3. Test every probe set

For each probe set, a two-sample t test compares the three KO values with the three WT values. The test used here assumes equal variance in the two groups and has 4 degrees of freedom.

**Predict.** If the knockout changed nothing at all, how many of the 45,037 probe sets would have a raw P value below 0.05?

<details>
<summary>Check the raw P values</summary>

Under no effect, 5% of the tests fall below 0.05 by chance: 45,037 × 0.05 is about **2,252** probe sets. The data give **6,557**, which is nearly three times the chance expectation. So the knockout does change expression, but a list of 6,557 would contain on the order of two thousand false entries, and nothing in a single raw P value tells you which ones.

</details>

**Common error.** Reporting every probe set with P below 0.05 as differentially expressed.

## 4. Adjust for multiple testing

The Benjamini and Hochberg (BH) adjustment controls the false discovery rate: among the probe sets that pass at 0.05, about 5% are expected to be false. It sorts the raw P values and compares the value at rank *i* with 0.05 × *i* / 45,037.

| Rule | Probe sets that pass |
|---|---:|
| Raw P below 0.05 | 6,557 |
| BH adjusted P at or below 0.05 | 253 |
| Bonferroni adjusted P at or below 0.05 | 5 |

<details>
<summary>Interpret the three counts</summary>

The last raw P value that passes BH is 0.00028, at rank 253. A probe set therefore needs a raw P value roughly 180 times smaller than 0.05 to enter the list. Of the 253, 133 are higher in KO and 120 are lower.

Bonferroni controls a stricter error rate (the chance of even one false entry) and leaves five probe sets. Neither count is "the" number of affected genes. Each answers a different question, and both count probe sets, not genes.

Compare three rows:

| Probe set | KO minus WT | Raw P | BH adjusted P | Passes |
|---|---:|---:|---:|---|
| `1427700_x_at` (Krt6a) | +6.92 | 0.00000004 | 0.0020 | Yes |
| `1448745_s_at` (Lor) | −3.06 | 0.000095 | 0.035 | Yes |
| `1418301_at` (Irf6) | −3.99 | 0.0021 | 0.099 | No |

Irf6, the gene that was knocked out, does not pass. Its three KO values spread from 7.2 to 8.8, and with three samples per group that spread is enough to keep it off the list. A failure to pass is not evidence that a gene is unchanged.

</details>

**Common error.** Reading "not significant after adjustment" as "not different".

## 5. Report the size of each effect

A P value measures how surprising a difference is, given the spread within the groups. It does not measure how large the difference is.

| Probe set | KO1 | KO2 | KO3 | WT1 | WT2 | WT3 | KO minus WT | BH adjusted P |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `1417364_at` (Eef1g, Gm29753) | 16.147 | 16.125 | 16.140 | 15.884 | 15.877 | 15.876 | +0.26 | 0.015 |
| `1453218_at` (Lce1c) | 4.36 | 7.42 | 4.81 | 16.14 | 16.28 | 16.11 | −10.65 | 0.055 |

**Predict.** Which of these two rows describes the larger biological change? Which one passes the adjustment?

<details>
<summary>Compare size with significance</summary>

`1417364_at` passes with a difference of +0.26, a ratio of about 1.2. Its six values are so tightly grouped that even a small shift is detectable. `1453218_at` differs by −10.65, a ratio of more than a thousand, and does not pass, because one KO value (7.42) is far from the other two.

Of the 253 probe sets that pass, 94 differ by less than one log₂ unit (less than a doubling). In the other direction, 6,623 probe sets differ by at least one unit, and only 159 of them pass. A list built on P values alone and a list built on fold change alone would therefore be very different lists. Report both numbers for every feature, and state any threshold on the effect size before looking at the results.

The largest effects fit the biology. Probe sets for late cornified envelope genes (Lce1 family), loricrin and involucrin are lower in knockout skin, while keratins 6 and 16 and S100a8 and S100a9, which mark proliferating and stressed epidermis, are higher.

</details>

**Common error.** Ranking by P value and describing the top of the list as "the most changed genes".

## 6. Ask what three replicates can support

**The choice of test changes the list.** Repeat the screen with Welch's t test, which does not assume equal variances and is the default of `t.test` in R.

<details>
<summary>Compare the two tests</summary>

Welch's test gives **9** probe sets after BH adjustment, against 253 for the equal-variance test. With three values per group, a variance estimate rests on two degrees of freedom and is very unstable. Welch's test adjusts its degrees of freedom to the two estimated variances, which often leaves between two and four, and the resulting P values are larger. Neither test is wrong. The comparison shows that a discovery count from six samples depends heavily on the model. Methods that borrow information about variance across probe sets, such as limma, were designed for this situation.

</details>

**A rank test cannot help.** With three samples per group there are 20 ways to split six values into two groups of three. The most extreme split has a two-sided probability of 2 in 20, so a Wilcoxon rank-sum test can never give a P value below 0.1, however large the difference. In this study 9,932 probe sets have complete separation between the groups, when about 4,504 are expected by chance.

**An unrecorded variable.** The sample table records genotype only. Look at two more probe sets:

| Probe set | KO1 | KO2 | KO3 | WT1 | WT2 | WT3 |
|---|---:|---:|---:|---:|---:|---:|
| `1436936_s_at` (Xist) | 7.95 | 8.00 | 8.25 | 8.53 | 15.26 | 15.44 |
| `1417210_at` (Eif2s3y) | 12.31 | 12.33 | 12.28 | 12.36 | 4.48 | 3.28 |

<details>
<summary>Interpret the two rows</summary>

Xist is expressed from the inactive X chromosome in females, and Eif2s3y lies on the Y chromosome. The values indicate that WT2 and WT3 are female and that the other four embryos, including all three knockouts, are male. Sex is therefore partly confounded with genotype: every KO sample is male, and two of three WT samples are female.

A comparison of KO with WT on these probe sets gives large mean differences (−5.01 and +5.60) that have nothing to do with Irf6. Neither passes the adjustment, because WT1 sits with the knockouts. For genes that differ between the sexes in skin, the genotype comparison cannot separate the two explanations. The Lor result does not depend on this: KO minus WT1 alone is −3.16.

</details>

**Pairing.** The original analysis paired each knockout embryo with a littermate. The deposit does not say which WT sample belongs with which KO sample, and matching by number (KO1 with WT1) is a guess. The analysis above treats the samples as two independent groups.

**What you can conclude.** Knockout skin shows lower signals for late differentiation genes and higher signals for genes of proliferating epidermis, in agreement with the phenotype. The list of individual probe sets is unstable: it changes from 253 to 9 with the choice of test. Report the model, the adjustment, the effect sizes and the individual values, and treat the list as a set of candidates.

## Other designs

IRF6 compares two groups in one batch. Other studies in the collection add a design feature that changes the analysis. Each question below is left open.

| Design feature | Question to ask before testing |
|---|---|
| Processing batch | Does an effect hold within each batch? What happens to the variance if batches are pooled? |
| Time series with one sample per time point | Which claims need replicates, and which can a single ordered series support? |
| Recorded covariates such as age, sex or severity | Does the comparison change within the levels of a covariate? Which question does an adjusted estimate answer? |
| More than two groups | Which contrast was chosen before looking at the data, and which tests form the multiple-testing family? |
| Values that are not log₂ intensities | What does one unit mean, and is 2 raised to a difference a ratio? |

The last question depends only on the units, which every archive records in `units.tsv`:

| Units | Studies | One unit means | Is 2^difference a ratio? |
|---|---|---|---|
| log₂ intensity, log₂, log₂ RMA | apes, HDAC1, IRF6, BRCA, Huntington's, Parkinson's, diet | A doubling of intensity | Yes |
| log₂(intensity + 1), log₂(signal + 20), log₂(TPM + 1) | aging, medulloblastoma, COVID-19 | A doubling of the value plus its offset | Approximately, and poorly for low values |
| Signed log₂ ratio | yeast | A doubling relative to the reference sample | Yes, relative to the reference |
| Within-array z score | leukemia | One standard deviation of the array | No |

## Reproduce the numbers in R

Place `irf6_analysis.zip` in the working directory. The code uses base R only.

```r
unzip("irf6_analysis.zip")
x = as.matrix(read.delim("irf6_analysis/analysis.tsv.gz", row.names = 1, quote = ""))
ko = x[, 1:3]
wt = x[, 4:6]

# Section 2: the knocked-out gene, sample correlations and PCA
x["1418301_at", ]
round(range(cor(x)[upper.tri(cor(x))]), 3)
pcs = prcomp(t(x))
round(100 * pcs$sdev^2 / sum(pcs$sdev^2), 1)

# Sections 3 and 4: one equal-variance t test per probe set
d = rowMeans(ko) - rowMeans(wt)
s2 = (apply(ko, 1, var) + apply(wt, 1, var)) / 2
p = 2 * pt(-abs(d / sqrt(s2 * 2 / 3)), df = 4)
q = p.adjust(p, "BH")
c(raw = sum(p < 0.05), BH = sum(q <= 0.05), Bonferroni = sum(p.adjust(p, "bonferroni") <= 0.05))

# Section 5: effect size beside significance
table(passes = q <= 0.05, doubling = abs(d) >= 1)

# Section 6: Welch's test
pw = sapply(seq_len(nrow(x)), function(i) t.test(ko[i, ], wt[i, ])$p.value)
sum(p.adjust(pw, "BH") <= 0.05)
```

## Where to go next

Enter `irf6` in either [notebook](notebooks/README.md) to plot the samples and any probe set. The [biological checks](validation/README.md) report the Lor comparison with the same model.
