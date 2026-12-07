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
