# v0.3 replacement and supersession plan

**Status:** v0.3 review package merged into `main` under `collection-v0.3-draft/`; active-file replacement and Zenodo publication remain pending.
**Last status update:** 30 November 2026
**Last updated:** 30 November 2026

## Staged package

The `collection-v0.3-draft/` directory now exists on `main` following merge of PR #1 and contains:

- Five revised PDFs.
- Five corresponding editable ODT documents.
- The v0.3 collection README in Markdown and ODT.
- `SHA256SUMS.txt`, covering the 12 collection documents.
- This replacement and supersession plan.

The user downloaded and extracted the staging package on Fedora. The local `sha256sum -c SHA256SUMS.txt` check returned **12/12 OK** after the Markdown README checksum was corrected. The corrected manifest was committed to the staging branch and independently fetched from GitHub; its contents match the verified local manifest.

The package is a draft collection, not a published Zenodo version. The GitHub `collection-v0.3-draft/` directory is a review location, not yet the repository's active/current distribution. PR #1 was merged into `main` on 30 November 2026 (merge commit `195f829b0d539f0bd096ac3e27e13eadd5d8c4f5`). The merge added the draft package and README navigation; it did not replace the old root-level PDFs/DOCXs, publish a release, or modify Zenodo.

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

These ten older files remain in the main branch. The corrected PDF/ODT files are now committed on `main` inside `collection-v0.3-draft/`; the README links to them as a draft. They have **not** replaced the older root-level files as the active/current distribution. The reviewed package supplies ODT editions, not DOCX editions. Do not silently relabel ODT files as DOCX.

## Replacement policy and remaining work

1. Review the staged documents and confirm the PDF/ODT pairs and license notices are acceptable.
2. Prepare a deliberate update to the repository README and index/navigation so the v0.3 files are clearly identified as the proposed current edition.
3. Only after review and explicit approval, update the main branch's active distribution/navigation and clearly mark older files as superseded or move them into a historical archive. Preserve provenance and links.
4. Preserve the old v0.2 Zenodo record and GitHub release. Do not delete or rewrite historical records.
5. State clearly that prior CC BY 4.0 permissions remain in force for copies previously distributed under that license; the revised current edition is CC BY-SA 4.0. Do not claim retroactive revocation.
6. Recompute and verify hashes for the final repository distribution after any approved changes. The current manifest covers the 12 collection documents, not the ZIP itself.
7. Only after repository review and approval, prepare a Zenodo new-version deposit. Do not publish it or claim a version-specific DOI until the user explicitly approves publication and Zenodo registers the version DOI.

## Current status and limitations

- The ten corrected binary files are present on the staging branch in `collection-v0.3-draft/`.
- The corrected manifest is committed to staging and its GitHub copy has been checked.
- Local verification returned 12/12 OK.
- Main-branch files and top-level README remain unchanged; therefore the repository-wide replacement and licensing conversion are not complete.
- No Zenodo record or published GitHub release has been changed.
- The draft pull request remains open and unmerged.

## Preservation and authorization

The v0.3 branch and pull request are staging/review artifacts only. Historical v0.2 records and files must remain available as historical material. Do not merge the pull request, delete or relocate historical files, change main-branch distribution, or publish a Zenodo version without the user's explicit approval.
