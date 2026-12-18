# Review of collection v1.0.0

> [!NOTE]
> This page records the author's own review before v1.0.0. An independent audit followed, and its findings and the resulting changes are in the [audit log](audit_log.md) under v1.0.1. File names below follow the current convention.

18 December 2026 · [Baseline](https://github.com/ahmedmoustafa/gene-expression-datasets/tree/64e43c419ace3b7275462d8b85d1546707c31daa) · [Changes and decisions](audit_log.md)

## Learning and navigation

| Reader task | Problem identified | Revision and acceptance check |
|---|---|---|
| Interpret the first matrix | Earlier examples assumed familiarity with probes, units and logarithms. | A [six-profile example](../irf6_worked_example.md) introduces the biological question before the operation. It includes the numbers, a prediction, feedback, a reversed contrast and a second probe. Both calculations were tested in both languages. |
| Choose a study | A long file list left the reader to infer what each dataset could answer. | Added a goal-based opening, common catalog headings, study questions and a teaching guide organized by learning objective. Each study has two named downloads with matching IDs. |
| Learn without a specific programming language | Reading the data required separate preparation code to get comparable analysis units. | Added precomputed tables with units, independent file checks and equivalent notebooks. A reader can use the six-profile example without a kernel. |
| Evaluate evidence | Statistical discoveries could be mistaken for independent biological confirmation. | Linked the original studies and separated directional agreement, sample influence, null findings, design limitations and missing validation data. |
| Reuse and cite | Input dates, R schema and collection version could be confused. | Added the collection changelog, source-specific attribution and separate checksums for each edition. |

## Scientific and engineering review

- Compared designs, experimental units, processing steps and study-specific limitations across all twelve records. The [results](../validation/README.md) report a lack of support where relevant. No additional sample was removed. The conditional effects are model-dependent.
- Checked all 12,401,176 measurements in each language, ordered sample and feature IDs, units and archive digests. All 12 analysis ZIPs matched a second build byte for byte in the tested environment. Both notebook files passed schema checks and their code cells ran in order for each study using local interpreters. A browser-hosted R kernel was outside these tests.
- Checked local document links, section targets, archive paths, catalog entries and notebook references. Inspected examples in the context of the rendered GitHub pages. The link test cannot guarantee future availability of external sites.
- Recomputed group tests, individual and joint omissions, marker effects, covariate sensitivity and COVID-19 source contrasts. The full release checks and source-dependent commands are in [reproducibility.md](../reproducibility.md).
- Reviewed plain-language definitions, hierarchy, table widths, units, capitalization and consistency. Kept the detailed method records separate from the first-use path. Tables and stepwise instructions carry the comparisons directly. The existing per-study figures show distributions, density and sample relationships.

## Remaining limits

The review used independent calculations and repeat builds. It did not include an external peer review or a classroom usability trial. Missing batch records cannot be recovered from a principal component plot. Comparison with an article depends on which samples, measurements and methods are available. The oldest archived files retain historical transformations and belong to the source comparison path only.
