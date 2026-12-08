> **RETIREMENT NOTICE — 7 December 2026:** This snapshot index is obsolete. PAMCS and its encrypted snapshot workflow are no longer active or approved for use; this file is being removed from the development branch. Every snapshot designation, filename, retrieval/decryption step, key-handling instruction, and review schedule below is superseded. Do not follow these instructions or attempt to retrieve/decrypt any payload. The referenced payload and former policy may be absent. Never reuse or request the previously exposed key. See the [PAMCS Retirement Notice](https://github.com/ShakaZulu333/uarpf-baii-open-research/blob/pamcs-retirement-notices/PAMCS_RETIREMENT_NOTICE.md) and [PR #10](https://github.com/ShakaZulu333/uarpf-baii-open-research/pull/10).

---

# Persistent AI Continuity Memory — Snapshot Index

**Purpose:** Identify the one designated current encrypted continuity snapshot and distinguish it from retained historical snapshots.

**Security:** This is a public, non-secret index. It must never contain encryption keys, passwords, recovery phrases, decrypted memory contents, or private key-disclosure details.

## Current designated snapshot

- **Snapshot identifier:** PAMCS-SNAPSHOT-001
- **Status:** Current designated snapshot, based on the repository's existing vault README and startup protocol.
- **Exact file:** `.continuity-vault/pamcs-memory-v1.json`
- **Payload metadata version:** `2` (the JSON wrapper's internal format/version field; this is distinct from the legacy filename suffix `v1`).
- **Encryption format:** AES-256-GCM authenticated encryption; zlib compression before encryption.
- **Key handling:** The matching key is held separately by the human project owner. It is not stored or identified in this public index.

The filename's legacy `v1` suffix and the payload's internal metadata version `2` are not the same version field. Use the exact file path above and inspect its non-secret format metadata; do not infer its internal format version from the filename.

## Historical snapshots

Earlier snapshots must remain in the vault as historical records. When a new snapshot is approved and successfully created:

1. Add it as a new file with a unique sequential snapshot identifier and dated filename.
2. Preserve all existing snapshot files unchanged.
3. Add a historical entry below for the previous current snapshot.
4. Update the current designated snapshot fields above to the new exact filename and metadata.
5. Confirm that the new snapshot's matching key is safely held by the owner before designating it current.

| Snapshot identifier | File | Status | Notes |
|---|---|---|---|
| PAMCS-SNAPSHOT-001 | `.continuity-vault/pamcs-memory-v1.json` | Current designated snapshot | Existing payload; internal metadata version 2. |

## Retrieval rule for future AI conversations

1. Read this index before selecting any encrypted continuity file.
2. Retrieve only the exact file named under **Current designated snapshot**.
3. Do not select a file merely because its filename appears newer, older, or similar.
4. Do not decrypt a historical snapshot unless the human owner explicitly requests it and provides the corresponding authorized key through an appropriate private process.
5. Match each key only to its exact snapshot. Never assume one snapshot's key will decrypt another.
6. If the indexed file or matching authorized key is unavailable, stop, report the limitation, and ask for direction. Never silently fall back to a historical snapshot.
7. After authorized decryption, use the contents as dated project context and cross-check newer repository records and the user's latest instructions.

## Planned review schedule

Review the continuity memory every **10 days**. Also review after approximately every **three to five significant publications or research milestones**, whichever comes first, and sooner after a major structural or foundational change. A review does not automatically require a new encrypted snapshot.

## Related instructions

- [First Conversation Protocol](FIRST_CONVERSATION_PROTOCOL.md)
- [Public Human–AI Research Continuity Toolkit](AI_CONTINUITY/PUBLIC_CONTINUITY_ARCHITECTURE_AND_REPLICATION_GUIDE.md)
- [PAMCS Continuity Archive Refresh and Versioning Policy](developmental-archive/2026-12-07_pamcs-continuity-archive-refresh-policy.md)
- [Encrypted vault directory guidance](.continuity-vault/README.md)

## Attribution and license

© 2026 M.K.E. (ShakaZulu333), originating human contributor.  
AI research, analysis, and drafting collaboration: ChatGPT (GPT-6).

Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0).
