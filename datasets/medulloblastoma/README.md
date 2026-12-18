# Medulloblastoma subgroups

**How do expression patterns vary among the four tumor subgroups?**

[Analysis ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/medulloblastoma_analysis.zip) · [Supplied ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/medulloblastoma.zip) · [Notebooks](../../notebooks/README.md) · [All studies](../../README.md#study-catalog)

> [!IMPORTANT]
> **Two editions, same IDs.** The Analysis archive (`medulloblastoma_analysis.zip`) is ready for the [notebooks](../../notebooks/README.md) and the worked examples. The Supplied archive (`medulloblastoma.zip`) keeps the deposited scale. If a course or another notebook asks for the study ZIP by its code, download the Supplied archive.

Study code `medulloblastoma` · Analysis units **log2(signal + 20)** · [Scale and file definitions](../../curated/data_dictionary.md)

Primary tumors represent the WNT, SHH, Group 3 and Group 4 subgroups. Expression alone cannot establish mutation status.

## About the study

Robinson and colleagues profiled primary medulloblastomas, a childhood brain tumor, and sequenced tumor genomes to find mutations characteristic of each molecular subgroup. The four subgroups are WNT, SHH, Group 3 and Group 4. The subgroups were themselves defined from expression patterns, so differences between them are expected by construction.

## Start here

| Starter feature | Comparison | Analysis units |
|---|---|---|
| `206646_at` (GLI1) | SHH minus WNT | log2(signal + 20) |

**Predict.** GLI1 is switched on by Sonic hedgehog (SHH) signaling. In which subgroup should it be highest?

<details>
<summary>Check what the data show</summary>

The subgroup means are 9.209 (SHH), 6.065 (G3), 6.031 (WNT) and 6.004 (G4) in log₂(signal + 20), so SHH minus WNT is **+3.18**. Only the SHH subgroup stands out. Because 20 was added to the signal before the logarithm, a difference of 3.18 means that signal plus 20 is about nine times higher, and the ratio of the signals themselves is somewhat larger.

</details>

Both notebooks open with this feature when you enter the study code `medulloblastoma`.

## Study record

| Attribute | Supplied edition, input revision 2026-12-18.3 |
|---|---|
| Organism | Human |
| Tissue | Brain tumor (primary medulloblastoma) |
| Source | [GSE37418](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE37418) |
| Platform | [GPL570](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL570) |
| Expression | 54,613 features × 73 profiles |
| Groups | G3 (16), G4 (39), SHH (10), WNT (8) |
| Scale | natural log |

## Normalization

MAS5 global scaling, reported target 100 (documented). The sample records specify ln(signal + 20). Divide by ln(2) to express the same data as log₂(signal + 20). A one-unit difference refers to a doubling of shifted signal. The inverse natural log recovers a 0.1 intensity grid far more often than the inverse base-2 log. The reconstructed trimmed mean of the unshifted signal is near 500, so the reported target of 100 remains inconsistent with the deposit. Do not rescale to either target. Review the flagged profiles within subgroup.

[Sample distributions, PCA and review flags](../../qc/README.md#medulloblastoma) · [Evidence and analysis units](../../qc/qc_normalization.tsv)

## Curation and interpretation

We retained 73 classified profiles. The three omitted GEO records carry SHH OUTLIER or U labels. We removed 62 AFFX control probes to separate assay controls from biological features.

Feature IDs are probe sets. The GEO platform annotation preserves multiple assignments separated by ///. Retain the probe ID when a symbol is ambiguous or missing. 9,505 rows lack a symbol, and 2,214 rows carry multiple assignments.

[Sample table](../../curated/medulloblastoma_samples.csv) · [Source mapping](../../provenance/README.md) · [Processing log](../../docs/audit_log.md)

## Citation

Robinson G et al., 2012. Novel mutations target distinct subgroups of medulloblastoma. Nature. [PMID 22722829](https://pubmed.ncbi.nlm.nih.gov/22722829/) · [Reuse guidance](../../reuse_and_citation.md)

## Earlier matrix

<details>
<summary>Earlier archived matrix (kept for provenance only)</summary>

[Archived TSV](https://media.githubusercontent.com/media/ahmedmoustafa/gene-expression-datasets/main/datasets/medulloblastoma/medulloblastoma.tsv) · [Original checksums](../../provenance/archived_matrix_manifest.csv)

- **Shape:** 54,675 probe sets × 73 samples
- **Scale:** natural log of signal + 20, as in the deposited measurements

**Notes on the archived measurements.**

Group prefixes are present in the matrix. Match [the sample sheet](medulloblastoma_sample_sheet.tsv) by Sample and verify the Condition column against each prefix. The archived matrix contains 73 of the 76 profiles described in GSE37418. The [MM2S analysis of GSE37418](https://pmc.ncbi.nlm.nih.gov/articles/PMC4827218/) reports eight WNT, ten SHH, 16 Group 3 and 39 Group 4 profiles, plus three outliers outside these groups. The four counts match the 73 supplied samples.

</details>
