# v0.3 replacement and supersession record

**Status:** Superseded v0.2 files removed from the current `main` branch. Zenodo Collection v0.3 (record 24660166) was published on 29 November 2026 before final review; the publication preceded completion of final review and explicit approval. The record is not an approved final edition. The GitHub v0.3 package remains a review/correction package.
**Last status update:** 30 November 2026

## v0.3 package

The `collection-v0.3-draft/` directory on `main` contains:

- Five revised PDFs and five corresponding editable ODT documents.
- The v0.3 collection README in Markdown and ODT.
- `SHA256SUMS.txt`, covering the 12 collection files.
- This replacement and supersession record.

The user downloaded and extracted the staging package on Fedora. The local `sha256sum -c SHA256SUMS.txt` check returned **12/12 OK** after the Markdown README checksum was corrected. The corrected manifest was committed and independently fetched from GitHub. This verifies the local package against its manifest; it is not a binary-byte-for-byte comparison of every GitHub object.

PR #1 was merged into `main` on 30 November 2026 (merge commit `195f829b0d539f0bd096ac3e27e13eadd5d8c4f5`). The GitHub package remains under review. Separately, Zenodo record 24660166 was published on 29 November 2026 before final review was complete; the originating contributor later confirmed that publication was accidental. Therefore, the record is published but not approved as the final collection.

## Active distribution cleanup completed

On 30 November 2026, the following ten superseded root-level v0.2 PDF/DOCX files were deleted from the current `main` tree:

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

The old root-level collection README and checksum manifest were also removed from the current tree because they described the superseded downloadable file set. The root README was rewritten to direct readers to the v0.3 review package and to explain the historical licensing distinction.

This cleanup removes those files from the current branch's ordinary file listing and current download paths. It does **not** erase earlier Git commits, GitHub release assets, forks, caches, the published Zenodo v0.2 record, or copies already downloaded. No Git history rewrite was performed.

## Licensing distinction

- The revised v0.3 draft documents are designated CC BY-SA 4.0, subject to third-party rights and their individual notices.
- Version 0.2 was originally distributed under CC BY 4.0. Permissions already granted for those copies remain valid and are not revoked or retroactively altered.
- The historical v0.2 Zenodo record and GitHub release are preserved as archival records. Their existence does not make the old root-level documents part of the current main-branch distribution.
- The repository's current `LICENSE` notice explains the general current license and historical exception. It does not purport to relicense copies already distributed under CC BY 4.0.

## Remaining work

1. Complete final content and licensing review of the v0.3 PDFs/ODTs, including third-party rights; reconcile the 13 Zenodo-deposited files against the 12 files in the GitHub SHA-256 manifest; synchronize the collection README ODT with its corrected Markdown counterpart; regenerate the manifest; and compare the GitHub review package with the Zenodo deposit.
2. Record all required corrections and obtain the originating contributor's explicit approval of the corrected edition.
3. Only after approval, create a **new Zenodo version from record 24660166** and deposit the corrected files. The existing published version must remain a historical record; do not imply its files were silently replaced.
4. After the corrected version is published, update the repository status and links to identify the approved edition and its new version DOI.

## Scope and limitations

This repository cleanup is not legal advice and does not guarantee removal of historic copies from all locations. The repository's Git history was deliberately preserved for provenance. No Zenodo record, metadata, file, historical GitHub release, or prior permission was modified by this repository update.
