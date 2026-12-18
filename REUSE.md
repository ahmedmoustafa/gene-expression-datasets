# Citation and reuse

Cite the original article and the specific data source for each study. Record the processing release, commit and archive SHA-256 digest so another analyst can retrieve the same files. The [catalog](curated/catalog.json) includes these study identifiers and publication links. The commit can be copied from GitHub’s commit history.

For example, a methods section might describe the diet data as follows.

> We analyzed mouse liver expression from Somel et al. (2008), GEO GSE6297, using the primates_diet archive from Ahmed Moustafa’s Curated Gene Expression Datasets, release 2026-12-18.2. We used the deposited log₂ RMA values after exclusion of array controls.

Add the commit and digest to the analysis record, together with any subsequent filtering or modeling.

## Scope of the repository license

The repository carries a [CC0 1.0 dedication](LICENSE) for rights held by the contributors. It does not grant rights held by others. Consult the [CC0 summary](https://creativecommons.org/publicdomain/zero/1.0/).

- For GEO studies, see the [NCBI policy on molecular data](https://www.ncbi.nlm.nih.gov/home/about/policies/) and the linked deposit. Check any conditions asserted by the original submitters.
- For acute leukemia, the source is [golubEsets 1.56.0](https://bioconductor.org/packages/3.24/data/experiment/html/golubEsets.html), which lists LGPL. Cite [Golub et al.](https://pubmed.ncbi.nlm.nih.gov/10521349/) and [the package](https://doi.org/10.18129/B9.bioc.golubEsets). Retain applicable notices when redistributing source materials.
- Publications and other third-party materials have their own terms. A link or an archived copy does not confer permission to redistribute an article or figure.

The profiles are suitable for research and method evaluation. They do not constitute clinical validation. Avoid attempts to identify participants.
