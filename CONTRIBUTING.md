# Contributing a study or correction

For an issue, include the study ID, release, affected sample or feature ID, source link and a minimal example. Do not include personal identifiers or restricted data.

## Study requirements

1. Identify the original publication, accession or durable public source, organism, tissue, platform, assay and experimental unit. Document reuse terms and any limitations. Use only material you are entitled to share.
2. Preserve original measurements and sample keys under `datasets/<study_id>/`. Use lowercase letters, digits and underscores for the stable study ID. Track large archived TSV inputs using Git LFS. Keep source URLs, hashes and sample mappings under `provenance/`.
3. Specify the expression scale and every transformation. Justify exclusions independently of the result of a statistical test. Preserve missing values and ambiguous mappings. Record discrepancies and affected IDs in [the log](AUDIT-LOG.md).
4. Update the source checks, curation rules and `scripts/studies.json`. Follow the [table specification](curated/DICTIONARY.md). Package the study with the shared exporter. Include a sample preview, the archive and its checksums. Keep previous release identifiers available.
5. Update the study page, collection index, machine-readable catalog, inventory and validation expectations together. Check that counts, scales and citations agree and that no absolute local paths or private materials are included.
6. Run the [reproduction checks](REPRODUCIBILITY.md) in a new directory. Include the commands, versions, results and remaining limitations in the pull request. Explain any changed measurements relative to the preceding revision.

The repository [license](LICENSE) applies to original contributions within the contributor’s rights. Preserve upstream conditions and notices. See [citation and reuse](REUSE.md).
