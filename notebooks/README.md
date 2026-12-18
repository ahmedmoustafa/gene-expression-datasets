# Explore a study

[Python notebook](explore_python.ipynb) · [R notebook](explore_r.ipynb) · [Analysis downloads](../analysis/README.md)

Download the notebook and one ZIP ending in `_analysis.zip` to the same directory. Leave the ZIP compressed. Open the notebook in Jupyter, select the matching kernel, set the study code in the first code cell and run all cells. Each study opens with a starter feature and a comparison taken from its study record. For example, keep `hdac1` for the six stem cell profiles of the [first study](../first_study.md), or use `primates_diet` for the [batch example](../worked_examples.md). The notebook does not download or upload data.

Python uses pandas, NumPy and Matplotlib. R uses base R with an IRkernel notebook kernel. Both notebooks check that the identifiers agree, compare the sample distributions, plot a sample PCA and show every value of one feature by group. The saved outputs show the default study, so the results can be read on GitHub without running anything. The [study checks](../validation/README.md) describe inferential models and their limitations. For analyses requiring a different offset or transformation, start from the [supplied values](../curated/README.md).

## Set up a local environment

If Jupyter is already installed, select a Python environment with the three libraries above or an R environment with IRkernel. To create a separate Python environment on macOS or Linux, run these commands in a terminal in the folder containing the notebook.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install jupyterlab numpy pandas matplotlib
jupyter lab
```

On Windows, use `py -m venv .venv` and activate it with `.venv\Scripts\Activate.ps1` in PowerShell. To add R to Jupyter, start R in the activated environment, install IRkernel with `install.packages("IRkernel")` and register it with `IRkernel::installspec(user = TRUE)`. Restart Jupyter and select R. The [worked example](../first_study.md) needs no installation.

If a file cannot be found, check the working directory with `getwd()` in R or `Path.cwd()` in Python. Preserve the original filename and the `_analysis.zip` suffix. A supplied ZIP has a different internal layout.
