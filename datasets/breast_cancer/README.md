# BRCA1 and BRCA2 carrier status

**How do irradiated lymphocytes from BRCA2 carriers compare with those from noncarriers?**

[Analysis ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/breast_cancer_analysis.zip) · [Supplied ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/breast_cancer.zip) · [Notebooks](../../notebooks/README.md) · [All studies](../../README.md#study-catalog)

> [!IMPORTANT]
> **Two editions, same IDs.** The Analysis archive (`breast_cancer_analysis.zip`) is ready for the [notebooks](../../notebooks/README.md) and the worked examples. The Supplied archive (`breast_cancer.zip`) keeps the deposited scale. If a course or another notebook asks for the study ZIP by its code, download the Supplied archive.

Study code `breast_cancer` · Analysis units **log2** · [Scale and file definitions](../../curated/data_dictionary.md)

Irradiated lymphocytes from carriers and noncarriers were assayed for expression differences. These measurements describe a blood-derived response to irradiation.

## About the study

Salmon and colleagues collected lymphocytes from women who carry a BRCA1 mutation, women who carry a BRCA2 mutation and noncarrier controls. The cells were cultured and irradiated before RNA was measured, because BRCA1 and BRCA2 take part in DNA repair and the authors expected carriers to respond differently to DNA damage. The measurements therefore describe blood cells after irradiation, not breast tissue and not tumors.

## Start here

| Starter feature | Comparison | Analysis units |
|---|---|---|
| `221749_at` (YTHDF3) | BRCA2 minus Ctrl | log2 |

**Predict.** Choose one carrier group before you look at the data. Is YTHDF3 higher or lower in BRCA2 carriers than in controls?

<details>
<summary>Check what the data show</summary>

The mean is 8.666 in BRCA2 carriers, 7.668 in BRCA1 carriers and 7.510 in controls, so BRCA2 minus Ctrl is **+1.16** log₂ units. The BRCA1 group lies close to the controls for this probe set. Combining the two carrier groups would therefore halve the apparent effect and hide the fact that it is specific to BRCA2 carriers.

</details>

Both notebooks open with this feature when you enter the study code `breast_cancer`.

## Study record

| Attribute | Supplied edition, input revision 2026-12-18.2 |
|---|---|
| Organism | Human |
| Tissue | Irradiated lymphocytes |
| Source | [GSE39976](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE39976) |
| Platform | [GPL571](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL571) |
| Expression | 22,215 features × 26 profiles |
| Groups | Ctrl (9), BRCA1 (9), BRCA2 (8) |
| Scale | log2 |

## Normalization

RMA quantile normalization (documented). GEO identifies the deposited values as RMA signals. The methods also describe later gene-wise median adjustment. Keep the deposited matrix and check whether Ctrl_6 influences comparisons with controls.

[Sample distributions, PCA and review flags](../../qc/README.md#breast_cancer) · [Evidence and analysis units](../../qc/qc_normalization.tsv)

## Curation and interpretation

We retained all 26 profiles. The published filter for unchanged probes is incompletely specified. No filter was inferred from reported discovery counts. We removed 62 AFFX control probes to separate assay controls from biological features.

Feature IDs are probe sets. The GEO platform annotation preserves multiple assignments separated by ///. Retain the probe ID when a symbol is ambiguous or missing. 1,071 rows lack a symbol, and 1,223 rows carry multiple assignments.

[Sample table](../../curated/breast_cancer_samples.csv) · [Source mapping](../../provenance/README.md) · [Processing log](../../docs/audit_log.md)

## Citation

Salmon AY et al., 2013. Determination of molecular markers for BRCA1 and BRCA2 heterozygosity using gene expression profiling. Cancer Prev Res (Phila). [PMID 23341570](https://pubmed.ncbi.nlm.nih.gov/23341570/) · [Reuse guidance](../../reuse_and_citation.md)

## Earlier matrix

<details>
<summary>Earlier archived matrix (kept for provenance only)</summary>

[Archived TSV](https://media.githubusercontent.com/media/ahmedmoustafa/gene-expression-datasets/main/datasets/breast_cancer/breast_cancer.tsv) · [Original checksums](../../provenance/archived_matrix_manifest.csv)

- **Shape:** 22,277 probe sets × 26 samples
- **Scale:** log₂ (no transformation needed)

**Notes on the archived measurements.**

This study examined gene expression in irradiated lymphocytes. The groups describe carrier status. Choose a planned contrast or an omnibus test. If the inferential family covers several contrasts, apply the adjustment to the combined set of P values. Separate adjustments within each contrast answer a different question.

</details>
