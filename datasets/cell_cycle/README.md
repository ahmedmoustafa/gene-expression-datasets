# Yeast cell cycle

**When does a selected transcript reach its highest observed value?**

[Analysis ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/cell_cycle_analysis.zip) · [Supplied ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/cell_cycle.zip) · [Notebooks](../../notebooks/README.md) · [All studies](../../README.md#study-catalog)

> [!IMPORTANT]
> **Two editions, same IDs.** The Analysis archive (`cell_cycle_analysis.zip`) is ready for the [notebooks](../../notebooks/README.md) and the worked examples. The Supplied archive (`cell_cycle.zip`) keeps the deposited scale. If a course or another notebook asks for the study ZIP by its code, download the Supplied archive.

Study code `cell_cycle` · Analysis units **signed log ratio** · [Scale and file definitions](../../curated/data_dictionary.md)

Elutriation series with one profile every 30 minutes from 0 through 6.5 hours. No within-time replication is available.

## About the study

Spellman and colleagues synchronized yeast cultures so that the cells passed through the cell cycle together, and then sampled the culture at regular intervals. This archive contains the elutriation series: 14 samples taken every 30 minutes. Each value is a log₂ ratio between the sample and a reference measured on the same two-color array, so zero means equal to the reference and negative values mean lower.

## Start here

| Starter feature | Comparison | Analysis units |
|---|---|---|
| `YPR119W` (CLB2) | values in time order (there are no groups) | signed log ratio |

**Predict.** CLB2 encodes a mitotic cyclin. Should its values change smoothly over time or jump between neighboring time points?

<details>
<summary>Check what the data show</summary>

CLB2 rises from −2.49 at hour 0 to 1.12 at hour 5 and then declines. Neighboring time points support each other. The [time series example](../../worked_examples.md#2-time-series-what-can-one-peak-tell-you) contrasts this pattern with a single-point artifact.

</details>

Both notebooks open with this feature when you enter the study code `cell_cycle`.

## Study record

| Attribute | Supplied edition, input revision 2026-12-18.2 |
|---|---|
| Organism | Saccharomyces cerevisiae |
| Tissue | Whole-cell yeast culture |
| Source | [GSE24](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE24) |
| Platform | [GPL59](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL59) |
| Expression | 4,830 features × 14 profiles |
| Groups | elutriation (14) |
| Scale | signed log ratio |

## Normalization

Normalized two-channel ratio (documented). The sample definition gives a log₂ ratio of normalized channels. Retain negative values and time order. A wide distribution at the first time point may reflect cell-cycle phase. There is only one series, so dropping a time point changes the trajectory.

[Sample distributions, PCA and review flags](../../qc/README.md#cell_cycle) · [Evidence and analysis units](../../qc/qc_normalization.tsv)

## Curation and interpretation

We retained complete trajectories with unique GPL59 ORF mappings to the archive. We used deposited values for ten discordances. We excluded 1,176 archived rows without a complete one-to-one correspondence.

Feature IDs are ORFs. Names come from GPL59. 1,88Every row has a symbol, and no row carries multiple assignments.

[Sample table](../../curated/cell_cycle_samples.csv) · [Source mapping](../../provenance/README.md) · [Processing log](../../docs/audit_log.md) · [Discordances](../../curated/cell_cycle_source_comparison.csv) · [We excluded ORFs](../../curated/cell_cycle_excluded_features.txt)

## Citation

Spellman PT et al., 1998. Comprehensive identification of cell cycle-regulated genes of the yeast Saccharomyces cerevisiae by microarray hybridization. Mol Biol Cell. [PMID 9843569](https://pubmed.ncbi.nlm.nih.gov/9843569/) · [Reuse guidance](../../reuse_and_citation.md)

## Earlier matrix

<details>
<summary>Earlier archived matrix (kept for provenance only)</summary>

[Archived TSV](https://media.githubusercontent.com/media/ahmedmoustafa/gene-expression-datasets/main/datasets/cell_cycle/cell_cycle.tsv) · [Original checksums](../../provenance/archived_matrix_manifest.csv)

- **Shape:** 6,006 genes × 14 time points
- **Scale:** Signed log-ratios

**Notes on the archived measurements.**

There is one observation per time label. Preserve the order and analyze trajectories descriptively. Adjacent columns cannot serve as independent replicates.

</details>
