# Irf6 knockout in embryonic skin

**Do skin differentiation markers change together after the knockout?**

[Analysis ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/irf6-analysis.zip) · [Supplied ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/irf6.zip) · [Notebooks](../../notebooks/README.md) · [All studies](../../README.md#study-catalog)

Study code `irf6` · Analysis units **log2 intensity** · [Scale and file definitions](../../curated/DICTIONARY.md)

Skin from three knockout and three wild-type embryos was sampled at embryonic day 17.5. A verified pairing key is unavailable.

| Attribute | Curated release 2026-12-18.2 |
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

[Sample distributions, PCA and review flags](../../qc/README.md#irf6) · [Evidence and analysis units](../../qc/normalization.tsv)

## Curation and interpretation

Retained all six GEO profiles on the MAS 5.0 intensity scale. Preserved sample order without inferring pairs. Removed 64 AFFX control probes to separate assay controls from biological features.

Feature IDs are probe sets. The GEO platform annotation preserves multiple assignments separated by ///. Retain the probe ID when a symbol is ambiguous or missing. 5,190 rows lack a symbol and 1,196 rows contain multiple annotated assignments.

[Sample table](../../curated/irf6.samples.csv) · [Source mapping](../../provenance/README.md) · [Processing log](../../AUDIT-LOG.md)

## Citation

Ingraham CR et al., 2006. Abnormal skin, limb and craniofacial morphogenesis in mice deficient for interferon regulatory factor 6 (Irf6). Nat Genet. [PMID 17041601](https://pubmed.ncbi.nlm.nih.gov/17041601/) · [Reuse guidance](../../REUSE.md)

## Earlier matrix

[Archived TSV](https://media.githubusercontent.com/media/ahmedmoustafa/gene-expression-datasets/main/datasets/irf6/irf6.tsv) · [Original checksums](../../matrix-manifest.csv)

- **Shape:** 45,101 probe sets × 6 samples
- **Scale:** Linear intensity (inspect before transforming)

### Archived measurements

These are positive, processed array intensities, distinct from raw CEL files. The GEO sample records describe MAS 5.0 processing. Check distributions and justify a log2 transformation. The published paired analysis requires a pairing key that the column aliases alone do not provide.
