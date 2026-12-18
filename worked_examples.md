# Worked examples: how the design changes the analysis

[First study](first_study.md) · [Notebooks](notebooks/README.md) · [Teaching guide](teaching_guide.md) · [Glossary](glossary.md)

The [first study](first_study.md) compares two groups of three samples. Most studies are less simple. Each example below takes one feature from one study and shows the step that a two-group comparison would miss. All numbers come from the analysis archives, and you can reproduce each of them by entering the study code in either [notebook](notebooks/README.md).

**After these examples you will be able to**

1. check whether an effect holds within each batch before pooling batches;
2. describe a time series without treating time points as replicates;
3. compare groups within the levels of a second variable, and explain why the comparison can change;
4. say what one unit means on each scale and when a ratio is a valid summary.

## 1. Batch: does a diet effect hold in both batches?

**Study.** [Diet and liver expression](datasets/primates_diet/README.md), code `primates_diet`. Mice were fed one of four diets, and liver RNA was measured in two processing batches with three mice per diet in each batch. **Feature.** `1425645_s_at` (Cyp2b10), an enzyme of drug and fatty acid metabolism. **Units.** log₂ RMA.

**Predict.** If batch shifted every measurement by the same amount, would the difference between two diets change? What would you see if batch affected one diet more than another?

Mean values by diet and batch:

| Diet | Batch 1 | Batch 2 |
|---|---:|---:|
| ChimpanzeeDiet | 4.338 | 4.458 |
| FastFoodDiet | 6.725 | 6.577 |
| HumanCafeDiet | 7.288 | 6.552 |
| PelletDiet | 7.361 | 6.782 |

Compute PelletDiet minus ChimpanzeeDiet separately in each batch.

<details>
<summary>Check the within-batch comparison</summary>

The difference is +3.02 in batch 1 and +2.32 in batch 2. The direction agrees, and both differences are large, so the diet effect on this feature does not depend on one batch. The sizes differ by 0.70, which shows that the batches are not interchangeable.

