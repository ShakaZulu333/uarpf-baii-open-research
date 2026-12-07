# PAMCS Continuity Archive Refresh and Versioning Policy

**Developmental decision:** 7 December 2026  
**Project:** UARPF / BAII Open Research Collection  
**Status:** Adopted working procedure

## Purpose

As the UARPF / BAII research collection grows, its persistent continuity memory may need to be refreshed or expanded. This policy establishes when to create a new encrypted continuity-memory snapshot and how to preserve older snapshots without confusing them with the current one.

## Review schedule: time and milestones

Use a hybrid checkpoint schedule:

1. **Every 10 days:** Review the continuity memory. This is a review trigger, not an automatic instruction to create a new encrypted file. Create a new snapshot when meaningful changes have accumulated or the current snapshot no longer represents the active project state.
2. **Publication and milestone review:** Conduct a formal review after approximately every three to five significant publications or major research milestones, whichever comes first. Count meaningful research milestones as well as formal publications.
3. **Major-change trigger:** Review and, when warranted, create a new snapshot sooner after a substantial change to project architecture, foundational decisions, research direction, continuity procedures, or information essential to future project recovery.
4. **Before a major handoff or transition:** Check that the designated current snapshot is sufficiently up to date for the next phase.

## Append-only preservation: retain every snapshot

The project will **add new encrypted continuity-memory snapshots and retain prior snapshots**. A new snapshot does not replace, overwrite, or delete an earlier one. The chronological collection is part of the project's developmental provenance.

Each snapshot should have:
- A unique, dated, sequential version identifier.
- A distinct filename that clearly identifies it as a historical snapshot.
- Its own newly generated cryptographic key, independently generated for that snapshot.
- A secure, private record associating that key with the exact snapshot it decrypts.
- Non-secret metadata sufficient to identify the snapshot and its encryption format.

The encryption algorithm and implementation should remain a well-reviewed, documented choice unless a deliberate security-driven migration is approved. “New encryption” here means a newly encrypted snapshot using a fresh key (and correctly generated nonce/parameters as required by the chosen scheme), not inventing a new cipher for every file.

## Preventing old-snapshot confusion

Retaining many snapshots should not confuse a future AI or researcher if the repository clearly distinguishes the **current designated snapshot** from the historical archive.

Maintain a small, non-secret current-snapshot manifest or index that identifies exactly one active snapshot by filename, version, date, and—where useful—file checksum. Mark all earlier snapshots as historical and never present them as the current memory. The First Conversation Protocol should direct a new conversation to the manifest and the exact current filename, rather than asking it to choose among encrypted files.

The manifest must never contain keys, passwords, recovery phrases, or protected plaintext. The key association should be maintained separately in a secure private location. A key must be matched to its exact file/version; do not assume that a key for one snapshot will decrypt another.

If a future conversation cannot access the designated file or the user has not supplied the correct authorized key through an appropriate secure process, it must report that limitation and ask for guidance rather than silently selecting an older snapshot.

## Snapshot creation and preservation safeguards

When a new snapshot is warranted:

1. Curate and review the memory; do not blindly copy every conversation or transient detail.
2. Assign the next version identifier and date.
3. Generate a fresh, cryptographically secure random key for this snapshot. Do not reuse an earlier snapshot's key by default.
4. Encrypt using established authenticated encryption and correctly handle nonce uniqueness and required parameters.
5. Preserve the earlier encrypted files unchanged.
6. Verify the new file's integrity and, where practicable, perform a documented recovery/decryption test with a harmless test or authorized recovery workflow.
7. Update the non-secret current-snapshot manifest only after the new file and its key association have been safely checked.
8. Keep the new key separate from GitHub and all public records. Maintain secure backup/recovery arrangements for each retained snapshot's key.
9. Record only non-secret metadata and evidence-qualified test outcomes in the public developmental archive.

A checksum alone does not prove that a file can be decrypted. A successful upload alone does not prove recoverability. Do not publish keys, protected plaintext, private conversations, or sensitive personal details.

## Why use both time and publication/milestone counts?

Important developments can occur between publications, while several publications may not materially change the continuity memory. A 10-day review helps prevent drift; milestone-based reviews capture substantive developments; and major-change triggers avoid waiting for the next scheduled review.

## Status and revision

This is the project's adopted working procedure as of 7 December 2026. It may be revised in light of practical experience, memory growth, operational burden, and recovery-test results. The schedule does not imply automatic reminders or background updates.

## Attribution and license

© 2026 M.K.E. (ShakaZulu333), originating human contributor.  
AI research, analysis, and drafting collaboration: ChatGPT (GPT-6).

Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0).
