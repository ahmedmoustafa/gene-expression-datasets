# IRF6 analysis notebooks

[R notebook](irf6_analysis_r.ipynb) · [Python notebook](irf6_analysis_python.ipynb) · [First study](../first_study.md) · [Worked example](../worked_examples.md)

Each notebook is one complete gene expression analysis. It takes the Irf6 knockout study from the data files to a biological conclusion: scale check, sample clustering and PCA, a test for every probe set, multiple testing, a volcano plot, a candidate list, a heatmap, gene families and a comparison with the original paper.

The two notebooks follow the same steps, use the same text and give the same numbers. Choose the language you work in. They cover this one study and contain no code for other designs.

| Notebook | Needs |
|---|---|
| [R](irf6_analysis_r.ipynb) | Base R with an IRkernel notebook kernel |
| [Python](irf6_analysis_python.ipynb) | pandas, NumPy, SciPy, Matplotlib and seaborn |

The saved outputs can be read on GitHub without running anything.

## Run a notebook

1. Download the notebook and [irf6_analysis.zip](https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/analysis/irf6_analysis.zip) into the same folder. Keep the name of the ZIP.
2. Open the notebook in Jupyter, select the matching kernel and run the cells from the top.

For Python, install the libraries with `python -m pip install jupyterlab pandas numpy scipy matplotlib seaborn`.

For R, start R, install IRkernel with `install.packages("IRkernel")` and register it with `IRkernel::installspec(user = TRUE)`. Then restart Jupyter and select R.

To show line numbers in the code cells, use View, Show Line Numbers in JupyterLab. GitHub does not show line numbers in notebooks.

If the ZIP cannot be found, check the working directory with `getwd()` in R or `Path.cwd()` in Python. The notebooks do not download or upload data.
