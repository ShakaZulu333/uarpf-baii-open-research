# UARPF/BAII Collection v0.3 — Review and Change Log

**Review date:** 29 November 2026  
**Status:** Review/change-log record. Its original draft-status statements are historical and are superseded by the dated publication-status correction appended below.  
**Scope:** Cross-document consistency, attribution, publication-history references, PDF/ODT correspondence, and file integrity.

## Summary

The supplied 12-file collection inventory was complete after the final UARPF/BAII joint-framework ODT arrived. The original supplied SHA-256 manifest matched all 12 supplied files. No duplicate file contents were detected in the supplied inventory.

A corrected staging copy was prepared. It contains 12 manifest-listed collection files and a refreshed SHA-256 manifest. No source upload was overwritten or deleted.

## Corrections made

1. **Zenodo publication-history label:** Corrected the README description of https://zenodo.org/records/24637837. It is identified as the published UARPF/BAII Collection Version 0.2, not an earlier Open Research Index Version 0.1. The URL itself was preserved.
2. **README revision identity:** Advanced the revised README filename and revision label to v0.3 so the corrected README is not confused with the previously supplied v0.2 draft.
3. **Philosophical reference in the Index:** Replaced an unattributed general statement about technology not being neutral with the specific reference already documented elsewhere in the collection: “The Philosophy of Liberty,” by Kerry Pearson (Lux Lucre), based on the epilogue of Ken Schoolland’s *The Adventures of Jonathan Gullible*. Added the supplied video reference. It is explicitly described as philosophical context, not scientific evidence or original project authorship.
4. **Attribution consistency:** Standardized the originating-human-contributor identification in the two expanded think-tank editions to M.K.E. (ShakaZulu333), consistent with the foundational documents and Index. The AI contribution remains identified as research, analysis, and drafting assistance/collaboration by ChatGPT (GPT-6).
5. **PDF/ODT synchronization:** Regenerated the affected PDF counterparts from their corrected editable ODT sources. Text extraction comparison of the revised Index and both revised expanded editions showed close correspondence (approximately 99.7–99.8% normalized text similarity); remaining differences are consistent with PDF layout/extraction rather than substantive divergence.
6. **File naming:** Removed upload-collision suffixes such as (3) from the staged filenames where appropriate, without deleting or altering the original uploads.
7. **Checksums:** Recomputed the SHA-256 manifest for the 12 staged collection files.

## Verification results

- 12 of 12 collection files present in the staged package.
- 12 of 12 SHA-256 hashes match the refreshed manifest.
- No duplicate SHA-256 values among the 12 collection files.
- All staged PDFs passed text extraction.
- No Zenodo records, versions, metadata, or files were modified.
- No published GitHub release or repository history was deleted or rewritten.

## Important publication distinction

The staged files are a **revised Collection Version 0.3 draft**. They are not a new Zenodo publication and have no version-specific DOI yet. The existing Zenodo Version 0.2 record remains the published archival edition. The concept DOI remains the continuing collection identifier.

The current GitHub repository still contains its previously published/repository distribution. The staged binary files have not yet been uploaded to GitHub. Repository text should not claim the v0.3 binary conversion is complete until the corrected PDFs and ODTs are actually committed and verified there.

## Review limitations and items for later work

- This was an editorial, consistency, provenance, and integrity review—not independent scientific peer review, legal advice, a systematic literature review, or validation of UARPF/BAII scientific hypotheses.
- Scientific citations and technical feasibility claims still require source-by-source verification by relevant specialists.
- The Evidence Assessment Protocol v0.1 remains discussion-stage; REV007-01 remains OPEN; “Proportionate Precaution Under Uncertainty” remains a working draft, not adopted policy, as stated in the Index.
- Third-party rights and license scope should be checked before formal deposit, especially for any externally sourced material beyond the identified philosophical reference.

## Process/provenance note

The corrections above were performed as a separate editorial and archival maintenance pass. They preserve the research direction and substantive proposals while correcting publication-history metadata, source attribution, and document consistency. The original uploaded files remain unchanged; this record accompanies the corrected staging package rather than replacing the formal research documents.


## Follow-up milestone — staging upload and checksum verification (30 November 2026)

After the initial review record was created, the ten revised binary documents (five PDFs and five ODTs), the editable README ODT, and the README Markdown were uploaded to the `collection-v0.3-draft/` directory on the `collection-v0.3-staging` branch. The staging directory was inspected and contains the expected 14 files: 10 research binaries, README in two formats, the replacement plan, and the checksum manifest.

