# Analysis matrices

[Worked example](../irf6_worked_example.md) · [Notebooks](../notebooks/README.md) · [Source tables](../curated/README.md) · [SHA-256](analysis_checksums.sha256) · [Machine-readable index](analysis_index.tsv)

Download one ZIP. The notebooks read the IRF6 archive. For other software, extract the ZIP and read `analysis.tsv.gz` as a gzip-compressed, tab-separated text file. Preserve IDs as text. The first column identifies features. The remaining columns follow the IDs in `samples.tsv`. The rows follow `features.tsv`.

> [!IMPORTANT]
> The analysis rule has already been applied. Read `units.tsv` before interpreting effects. Use the supplied edition if you want to change the transformation. Never combine these studies as if they shared the same measurement system.

| Study | Preparation | Analysis units | ZIP size |
|---|---|---|---:|
| [African ape fibroblasts](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/african_apes_analysis.zip) | log2(x) | log2 intensity | 1.3 MB |
| [BRCA1 and BRCA2 carrier status](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/breast_cancer_analysis.zip) | unchanged | log2 | 3.4 MB |
| [Yeast cell cycle](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/cell_cycle_analysis.zip) | unchanged | signed log ratio | 0.2 MB |
| [Hippocampal aging](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/cognitive_aging_analysis.zip) | log2(x + 1) | log2(intensity + 1) | 4.3 MB |
| [COVID-19 and intensive care](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/covid19_analysis.zip) | unchanged | log2(TPM + 1) | 9.2 MB |
| [HDAC1 knockout in embryonic stem cells](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/hdac1_analysis.zip) | log2(x) | log2 intensity | 0.6 MB |
| [Huntington’s disease in blood](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/huntingtons_analysis.zip) | unchanged | log2 | 10.1 MB |
| [Irf6 knockout in embryonic skin](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/irf6_analysis.zip) | log2(x) | log2 intensity | 2.3 MB |
| [Acute leukemia](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/leukemia_analysis.zip) | unchanged | within-array z score | 1.5 MB |
| [Medulloblastoma subgroups](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/medulloblastoma_analysis.zip) | x / ln(2) | log2(signal + 20) | 23.9 MB |
| [Parkinson’s disease in blood](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/parkinsons_analysis.zip) | unchanged | log2 | 7.4 MB |
| [Diet and liver expression](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/primates_diet_analysis.zip) | unchanged | log2 RMA | 9.0 MB |

The seven unchanged matrices preserve the supplied expression file bytes. Five transformed matrices use 13 decimal places. The [verification script](../scripts/check_release.py) checks every value within 1e-13 and runs both IRF6 notebooks. The units table identifies the input digest and release. The JSON record includes the original citation and normalization evidence. Each ZIP contains a checksum list for its six payload files.

[Checks for the worked study](../validation/README.md) · [How to rebuild](../reproducibility.md#release-checks)
