> **RETIREMENT NOTICE — 7 December 2026:** PAMCS is no longer active or approved for use. This directory guidance is obsolete and is being removed from the development branch. Do not retrieve, decrypt, update, recreate, or rely on any PAMCS payload or snapshot. The referenced payload and snapshot index may be absent; do not attempt fallback or recovery. Never reuse or request the previously exposed key. See the [PAMCS Retirement Notice](https://github.com/ShakaZulu333/uarpf-baii-open-research/blob/pamcs-retirement-notices/PAMCS_RETIREMENT_NOTICE.md) on the main branch and [PR #10](https://github.com/ShakaZulu333/uarpf-baii-open-research/pull/10).

---

# Continuity Vault

This directory contains encrypted continuity-memory payloads for PAMCS.

- Payload format: AES-256-GCM authenticated encryption, with zlib compression before encryption.
- The decryption key is intentionally NOT stored in this repository.
- The repository is public; filenames, sizes, commit history, and metadata are not private.
- Decryption requires the separate 256-bit key held by the human project owner.
- Never commit plaintext memory, keys, passwords, recovery phrases, personal identifiers, credentials, or private correspondence here.
- Update this archive only at verified project checkpoints. Preserve earlier snapshots and record changes.
- Current payload: pamcs-memory-v1.json.

See FIRST_CONVERSATION_PROTOCOL.md for startup and retrieval instructions.

## Versioned snapshot selection

The [Persistent AI Continuity Memory Snapshot Index](../CONTINUITY_SNAPSHOT_INDEX.md) is the authoritative public pointer to the one designated current encrypted snapshot. Read it before retrieving a payload. New snapshots are added; old snapshots are retained as historical files. Each snapshot has its own separately held key. Never store keys or protected plaintext here. Do not silently select an older file if the indexed current file or matching key is unavailable.
