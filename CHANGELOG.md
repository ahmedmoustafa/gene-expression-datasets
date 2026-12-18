# Change history

## v1.0.0 · 18 December 2026

First versioned collection of 12 studies and 481 profiles. Each study has a [supplied archive](curated/README.md) and a [prepared analysis archive](analysis/README.md). Existing filenames and supplied measurements remain unchanged. Separate archives let users choose the scale without overwriting earlier inputs.

- Added study questions, a six-profile worked example, paired R and Python notebooks and a teaching guide.
- Added [biological comparisons](validation/README.md), sample influence and covariate sensitivity results. Agreement varies by study and by endpoint.
- Added validation on GitHub Actions, archive digests, release citation metadata and reproducible build instructions.
- Retained the medulloblastoma correction. If you downloaded it before input revision 2026-12-18.3, replace the archive. Earlier labels incorrectly described the deposited natural logarithm as log₂.

## Earlier input revisions

| Revision | Scope |
|---|---|
| 2026-12-18.3 | GSE37418 scale metadata and log-base conversion, plus normalization evidence and profile diagnostics |
| 2026-12-18.2 | Portable ZIP archives, full-precision tables and matching sample and feature records |
| 2026-12-18.1 | R object schema for compatibility with earlier users |

[Decision log](AUDIT-LOG.md) · [Source comparison](provenance/README.md)
