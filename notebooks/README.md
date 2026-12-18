# IRF6 analysis notebook

[Notebook](irf6_analysis.ipynb) · [First study](../first_study.md) · [Worked example](../worked_examples.md)

The [notebook](irf6_analysis.ipynb) is one complete gene expression analysis in R. It takes the Irf6 knockout study from the data files to a biological conclusion: scale check, sample clustering and PCA, a test for every probe set, multiple testing, a volcano plot, a heatmap, gene families and a comparison with the original paper. It uses base R only and covers this one study.

The saved outputs can be read on GitHub without running anything.

## Run it

1. Download the notebook and [irf6_analysis.zip](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/irf6_analysis.zip) into the same folder. Keep the name of the ZIP.
2. Open the notebook in Jupyter with an R kernel and run the cells from the top.

To add R to Jupyter, start R, install IRkernel with `install.packages("IRkernel")` and register it with `IRkernel::installspec(user = TRUE)`. Then restart Jupyter and select R.

If the ZIP cannot be found, check the working directory with `getwd()`. The notebook does not download or upload data.
