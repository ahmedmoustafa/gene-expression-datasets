# Citation and reuse

Cite the original article and the specific data source for each study. Record the collection version, the edition, the commit and the SHA-256 digest of the archive so another analyst can retrieve the same files. The [catalog](curated/supplied_catalog.json) includes these study identifiers and publication links. The commit can be copied from GitHub’s commit history.

For example, a methods section might describe the diet data as follows.

> We analyzed mouse liver expression from Somel et al. (2008), GEO GSE6297, using the supplied primates_diet archive (input revision 2026-12-18.2) from Curated Gene Expression Datasets, version 1.1.2 (Moustafa, 2026). We used the deposited log₂ RMA values after exclusion of array controls.

Add the commit and digest to the analysis record, together with any subsequent filtering or modeling.

## Versions

Record the collection version and input revision. Collection v1.1.2 reuses every v1.1.0 ZIP unchanged. The Analysis build label therefore remains v1.1.0. The **collection version** (v1.1.2) covers the repository as a whole: documents, notebooks, scripts and the analysis archives. The **input revision** (2026-12-18.2, or 2026-12-18.3 for medulloblastoma) identifies the measurements in a supplied archive and appears in its `study.tsv`. The supplied archives did not change between v1.0.0 and v1.1.0. The analysis archives were rebuilt for v1.0.1 under new file names and again for v1.1.0 with shorter notes, each time with the same values.

## Scope of the repository license

The repository carries a [CC0 1.0 dedication](LICENSE) for rights held by the contributors. It does not grant rights held by others. Consult the [CC0 summary](https://creativecommons.org/publicdomain/zero/1.0/).

- For GEO studies, see the [NCBI policy on molecular data](https://www.ncbi.nlm.nih.gov/home/about/policies/) and the linked deposit. Check any conditions asserted by the original submitters.
- For acute leukemia, the source is [golubEsets 1.56.0](https://bioconductor.org/packages/3.24/data/experiment/html/golubEsets.html), which lists LGPL. Cite [Golub et al.](https://pubmed.ncbi.nlm.nih.gov/10521349/) and [the package](https://doi.org/10.18129/B9.bioc.golubEsets). Retain applicable notices when redistributing source materials.
- Publications and other third-party materials have their own terms. A link or an archived copy does not confer permission to redistribute an article or figure.

The profiles are suitable for research and method evaluation. They do not constitute clinical validation. Avoid attempts to identify participants.

## Collection v1.1.2

Suggested citation for the collection: Moustafa A. Curated Gene Expression Datasets. Version 1.1.2. 2026. [Repository](https://github.com/ahmedmoustafa/gene-expression-datasets). Add the specific study record, archive edition, digest and original paper. The [citation file](CITATION.cff) identifies the collection. No DOI is asserted.

### Source and rights review

The [study inventory](curated/supplied_catalog.json) gives the article, source URL and attribution for each archive. The eleven GEO series were checked against the NCBI policy and the cached series metadata. The series headers contained no explicit reuse restriction identified by the review. This check cannot resolve all third-party rights. Preserve the paper and accession references, and review any conditions at the linked records for the intended reuse. Do not redistribute publication figures as part of the collection. The repository does not contain copies of the articles. Twelve publisher PDF files that earlier revisions stored under `datasets/` were removed in v1.0.1, and each study record links to the article instead.

For leukemia, the [recorded source archive](provenance/curation_inputs.csv) identifies Todd Golub as the package author and lists LGPL in DESCRIPTION. The package describes uncertainty about the provenance of some covariates. Only the training expression values, identifiers and diagnostic groups needed for the analysis were selected. No additional clinical covariates were inferred. See the [Bioconductor record](https://bioconductor.org/packages/release/data/experiment/html/golubEsets.html) and the [GNU license texts](https://www.gnu.org/licenses/). The package license and the rights in an underlying deposit are distinct.

The Zenodo record template describes the collection as a dataset. Before registration, check that the deposited files include the intended data, including any Git LFS objects, and that the license description preserves upstream terms. Cite a DOI only after a public record has been verified.
