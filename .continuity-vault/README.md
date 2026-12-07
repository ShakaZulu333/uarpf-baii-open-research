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
