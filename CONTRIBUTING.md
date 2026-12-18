# Contributing a study or correction

For an issue, include the study ID, release, affected sample or feature ID, source link and a minimal example. Do not include personal identifiers or restricted data.

## Study requirements

1. Identify the original publication, accession or durable public source, organism, tissue, platform, assay and experimental unit. Document reuse terms and any limitations. Use only material you are entitled to share.
2. Preserve original measurements and sample keys under `datasets/<study_id>/`. Use lowercase letters, digits and underscores for the stable study ID. Track large archived TSV inputs using Git LFS. Keep source URLs, hashes and sample mappings under `provenance/`.
3. Specify the expression scale and every transformation. Justify exclusions independently of the result of a statistical test. Preserve missing values and ambiguous mappings. Record discrepancies and affected IDs in [the log](docs/audit_log.md).
4. Update the source checks, curation rules and `scripts/studies.json`. Follow the [table specification](curated/data_dictionary.md). Package the study with the shared exporter. Include a sample preview, the archive and its checksums. Keep previous release identifiers available.
5. Update the study page, collection index, machine-readable catalog, inventory and validation expectations together. Check that counts, scales and citations agree and that no absolute local paths or private materials are included.
6. Run the [reproduction checks](reproducibility.md) in a new directory. Include the commands, versions, results and remaining limitations in the pull request. Explain any changed measurements relative to the preceding revision.

The repository [license](LICENSE) applies to original contributions within the contributor’s rights. Preserve upstream conditions and notices. See [citation and reuse](reuse_and_citation.md).

## File names

Use lowercase snake case: letters, digits and underscores, with a period only before the extension. A name states what the file contains without relying on its directory, because a downloaded file loses its path. Examples are `hdac1_analysis.zip`, `supplied_checksums.sha256`, `qc_samples.tsv` and `cell_cycle_excluded_features.txt`. Use the study code, such as `cell_cycle`, and not an informal name, such as yeast.

Three groups of names are fixed by other systems and are exceptions:

- names that GitHub and citation tools recognize: `README.md`, `LICENSE`, `CHANGELOG.md`, `CONTRIBUTING.md`, `CITATION.cff` and `.zenodo.json`;
- the members of every archive (`expression.tsv.gz`, `analysis.tsv.gz`, `samples.tsv`, `features.tsv`, `study.tsv`, `units.tsv`, `metadata.json`, `provenance.json`, `README.md`, `checksums.sha256`), which are identical across studies so that one reader works for all of them;
- `REUSE.md` and `curated/DICTIONARY.md`, two one-line pointers that remain because the supplied archives of input revisions 2026-12-18.2 and 2026-12-18.3 link to them. Remove them when those archives are next revised.

R scripts keep the conventional `.R` extension.

## Release review

Keep the supplied and prepared editions separate. For each study, state a question, identify the unit of observation, describe preprocessing and record which published findings can be tested. Report conflicting evidence. Update both manifests, the quality reports, examples, version history and audit log as applicable. Run the [release checks](reproducibility.md#release-checks) and review the rendered catalog, notebook links and study pages. Archive digests are specific to one release.
