# Irf6 knockout in embryonic skin

**Do skin differentiation markers change together after the knockout?**

[Analysis ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/irf6_analysis.zip) · [Supplied ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/irf6.zip) · [Notebook](../../notebooks/irf6_analysis.ipynb) · [All studies](../../README.md#study-catalog)

> [!IMPORTANT]
> **Two editions, same IDs.** The Analysis archive (`irf6_analysis.zip`) is ready for the [notebook](../../notebooks/irf6_analysis.ipynb), the [first study](../../first_study.md) and the [worked example](../../worked_examples.md). The Supplied archive (`irf6.zip`) keeps the deposited scale. If a course or another notebook asks for the study ZIP by its code, download the Supplied archive.

Study code `irf6` · Analysis units **log2 intensity** · [Scale and file definitions](../../curated/data_dictionary.md)

Skin from three knockout and three wild-type embryos was sampled at embryonic day 17.5. A verified pairing key is unavailable.

## About the study

Ingraham and colleagues studied mice that lack the transcription factor IRF6. In these mice the outer layer of the skin does not mature, because skin cells continue to divide and fail to differentiate. The arrays compare skin from knockout and wild-type embryos at embryonic day 17.5.

## Start here

| Starter feature | Comparison | Analysis units |
|---|---|---|
| `1448745_s_at` (Lor) | KO minus WT | log2 intensity |

**Predict.** Loricrin (Lor) is a protein of fully differentiated skin cells. If differentiation fails, will Lor be higher or lower in knockout skin?

<details>
<summary>Check what the data show</summary>

The log₂ intensities are 14.00, 13.40 and 13.84 in KO and 16.91, 16.84 and 16.66 in WT, so KO minus WT is **−3.06**. Every KO value lies below every WT value, which agrees with the loss of loricrin reported in the paper. The original analysis paired each knockout embryo with a littermate. The deposit does not identify the pairs, so the samples must be analyzed as two independent groups. The [first study](../../first_study.md) works through this calculation, and the [worked example](../../worked_examples.md) extends it to the whole array.

</details>

The [notebook](../../notebooks/irf6_analysis.ipynb) starts from this feature and continues with the whole array.

## Study record

| Attribute | Supplied edition, input revision 2026-12-18.2 |
|---|---|
| Organism | Mouse |
| Tissue | Skin (E17.5 embryos) |
| Source | [GSE5800](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE5800) |
| Platform | [GPL1261](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL1261) |
| Expression | 45,037 features × 6 profiles |
| Groups | KO (3), WT (3) |
| Scale | linear |

## Normalization

MAS5 values with evidence of global scaling (inferred). GEO specifies MAS5. The six full arrays have 2% trimmed means from 1500.007 to 1500.009, consistent with a common target near 1,500. The authors also describe a separate dChip analysis of CEL files. Do not attribute that model to the deposited signals.

[Sample distributions, PCA and review flags](../../qc/README.md#irf6) · [Evidence and analysis units](../../qc/qc_normalization.tsv)

## Curation and interpretation

We retained all six GEO profiles on the MAS 5.0 intensity scale. We preserved sample order without inferring pairs. We removed 64 AFFX control probes to separate assay controls from biological features.

Feature IDs are probe sets. The GEO platform annotation preserves multiple assignments separated by ///. Retain the probe ID when a symbol is ambiguous or missing. 5,190 rows lack a symbol, and 1,196 rows carry multiple assignments.

[Sample table](../../curated/irf6_samples.csv) · [Source mapping](../../provenance/README.md) · [Processing log](../../docs/audit_log.md)

## Citation

Ingraham CR et al., 2006. Abnormal skin, limb and craniofacial morphogenesis in mice deficient for interferon regulatory factor 6 (Irf6). Nat Genet. [PMID 17041601](https://pubmed.ncbi.nlm.nih.gov/17041601/) · [Reuse guidance](../../reuse_and_citation.md)

## Earlier matrix

<details>
<summary>Earlier archived matrix (kept for provenance only)</summary>

[Archived TSV](https://media.githubusercontent.com/media/ahmedmoustafa/gene-expression-datasets/main/datasets/irf6/irf6.tsv) · [Original checksums](../../provenance/archived_matrix_manifest.csv)

- **Shape:** 45,101 probe sets × 6 samples
- **Scale:** Linear intensity (inspect before transforming)

**Notes on the archived measurements.**

These are positive, processed array intensities, distinct from raw CEL files. The GEO sample records describe MAS 5.0 processing. Check distributions and justify a log2 transformation. The published paired analysis requires a pairing key that the column aliases alone do not provide.

</details>
