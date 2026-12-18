# Parkinson’s disease in blood

**Do independent probes for the same blood marker agree?**

[Analysis ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/parkinsons_analysis.zip) · [Supplied ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/parkinsons.zip) · [Notebooks](../../notebooks/README.md) · [All studies](../../README.md#study-catalog)

> [!IMPORTANT]
> **Two editions, same IDs.** The Analysis archive (`parkinsons_analysis.zip`) is ready for the [notebooks](../../notebooks/README.md) and the worked examples. The Supplied archive (`parkinsons.zip`) keeps the deposited scale. If a course or another notebook asks for the study ZIP by its code, download the Supplied archive.

Study code `parkinsons` · Analysis units **log2** · [Scale and file definitions](../../curated/data_dictionary.md)

Blood expression was measured in 40 people with drug-naive sporadic Parkinson’s disease and 19 controls.

## About the study

Calligaris and colleagues measured RNA in whole blood from 40 people with Parkinson’s disease who had not yet received medication and from 19 controls. They selected candidate genes from the arrays and then measured those candidates with a second method in a separate group of patients. Only the array data are part of this archive.

## Start here

| Starter feature | Comparison | Analysis units |
|---|---|---|
| `209715_at` (CBX5) | PD minus Ctrl | log2 |

**Predict.** CBX5 is one of the candidates that the authors confirmed in their second cohort. How strong do you expect the evidence from the arrays alone to be?

<details>
<summary>Check what the data show</summary>

PD minus Ctrl is **−0.45** log₂ units, with a mean of 7.727 in PD and 8.175 in controls. The adjusted P value is 0.20, and no probe set in the study passes the threshold in this analysis. The arrays point in a direction but cannot confirm the candidate. The confirmation in the paper rests on the second cohort, which is not available here.

</details>

Both notebooks open with this feature when you enter the study code `parkinsons`.

## Study record

| Attribute | Supplied edition, input revision 2026-12-18.2 |
|---|---|
| Organism | Human |
| Tissue | Whole blood |
| Source | [GSE72267](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE72267) |
| Platform | [GPL571](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL571) |
| Expression | 22,215 features × 59 profiles |
| Groups | Ctrl (19), PD (40) |
| Scale | log2 |

## Normalization

RMA normalization (documented). The authors describe RMA before subsequent filtering. Compare results with and without Ctrl19 and retain the recorded identifiers.

[Sample distributions, PCA and review flags](../../qc/README.md#parkinsons) · [Evidence and analysis units](../../qc/qc_normalization.tsv)

## Curation and interpretation

We retained all 59 deposited profiles and the original gaps in the sample numbering. We removed 62 AFFX control probes to separate assay controls from biological features.

Feature IDs are probe sets. The GEO platform annotation preserves multiple assignments separated by ///. Retain the probe ID when a symbol is ambiguous or missing. 1,071 rows lack a symbol, and 1,223 rows carry multiple assignments.

[Sample table](../../curated/parkinsons_samples.csv) · [Source mapping](../../provenance/README.md) · [Processing log](../../docs/audit_log.md)

## Citation

Calligaris R et al., 2015. Blood transcriptomics of drug-naive sporadic Parkinson's disease patients. BMC Genomics. [PMID 26510930](https://pubmed.ncbi.nlm.nih.gov/26510930/) · [Reuse guidance](../../reuse_and_citation.md)

## Earlier matrix

<details>
<summary>Earlier archived matrix (kept for provenance only)</summary>

[Archived TSV](https://media.githubusercontent.com/media/ahmedmoustafa/gene-expression-datasets/main/datasets/parkinsons/parkinsons.tsv) · [Original checksums](../../provenance/archived_matrix_manifest.csv)

- **Shape:** 22,277 probe sets × 59 samples
- **Scale:** log₂ (no transformation needed)

**Notes on the archived measurements.**

Use the 19 Ctrl and 40 PD columns present in this file. Preserve gaps in the numeric suffixes. A simple contrast describes an association. Verify any demographic covariates against original sample records before fitting an adjusted model.

</details>
