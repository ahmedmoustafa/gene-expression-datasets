# Teaching guide

[First study](first_study.md) · [Worked examples](worked_examples.md) · [Notebooks](notebooks/README.md) · [Glossary](glossary.md) · [Study catalog](README.md#study-catalog)

This guide is for instructors. It maps each study to a learning objective, a starter feature and a common error, so that an exercise can be chosen by what students should learn and not by the disease or organism.

## A path for every exercise

Each exercise follows the same five steps. Students write down a prediction before they open the data, and they compare their result with the published checks only at the end.

```mermaid
flowchart LR
    A["1. Context<br/>organism, design,<br/>experimental unit"] --> B["2. Predict<br/>one feature,<br/>one direction"]
    B --> C["3. Verify<br/>IDs, groups,<br/>units"]
    C --> D["4. Compute and plot<br/>every value,<br/>then the effect"]
    D --> E["5. Challenge<br/>one sensitivity check,<br/>one limitation"]
    E -. "revise the prediction" .-> B
```

1. **Context.** Students name the organism, the groups and the experimental unit, and they count the independent units per group.
2. **Predict.** They choose a feature and a contrast, state the expected direction and give a reason from the paper.
3. **Verify.** They confirm that sample and feature IDs match the matrix and read the units before any calculation.
4. **Compute and plot.** They show the individual values, then estimate the effect with its direction. A screen of many features needs a defined set of tests and an adjustment for multiple testing.
5. **Challenge.** They change one defensible choice, report which part of the conclusion survives, and name one limitation.

## Choose a study by objective

Levels follow the design. **Level 1** studies compare two groups. **Level 2** studies add several groups, a batch or a zero-handling decision. **Level 3** studies add covariates, time order, cross-species measurement or a null result. The time is an estimate for one guided session with the notebook, and it has not been measured in a classroom.

| Level | Study and code | Students learn to | Starter feature and contrast | Common error | Time |
|---|---|---|---|---|---|
| 1 | [HDAC1](datasets/hdac1/README.md) `hdac1` | Interpret a log₂ difference and its direction | `101451_at` (Peg3), KO minus WT | Omitting the direction of the contrast | 45 min |
| 1 | [IRF6](datasets/irf6/README.md) `irf6` | Judge what three replicates support | `1448745_s_at` (Lor), KO minus WT | Pairing samples by their numbers without a pairing key | 45 min |
| 1 | [Leukemia](datasets/leukemia/README.md) `leukemia` | Distinguish standardized units from log₂ units | `M23197_at` (CD33), AML minus ALL | Reporting a z-score difference as a fold change | 60 min |
| 2 | [BRCA carriers](datasets/breast_cancer/README.md) `breast_cancer` | Choose a contrast among three groups | `221749_at` (YTHDF3), BRCA2 minus Ctrl | Combining the two carrier groups without a hypothesis | 60 min |
| 2 | [Hippocampal aging](datasets/cognitive_aging/README.md) `cognitive_aging` | Compare ordered groups and handle zeros | `1370862_at` (Apoe), M23 minus M3 | Describing the whole age course from its two end points | 60 min |
| 2 | [Medulloblastoma](datasets/medulloblastoma/README.md) `medulloblastoma` | Interpret a difference on a scale with an offset | `206646_at` (GLI1), SHH minus WNT | Inferring a mutation from subgroup expression | 60 min |
| 2 | [Diet and liver](datasets/primates_diet/README.md) `primates_diet` | Check an effect within each batch | `1425645_s_at` (Cyp2b10), PelletDiet minus ChimpanzeeDiet | Pooling batches before comparing them | 75 min |
| 3 | [African apes](datasets/african_apes/README.md) `african_apes` | Question whether an assay measures the same thing in each group | `39350_at` (GPC3), Bonobo minus Human | Reading a probe binding difference as an expression difference | 75 min |
| 3 | [Huntington's disease](datasets/huntingtons/README.md) `huntingtons` | Interpret a screen with no discoveries | `201631_s_at` (IER3), HD minus Ctrl | Treating the absence of discoveries as proof of no effect | 75 min |
| 3 | [Parkinson's disease](datasets/parkinsons/README.md) `parkinsons` | Separate a discovery cohort from a validation cohort | `209715_at` (CBX5), PD minus Ctrl | Claiming that the discovery array confirms the validation assay | 75 min |
| 3 | [COVID-19](datasets/covid19/README.md) `covid19` | Compare groups within levels of a covariate | `DEFA4`, COVID minus NONCOVID | Reading an adjusted estimate as a causal effect | 90 min |
| 3 | [Yeast cell cycle](datasets/cell_cycle/README.md) `cell_cycle` | Describe a time series without replicates | `YPR119W` (CLB2), values in time order | Treating time points as replicates | 75 min |

The four [worked examples](worked_examples.md) give full solutions for the diet, yeast, COVID-19 and leukemia rows. The [first study](first_study.md) does the same for HDAC1.

## Prerequisites

Students need the meaning of a mean, a logarithm and a scatter plot. The first study introduces everything else. Level 2 and level 3 exercises assume that students have completed the first study and can run a notebook. An exercise that screens all features also assumes a first course in statistical testing.

## A short exercise on excluding samples

A student reports that removing an unusual sample increased the number of discoveries, and concludes that the sample was defective. What evidence is missing?

<details>
<summary>Discuss after students have answered</summary>

A larger number of discoveries can follow from a change in variance, in group balance or in the set of features tested. It is not evidence of a technical fault. Students should check the technical records and the sample labels, and they should compare the effect estimates with and without the profile. Both analyses should remain visible in the report. A defensible exclusion rule is stated before the results are known and does not depend on whether it produces more discoveries. The [influence table](validation/validation_influence.tsv) shows how much each flagged profile changes the published checks.

</details>

## Assessing student work

A complete submission contains one labeled figure that shows individual values, one effect or trajectory with its direction and units, one sensitivity check and one stated limitation. Assess the reasoning, including when no feature passes adjustment, because a well-supported null result is a valid finding.

> [!NOTE]
> The [biological checks](validation/README.md) publish reference results for every study, including effects for the starter features. If you use a study for graded work, either ask for a comparison that the public table does not report or assess how students explain agreement and disagreement with it. Ask students to cite any public example they consult.
