# Yeast cell cycle

**When does a selected transcript reach its highest observed value?**

[Analysis ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/cell_cycle-analysis.zip) · [Supplied ZIP](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/curated/cell_cycle.zip) · [Notebooks](../../notebooks/README.md) · [All studies](../../README.md#study-catalog)

Study code `cell_cycle` · Analysis units **signed log ratio** · [Scale and file definitions](../../curated/DICTIONARY.md)

Elutriation series with one profile every 30 minutes from 0 through 6.5 hours. No within-time replication is available.

| Attribute | Curated release 2026-12-18.2 |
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

[Sample distributions, PCA and review flags](../../qc/README.md#cell_cycle) · [Evidence and analysis units](../../qc/normalization.tsv)

## Curation and interpretation

Retained complete trajectories with unique GPL59 ORF mappings to the archive. Used deposited values for ten discordances. Excluded 1,176 archived rows without a complete one-to-one correspondence.

Feature IDs are ORFs. Names come from GPL59. 1,880 rows lack a symbol and 0 rows contain multiple annotated assignments.

[Sample table](../../curated/cell_cycle.samples.csv) · [Source mapping](../../provenance/README.md) · [Processing log](../../AUDIT-LOG.md) · [Discordances](../../curated/yeast-comparison.csv) · [Excluded ORFs](../../curated/yeast-excluded.txt)

## Citation

Spellman PT et al., 1998. Comprehensive identification of cell cycle-regulated genes of the yeast Saccharomyces cerevisiae by microarray hybridization. Mol Biol Cell. [PMID 9843569](https://pubmed.ncbi.nlm.nih.gov/9843569/) · [Reuse guidance](../../REUSE.md)

## Earlier matrix

[Archived TSV](https://media.githubusercontent.com/media/ahmedmoustafa/gene-expression-datasets/main/datasets/cell_cycle/cell_cycle.tsv) · [Original checksums](../../matrix-manifest.csv)

- **Shape:** 6,006 genes × 14 time points
- **Scale:** Signed log-ratios

### Archived measurements

There is one observation per time label. Preserve the order and analyze trajectories descriptively. Adjacent columns cannot serve as independent replicates.
