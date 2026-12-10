# PAMCS Successor: Public Research Plan

**Date:** 9 December 2026  
**Status:** Proposed clean successor design; implementation and testing not yet completed  
**Purpose:** Public, high-level explanation of the project's intended next steps.

## Why PAMCS is being reconsidered

The former PAMCS implementation was retired from everyday continuity because its repeated manual workflow was too slow for routine use. Its historical record was retained. The project has since identified a different potential role: a deliberately accessed encrypted archive for selected unpublished work in progress.

The old implementation was deliberately wiped. This project is a clean successor investigation, not a restoration of the old software, snapshot, or key. The retired key must never be reused.

## Foundational direction: post-quantum-resistant protection

The project intends to design the successor around **post-quantum cryptography (PQC) from the beginning**. This is inspired by the broader security direction demonstrated by Signal's work to protect communications against future quantum-computing threats.

The objective is to investigate whether a locally encrypted archive can protect unpublished research before it is sent to a storage host. The intended storage-host boundary is that the host receives encrypted data (ciphertext), not readable documents or decryption keys.

This is post-quantum cryptography, not a claim that the project currently uses quantum computers or quantum key distribution (QKD).

## Planned development stages

1. **Review standards and implementations.** Examine established post-quantum standards, including NIST ML-KEM as a candidate for key establishment, and evaluate an appropriate hybrid design.
2. **Design the complete encryption system.** Select authenticated encryption for document contents and define key generation, owner-controlled storage and recovery, integrity checks, metadata protection, versioning, and algorithm migration.
3. **Run synthetic tests.** Begin with harmless sample files generated for testing. Check successful recovery with the correct key, rejection of an incorrect key, and detection of tampering or corruption.
4. **Review the data boundary.** Confirm that encryption occurs before upload and assess filenames, metadata, logs, temporary files, and backups for unintended disclosure.
5. **Obtain independent security review.** Do not place real unpublished research in the archive until the implementation and its operating procedures have received appropriate review.
6. **Make a separate owner-controlled deployment decision.** Only after testing and review should the project decide whether to use the successor for actual prepublication material.

## Important limits

- This is a research plan, not an operational security product or a guarantee of confidentiality.
- No new PAMCS successor has yet been implemented or security-validated.
- A local test cannot by itself prove that a real storage provider never receives plaintext.
- The owner's device and encryption software must handle plaintext and key material securely.
- If a decrypted document is submitted to an AI service for analysis, that service receives the submitted plaintext under its applicable data-handling controls.
- No encryption keys or recovery secrets will be published in this repository.
- No private repository locations, unpublished research contents, credentials, or operational secrets are included in this public plan.

## Relationship to the historical record

The earlier public milestone, [PAMCS Reconsidered: A Potential Encrypted Archive for Unpublished Work](developmental-archive/2026-12-09_pamcs-reconsidered-encrypted-prepublication-archive.md), records why the concept was reconsidered. The [Research Continuity Retirement Notice](RESEARCH_CONTINUITY_RETIREMENT_NOTICE.md) remains the historical authority for the retirement of the former implementation and its key.

The successor's technical development will be recorded separately as it proceeds. The public project will report actual test results and limitations rather than imply that planned protections have already been achieved.

**Guiding principle:** Preserve the useful idea, learn from the retired implementation, and build a new system only against clearly stated and independently reviewable security requirements.

**Attribution and provenance:** M.K.E. (ShakaZulu333), originating human contributor; ChatGPT (GPT-6), research, analysis, and drafting assistance.
