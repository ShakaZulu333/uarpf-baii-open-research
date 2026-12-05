# v0.3 replacement and supersession record

**Historical status note (30 November 2026):** Superseded v0.2 files were removed from the current `main` branch. The status and remaining-work statements in this plan describe the repository's understanding at that time and are superseded by the correction below.
**Current status (2 December 2026):** The UARPF and BAII publications, including Collection v0.3, are final research publications intended for public access. Certain earlier Zenodo records were placed in a restricted-access category because of a copyright and licensing mistake in early documents. Those access restrictions do not mean the publications are drafts or await review or approval. The `collection-v0.3-draft/` path is a legacy directory name, not a statement of publication status.
**Last status update:** 2 December 2026

## v0.3 package

The `collection-v0.3-draft/` directory on `main` contains:

- Five revised PDFs and five corresponding editable ODT documents.
- The v0.3 collection README in Markdown and ODT.
- `SHA256SUMS.txt`, covering the 12 collection files.
- This replacement and supersession record.

The user downloaded and extracted the staging package on Fedora. The local `sha256sum -c SHA256SUMS.txt` check returned **12/12 OK** after the Markdown README checksum was corrected. The corrected manifest was committed and independently fetched from GitHub. This verifies the local package against its manifest; it is not a binary-byte-for-byte comparison of every GitHub object.

PR #1 was merged into `main` on 30 November 2026 (merge commit `195f829b0d539f0bd096ac3e27e13eadd5d8c4f5`). The GitHub package and Zenodo record 24660166 are the preserved publication record for Collection Version 0.3. **The earlier sentence in this section describing the Zenodo deposit as not approved and awaiting final ODT review was an outdated status statement and is superseded by the contributor's 2 December 2026 clarification below: Collection v0.3 is a final research publication.**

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

## Remaining work (historical plan; superseded 2 December 2026)

The four-step review-and-republication sequence below records the plan that was in effect when this document was first written. It is retained as historical process documentation, not as a current requirement. The contributor has clarified that all UARPF and BAII publications are final and intended for public access; no ODT-by-ODT review or further approval is outstanding as a condition of publication finality. The licensing-related access restrictions on certain earlier Zenodo records must not be confused with unfinished publication status.

Any future repository or Zenodo changes should be made only when separately requested and authorized by the contributor.

## Scope and limitations

This repository cleanup is not legal advice and does not guarantee removal of historic copies from all locations. The repository's Git history was deliberately preserved for provenance. No Zenodo record, metadata, file, historical GitHub release, or prior permission was modified by this repository update.


## Current publication-status correction (2 December 2026)

The contributor clarified that all UARPF and BAII publications are final research publications intended for public access. Certain earlier Zenodo records were placed in a restricted-access category because of a copyright and licensing mistake identified in early documents. The restrictions concern distribution and licensing, not document completion or publication approval.

Earlier statements in this plan describing Collection v0.3 as premature, unapproved, or awaiting ODT review are superseded. The contributor's position is that the publications are final. The project's intended public-access direction and each record's actual displayed Zenodo access status should be reported separately and accurately.

The CC BY 4.0 permissions already granted for copies distributed under that license remain valid. Applicable later editions identify CC BY-SA 4.0 where shown in their individual records. No historical Zenodo record, file, version, or license is changed by this documentation correction.
