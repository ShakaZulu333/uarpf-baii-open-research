# v0.3 replacement and supersession plan

**Status:** prepared package verified locally; repository binary replacement is still pending.
**Date:** 2026-11-29

## Verified package

The reviewed draft ZIP contains 13 files: five PDFs, five editable ODT documents, the v0.3 collection README in Markdown and ODT, and a SHA-256 manifest covering the 12 collection documents. All 12 entries in `SHA256SUMS.txt` were independently checked against the extracted package and returned `OK`.

The package is a draft collection, not a published Zenodo version.

## Current active files on GitHub main

The current main-branch inventory includes these older binary files:

- `BAII_Expanded_Think_Tank_Research_Edition-1.pdf`
- `BAII_Expanded_Think_Tank_Research_Edition.docx`
- `BAII_Foundational_Research_Framework_v1.0-1.pdf`
- `BAII_Foundational_Research_Framework_v1.0.docx`
- `Open_Research_Index_UARPF_BAII_v0.1-1.pdf`
- `Open_Research_Index_UARPF_BAII_v0.1.docx`
- `UARPF_BAII_Open_Research_Framework_v1.0-6.pdf`
- `UARPF_BAII_Open_Research_Framework_v1.0.docx`
- `UARPF_Expanded_Think_Tank_Research_Edition-3.pdf`
- `UARPF_Expanded_Think_Tank_Research_Edition.docx`

These ten files are the old active binary set that must be superseded in the repository's current navigation once the corrected binaries are uploaded. The reviewed package supplies corresponding PDF and ODT editions, not DOCX editions. Do not silently relabel ODT files as DOCX.

## Replacement policy

1. Add the ten corrected PDF/ODT files under a clearly named v0.3 collection directory.
2. Update the repository README and index/navigation to point to the v0.3 files as current.
3. Remove the old binary set from active top-level navigation/current distribution only after the replacements are uploaded and verified. Preserve the old files in a clearly marked historical archive or retain them in the historical v0.2 release snapshot.
4. Keep the old v0.2 Zenodo record and GitHub release intact. Do not delete or rewrite historical records.
5. State clearly that prior CC BY 4.0 permissions remain in force for copies previously distributed under that license; the revised current edition is CC BY-SA 4.0. Do not claim retroactive revocation.
6. Recompute and verify the repository-side hashes after upload. The ZIP's current manifest covers the 12 files inside the package, not the ZIP itself.

## Current limitation

The available GitHub integration supports repository text-file operations and Git object creation, but no direct binary upload from the prepared local ZIP is available in this workflow. Therefore the ten corrected binary files have not been committed to this branch, and the main branch has not been changed. This plan is deliberately explicit so the draft pull request cannot be mistaken for a completed replacement.

## Preservation and authorization

No Zenodo record, published release, or main-branch binary has been changed or deleted. The v0.3 branch and pull request are staging/review artifacts only. Do not merge the pull request until the ten corrected binary files are present and verified.