A model with a batch term estimates one diet effect while allowing each batch its own baseline. In this study that step matters for the whole screen: a test of the four diets finds 320 probe sets without a batch term and 1,038 with it, because batch otherwise inflates the unexplained variation. The [quality report](qc/README.md#primates_diet) shows that batch, not diet, dominates the first principal component.

</details>

**Common error.** Pooling the six mice per diet and ignoring batch. The pooled difference (+2.67) hides the disagreement between batches and uses a variance that includes the batch shift.

## 2. Time series: what can one peak tell you?

**Study.** [Yeast cell cycle](datasets/cell_cycle/README.md), code `cell_cycle`. Cells were synchronized by elutriation and sampled every 30 minutes from 0 to 6.5 hours, with one sample per time point. **Units.** Signed log₂ ratio against a reference sample, so zero means "equal to the reference".

**Predict.** A gene that is regulated by the cell cycle should rise and fall smoothly. What would a measurement artifact look like?

| Hours | 0 | 0.5 | 1 | 1.5 | 2 | 2.5 | 3 | 3.5 | 4 | 4.5 | 5 | 5.5 | 6 | 6.5 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `YPR119W` (CLB2) | −2.49 | −1.82 | −1.71 | −1.35 | −1.17 | −0.54 | 0.51 | 0.44 | 0.40 | 0.96 | 1.12 | 0.68 | 0.77 | 0.48 |
| `YIL100W` | −0.01 | 0.00 | −0.13 | −1.67 | −0.40 | −0.35 | −0.98 | −0.11 | 0.30 | 0.01 | −0.38 | −0.19 | 5.64 | −0.01 |

Which row looks like regulation, and which looks like a single unusual measurement?

<details>
<summary>Compare the two trajectories</summary>

CLB2 encodes a mitotic cyclin. Its values rise steadily over about five hours and then decline, and neighboring time points support each other. Removing any single point leaves the shape intact. For example, without hour 0 the range shrinks from 3.61 to 2.94, and the highest value stays at hour 5.

`YIL100W` is flat except for one value of 5.64 at hour 6, which would be a 50-fold change that appears and disappears within 30 minutes. No neighboring point supports it. Its "peak" is the largest value in the row, but it is not evidence of regulation.

</details>

**Common error.** Treating the 14 time points as 14 replicates and running a group test. The samples are ordered and each time is observed once, so the series supports a description of a trajectory. A claim that the pattern repeats in every cycle needs a second, independent time course.

## 3. Covariates: does severity explain the difference?

**Study.** [COVID-19 and intensive care](datasets/covid19/README.md), code `covid19`. Blood leukocyte RNA from 100 hospitalized patients with COVID-19 and 26 hospitalized patients without it. Half of the COVID-19 patients (50 of 100) and 16 of the 26 other patients were in intensive care (ICU). **Feature.** DEFA4, a neutrophil granule protein. **Units.** log₂(TPM + 1).

**Predict.** Severe illness of any cause can change blood cell composition. If DEFA4 simply tracked severity, what would happen to the COVID-19 difference inside the ICU group?

Mean values:

| Group | ICU | Not ICU | All |
|---|---:|---:|---:|
| COVID | 7.205 | 5.637 | 6.421 |
| NONCOVID | 4.657 | 3.423 | 4.182 |

Compute COVID minus NONCOVID overall and within each severity level.

<details>
<summary>Check the stratified comparison</summary>

The overall difference is +2.24. Within the ICU it is +2.55, and outside the ICU it is +2.21. Severity matters, because ICU patients have higher DEFA4 in both groups (by 1.57 among COVID-19 patients and by 1.23 among the others). The COVID-19 difference nevertheless persists at both severity levels, so severity alone does not explain it. A model that adjusts for age, sex and ICU status in the 124 patients with complete records estimates +2.38.

</details>

**Common error.** Reading the adjusted estimate as the effect of the infection. ICU admission can itself be a consequence of COVID-19, so adjusting for it changes the question from "how do the groups differ" to "how do they differ at equal severity". Neither answer is causal. Note also the offset in the units: because 1 is added before the logarithm, 2 raised to a difference is only approximately a ratio of TPM values, and the approximation is poor for low values.

## 4. Standardized units: why a z-score difference is not a fold change

**Study.** [Acute leukemia](datasets/leukemia/README.md), code `leukemia`. Bone marrow samples from 27 patients with acute lymphoblastic leukemia (ALL) and 11 with acute myeloid leukemia (AML). **Feature.** `M23197_at` (CD33), a myeloid cell surface marker. **Units.** Within-array z score.

Each array was processed separately: intensities were limited to the range 100 to 16,000, converted to log₂, and then standardized by subtracting the mean of that array and dividing by its standard deviation.

**Predict.** The mean score for CD33 is 0.860 in AML and −0.327 in ALL. Is the AML signal 2^1.19, about 2.3 times, the ALL signal?

<details>
<summary>Check the units</summary>

AML minus ALL is +1.19, and the direction fits the biology, because CD33 marks myeloid cells. The unit, however, is one standard deviation of an array, not one doubling. A difference of 1.19 means that CD33 sits 1.19 array standard deviations higher, relative to the other genes on the same array, in AML than in ALL. Converting this to a fold change would require the standard deviation of each array, which differs between arrays and is not part of the archive.

Report the result as a difference in standardized units. The conversion with a power of 2 is valid only for log₂ values that carry no offset and no standardization.

</details>

**Common error.** Applying the same formula to every study. The table summarizes what one unit means.

| Units | Studies | One unit means | Is 2^difference a ratio? |
|---|---|---|---|
| log₂ intensity, log₂, log₂ RMA | apes, HDAC1, IRF6, BRCA, Huntington's, Parkinson's, diet | A doubling of intensity | Yes |
| log₂(intensity + 1), log₂(signal + 20), log₂(TPM + 1) | aging, medulloblastoma, COVID-19 | A doubling of the value plus its offset | Approximately, and poorly for low values |
| Signed log₂ ratio | yeast | A doubling relative to the reference sample | Yes, relative to the reference |
| Within-array z score | leukemia | One standard deviation of the array | No |

## Where to go next

Every [study record](README.md#study-catalog) names a starter feature and a comparison, and the notebooks use the same starters. After computing a result, compare it with the [biological checks](validation/README.md), which report the same comparisons together with their uncertainty and their sensitivity to individual samples.