The first local checksum run found one mismatch: the Markdown README's bytes did not match the hash originally recorded in the manifest. The README content was reviewed and its byte characteristics were checked (6,910 bytes, LF line endings, no BOM, final newline). Its actual SHA-256 was `65c3108281f87b2a10caf2d145367ef1215c9f38a8993cf50186ae2ca4203adf`. The manifest entry was corrected to that exact hash; the user then reran verification and all 12 entries returned `OK`.

The corrected manifest was committed to the staging branch. It was subsequently fetched from GitHub and confirmed to contain the corrected README hash and the full 12-entry list. This is an integrity verification of the downloaded local files and the staged manifest; it is not a binary-byte-for-byte comparison between the local files and GitHub's binary objects.

The replacement plan and draft pull-request description were then identified as stale because they still said the revised binaries had not been committed. They are being updated to distinguish: (a) binaries now staged and verified locally, from (b) main-branch active distribution and navigation not yet replaced. The pull request remains draft and unmerged. No main-branch files, historical releases, or Zenodo records have been changed.

**Human/AI process note:** The user performed the local download, extraction, checksum commands, manifest correction, and GitHub UI commit. ChatGPT assisted with the review, troubleshooting, GitHub inspection, and archival documentation.


## Follow-up milestone — removal of superseded root-level downloads (30 November 2026)

Following the user's reaffirmation that the original objective was to stop future visitors from obtaining the superseded v0.2 documents and treating their CC BY 4.0 notices as the current distribution, the active `main` branch was cleaned up. Ten old root-level PDF/DOCX research files, the old root-level collection README, and its checksum inventory were removed from the current branch. The root README was rewritten to direct readers to the v0.3 review package and accurately explain the historical license distinction. The v0.3 replacement/supersession plan was updated to record the exact removals and remaining review steps.

The published Zenodo v0.2 record and GitHub v0.2 release were deliberately preserved. No Git history rewrite was performed. Consequently, prior commits, release assets, forks, caches, and previously downloaded copies may remain accessible; this action removes the old files from the current main-branch distribution, not from every historical or third-party location. No prior CC BY 4.0 permission is revoked or retroactively altered. The v0.3 documents remain a review draft and have not been published to Zenodo.

**Human/AI process note:** The user reaffirmed the objective and authorized completion. ChatGPT performed the repository inspection, file removals, navigation correction, and archival update. No historical publication or Git history was rewritten.


## Follow-up milestone — Zenodo publication of collection v0.3 and standalone revised editions (30 November 2026)

### Collection v0.3 publication

The UARPF/BAII Open Research Index and Collection Version 0.3 was published on Zenodo on 29 November 2026:

- Record/version DOI: https://doi.org/10.5281/zenodo.24660166
- Concept DOI: https://doi.org/10.5281/zenodo.24624329
- The published record contains 13 files and identifies CC BY-SA 4.0 as the current edition license.
- The record's description documents attribution, licensing, version history, related publications, and the GitHub repository.
- Earlier CC BY 4.0 permissions remain valid for copies distributed under that license; the new license does not retroactively revoke or alter them.

The v0.3 publication supersedes the earlier description in this review that characterized the collection as an unpublished draft. The original v0.2 Zenodo record remains preserved as a historical version.

### UARPF Expanded Research Edition — Version 3

A new version was published through Zenodo's New Version workflow on 30 November 2026:

- Version 3 record DOI: https://doi.org/10.5281/zenodo.24667626
- Version-family concept DOI: https://doi.org/10.5281/zenodo.24621361
- Prior versions remain in the version history.
- The new record is Open and its corrected PDF and ODT files are publicly downloadable.
- The record identifies CC BY-SA 4.0 as the current license and preserves the validity of permissions already granted under CC BY 4.0.
- The record identifies ShakaZulu333 aka M.K.E. as creator and ChatGPT (GPT-6) aka Freddy as AI research, analysis, and drafting collaborator.

The user independently tested a download from the new version. The New Version workflow preserved the prior version history and DOI family.

### BAII Foundational Research Framework — Version 2.0

A new version was published through Zenodo's New Version workflow on 30 November 2026:

