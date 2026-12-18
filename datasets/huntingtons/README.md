# Huntington’s disease in blood

**What can a small blood study tell us about previously proposed markers?**

[Analysis ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/huntingtons_analysis.zip) · [Supplied ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/huntingtons.zip) · [Notebooks](../../notebooks/README.md) · [All studies](../../README.md#study-catalog)

> [!IMPORTANT]
> **Two editions, same IDs.** The Analysis archive (`huntingtons_analysis.zip`) is ready for the [notebooks](../../notebooks/README.md) and the worked examples. The Supplied archive (`huntingtons.zip`) keeps the deposited scale. If a course or another notebook asks for the study ZIP by its code, download the Supplied archive.

Study code `huntingtons` · Analysis units **log2** · [Scale and file definitions](../../curated/data_dictionary.md)

Blood profiles from 12 participants with Huntington’s disease and ten controls allow evaluation of previously proposed markers.

## About the study

Runne and colleagues measured RNA in blood lymphocytes from 12 people with Huntington’s disease and 10 controls. An earlier study had proposed a set of blood RNAs as markers of the disease, and this study tested whether those candidates could be confirmed. The authors found the markers to be weak overall, with a modest increase of one RNA, IER3.

## Start here

| Starter feature | Comparison | Analysis units |
|---|---|---|
| `201631_s_at` (IER3) | HD minus Ctrl | log2 |

**Predict.** The mean difference for IER3 is large. Does a large mean difference guarantee statistical support?

<details>
<summary>Check what the data show</summary>

HD minus Ctrl is **+1.33** log₂ units, but the individual values overlap widely: they range from 5.36 to 10.44 in the HD group and from 4.84 to 7.72 in controls. After adjustment across all 54,613 probe sets, the adjusted P value is close to 1, and no probe set in the study passes the threshold. A screen without discoveries does not show that the groups are the same. It shows that this sample size cannot separate a real difference from variation between people.

</details>

Both notebooks open with this feature when you enter the study code `huntingtons`.

## Study record

| Attribute | Supplied edition, input revision 2026-12-18.2 |
|---|---|
| Organism | Human |
| Tissue | Peripheral blood lymphocytes |
| Source | [GSE8762](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE8762) |
| Platform | [GPL570](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL570) |
| Expression | 54,613 features × 22 profiles |
| Groups | Ctrl (10), HD (12) |
| Scale | log2 |

## Normalization

RMA quantile normalization (documented). The correlation screen identifies profiles in both groups. Review the three listed accessions and compare group estimates with each left out in turn. Use individual accession IDs.

[Sample distributions, PCA and review flags](../../qc/README.md#huntingtons) · [Evidence and analysis units](../../qc/qc_normalization.tsv)

## Curation and interpretation

We used unique GEO accessions to distinguish samples with repeated condition labels. We removed 62 AFFX control probes to separate assay controls from biological features.

Feature IDs are probe sets. The GEO platform annotation preserves multiple assignments separated by ///. Retain the probe ID when a symbol is ambiguous or missing. 9,505 rows lack a symbol, and 2,214 rows carry multiple assignments.

[Sample table](../../curated/huntingtons_samples.csv) · [Source mapping](../../provenance/README.md) · [Processing log](../../docs/audit_log.md)

## Citation

Runne H et al., 2007. Analysis of potential transcriptomic biomarkers for Huntington’s disease in peripheral blood. Proc Natl Acad Sci USA. [PMID 17724341](https://pubmed.ncbi.nlm.nih.gov/17724341/) · [Reuse guidance](../../reuse_and_citation.md)

## Earlier matrix

<details>
<summary>Earlier archived matrix (kept for provenance only)</summary>

[Archived TSV](https://media.githubusercontent.com/media/ahmedmoustafa/gene-expression-datasets/main/datasets/huntingtons/huntingtons.tsv) · [Original checksums](../../provenance/archived_matrix_manifest.csv)

- **Shape:** 54,675 probe sets × 22 samples
- **Scale:** log₂ (no transformation needed)

**Notes on the archived measurements.**

The headers repeat Ctrl ten times and HD twelve times. Use [the sample key](huntingtons_sample_key.csv) in file order before reordering any columns. The feature identifiers and 22 measurements in each of the 54,675 rows agree with the [GSE8762 series matrix](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE8nnn/GSE8762/matrix/GSE8762_series_matrix.txt.gz). The sample accessions follow that file. The accompanying Borovecki et al. [paper](https://pubmed.ncbi.nlm.nih.gov/16043692/) is earlier related work. For this matrix, cite PMID 17724341.

</details>