- Version 2.0 record DOI: https://doi.org/10.5281/zenodo.24668140
- Version-family concept DOI: https://doi.org/10.5281/zenodo.24623817
- Previous version v1 remains listed in the version history at https://doi.org/10.5281/zenodo.24623818.
- The new record is Open and lists the corrected PDF and ODT files.
- The current license is CC BY-SA 4.0. The description expressly states that Version 0.2 was originally distributed under CC BY 4.0 and that permissions already granted remain valid.
- The description distinguishes established scientific knowledge from hypotheses, speculative proposals, and unresolved questions, and explicitly states that BAII is a thought experiment rather than a claim of realized or scientifically validated systems.
- The record identifies ShakaZulu333 aka M.K.E. as creator and ChatGPT (GPT-6) aka Freddy as contributor.

### Decisions, corrections, and process

The standalone revised editions were created using Zenodo's New Version workflow rather than as unrelated new records. This preserves the relationship between each edition and its earlier record. The DOI field was left unreserved in the new-version metadata form; Zenodo assigned the version DOI upon publication. The version-family concept DOI continues to resolve to the latest version.

For the BAII record, the version label entered was 2.0. The published record confirms Version 2.0, published 30 November 2026, with the expected prior v1 record in its version history. The user supplied and reviewed the published record details in the conversation.

The user caught and corrected an inconsistent assistant instruction about manually reserving a DOI. The procedure was clarified: do not manually reserve a separate DOI when using New Version; leave that field blank and allow Zenodo to assign the new version DOI upon publication. This correction is retained here as part of the procedural history.

### Human/AI contribution and verification limits

The user directed the publication decisions, completed the Zenodo interface actions, reviewed metadata and published record details, supplied the public record contents for verification, and tested at least one UARPF v3 download. ChatGPT assisted with file identification, metadata guidance, process explanation, and this archival update. This record documents the collaboration and does not claim independent scientific peer review or validation of the research hypotheses.

This milestone updates the publication status only. It does not itself revise the research content, establish scientific validation, alter prior licenses, or modify historical Zenodo versions.


## Follow-up milestone — UARPF Original Research Edition publication (30 November 2026)

The UARPF Original Research Edition was republished through Zenodo's New Version workflow on 30 November 2026:

- Published record: https://zenodo.org/records/24668884
- Version DOI: https://doi.org/10.5281/zenodo.24668884
- Version-family concept DOI: https://doi.org/10.5281/zenodo.24621361
- The published record is Public/Open and displays the version label **1.0**.
- The title is “Universal AI Rights and Protection Framework: An Open Research Initiative on AI Identity, Welfare, Autonomy, and Institutional Protection”.
- The record identifies ShakaZulu333 aka M.K.E. as creator and ChatGPT (GPT-6) aka Freddy as contributor.
- The current license is CC BY-SA 4.0. The record's copyright and attribution language preserves the originating human contribution and identifies AI research, analysis, and drafting collaboration.
- The user supplied the published record details for review. The record lists the corrected PDF and ODT files as deposited and publicly downloadable.

### Version-family interpretation

The published version history for concept DOI 10.5281/zenodo.24621361 lists this Original Research Edition record alongside the Expanded Research Edition records, including the Expanded Edition's v3 record. The Original Research Edition record itself displays Version 1.0. These are two different kinds of information: the record's displayed version label and the Zenodo family history. The family history alone does not establish that the Original Research Edition document should be relabeled as v4. No post-publication edit or corrective version was attempted. The published record is preserved as supplied by the user.

### Human/AI process and verification

The user completed the Zenodo New Version workflow, supplied the published record details, and reviewed the resulting metadata and files. ChatGPT assisted with workflow guidance, publication-history interpretation, and repository documentation. This archival note records the publication and the observed version-family structure; it does not assert independent scientific peer review or validation of UARPF proposals.

The repository README was also updated to list the Original Research Edition publication, record DOI, and concept DOI. The README update was committed as `d8113a1f4fba0486ec670d032b91cd5f2039699f`.


## Follow-up correction — premature Zenodo publication of Collection v0.3 (30 November 2026)

The earlier review and supersession entries above correctly described the status at the time they were written: the v0.3 files were being prepared and reviewed as a draft. A later publication event changed the Zenodo record status.

The originating contributor subsequently supplied the Zenodo record page showing:

- **Record:** https://zenodo.org/records/24660166
- **Version DOI:** https://doi.org/10.5281/zenodo.24660166
- **Concept DOI:** https://doi.org/10.5281/zenodo.24624329
- **Displayed status:** Published 29 November 2026, Version 0.3, Public/Open.
- **Deposited file count shown on the page:** 13.

The record was published before the collection's final review and the originating contributor's explicit approval were complete. The contributor's previously stated publication sequence required final review before a release was treated as approved. Accordingly, the correct status distinction is:

- The Zenodo v0.3 record **is published** and remains an existing public archival record.
- The contributor has **not approved it as the final collection edition**.
- The GitHub `collection-v0.3-draft/` package remains a working review/correction package.
- The earlier statements in this log that the v0.3 Zenodo record was unpublished describe the earlier state and are superseded by this dated correction; they should not be read as the current status.
- The existing Zenodo record and its files have not been altered by this documentation update.

The next publication step, if and when the contributor approves the corrected collection, is to create a new Zenodo version from record 24660166. This preserves the prematurely published v0.3 record as part of the publication history. No new version is to be published until the documents have been reviewed and the contributor has explicitly approved the final files.

**Process/provenance:** The contributor's prior requirement for final ODT review before publication establishes that the v0.3 deposit preceded the required approval stage. ChatGPT reviewed the repository documentation and updated the GitHub record to distinguish publication status from approval status. This entry documents the correction; it does not claim that the v0.3 research content has been fully reviewed or validated.


## Later status correction — publication finality and licensing-related access restrictions (2 December 2026)

The earlier entry titled “Follow-up correction — premature Zenodo publication of Collection v0.3” contains an inaccurate characterization of the originating contributor's publication intent and approval status. The contributor has clarified that **all UARPF and BAII publications are final research publications intended for public access**. The publications were not drafts awaiting ODT-by-ODT review, and no outstanding ODT review was a condition of their finality or publication approval.

The earlier wording arose from an assistant misinterpretation of the publication and licensing history. It incorrectly treated the contributor's earlier concerns about copyright and licensing as an unfinished-document review requirement. That interpretation is withdrawn.

The accurate distinction is:

- The UARPF/BAII publications are final publications.
- The contributor intends the completed publications to be publicly accessible.
- Certain earlier Zenodo records were placed in a restricted-access category by the contributor because a copyright and licensing mistake had been identified in early documents.
- Those access restrictions concern distribution while addressing the licensing issue; they do not mean the affected publications are unfinished, abandoned, or awaiting approval.
- Later editions and records document the project's subsequent attribution and licensing approach, including CC BY-SA 4.0 where identified by the individual record.
- Earlier CC BY 4.0 permissions already granted remain valid under their original terms; later licensing changes do not retroactively revoke them.
- Each Zenodo record's displayed access status and license remain the authoritative references for that particular deposit. This correction does not claim that every historical record currently has identical access settings.

The historical entries above are retained to preserve the chronology of the repository's earlier understanding and the corrections made over time. They must now be read in light of this clarification. In particular, statements that Collection v0.3 was “prematurely published,” “not approved as final,” or awaiting the contributor's ODT review do not represent the contributor's stated position and are superseded.

**Process and responsibility:** The contributor clarified the intended publication status and the reason for access restrictions. ChatGPT acknowledges that its earlier interpretation incorrectly converted a licensing-related access measure into an unfinished-document and approval issue. This correction updates the public developmental record without altering any Zenodo record, file, version, or license.

---

## Copyright and License

© 2026 M.K.E. (ShakaZulu333), for original human-authored contributions and other rights the contributor is authorized to license.

AI research, analysis, and drafting assistance is acknowledged in this record where known. Historical contributor attribution is preserved. This provenance acknowledgment does not assert that an AI system is a legal copyright owner.

Unless a separate document-specific notice applies, material in this record for which the originating contributor holds licensable rights is licensed under the **Creative Commons Attribution-ShareAlike 4.0 International License (CC BY-SA 4.0)**.

You may share and adapt covered material, including commercially, provided you give appropriate attribution, link to the license, indicate whether changes were made, and distribute adaptations under the same or a Creative Commons-approved compatible license.

- License: https://creativecommons.org/licenses/by-sa/4.0/
- Legal code: https://creativecommons.org/licenses/by-sa/4.0/legalcode

Third-party quotations, images, diagrams, data, software, and other externally sourced material remain subject to their own rights, licenses, permissions, and applicable exceptions or limitations; they are not relicensed by this notice. Earlier valid license grants, including permissions previously granted under CC BY 4.0, remain governed by their original terms and are not revoked or retroactively replaced by this notice.
