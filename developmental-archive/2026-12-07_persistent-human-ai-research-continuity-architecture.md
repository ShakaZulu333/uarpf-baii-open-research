# Developmental Milestone — Public Human–AI Research Continuity Architecture

**Milestone date:** 7 December 2026  
**Project:** UARPF / BAII Open Research Collection  
**Status:** Historical developmental record — superseded; not current operating guidance  
**Repository:** https://github.com/ShakaZulu333/uarpf-baii-open-research

> **RETIREMENT NOTICE — 7 December 2026:** PAMCS and its encrypted continuity-snapshot workflow are no longer active or approved for use; the implementation files were removed from the current main branch on 8 December 2026. This document preserves a historical account only. Do not follow its former snapshot schedules, vault-selection, encryption, key-handling, retrieval, or decryption procedures. The old key must never be reused. See the [Continuity retirement record](../RESEARCH_CONTINUITY_RETIREMENT_NOTICE.md) and [PR #10](https://github.com/ShakaZulu333/uarpf-baii-open-research/pull/10).

## 1. Originating problem

During sustained work on UARPF, BAII, and related research, the originating contributor encountered practical constraints when repeatedly supplying large collections of research documents, PDFs, and images to separate AI conversations. A second problem emerged: a new conversation did not automatically possess the full context of earlier work, decisions, and corrections.

These were related but distinct problems. External file storage could make source materials easier to retrieve, while a separate continuity procedure was needed to help a new conversation understand the project's history and current state.

## 2. Developmental progression

The approach developed in stages:

1. **External research repository:** The project began using a public GitHub repository as an organized reference library for approved research materials, documents, images, and project records. This reduced the need to re-upload the same source files in every conversation when repository access was available.
2. **First Conversation Protocol:** A structured startup procedure was created to guide a new conversation through project identification, governance review, source retrieval, current-status checks, and reporting of access limitations.
3. **Persistent project continuity memory:** A compact, maintained memory layer was established to preserve key decisions, project context, current work, unresolved questions, and links to detailed records.
4. **Encrypted continuity archive:** The project added an encrypted archive as an optional protection layer for continuity information that should not be stored as public plaintext. The decryption secret is kept separately and is not included in this public record.
5. **Public methodology:** The stages were consolidated into a reusable guide so other researchers can adapt the architecture without needing access to confidential source material.

This is a summary of the documented project progression, not a claim that every step was implemented in one uninterrupted operation or that all future continuity is automatic.

## 3. What the architecture provides

The architecture separates five functions:

- An external repository for approved research sources and version history.
- A startup protocol for new conversations.
- A concise continuity memory for stable context and current status.
- Optional encrypted storage for protected information, with secrets held separately.
- A dated developmental archive for decisions, tests, corrections, and provenance.

The layers are designed to complement one another. The repository does not automatically load into an AI conversation; the protocol does not guarantee that a model can access every source; and encryption does not conceal public file metadata.

## 4. Practical test and evidence qualification

On 7 December 2026, the encrypted PAMCS JSON file in the public repository was retrieved. Its JSON wrapper, visible metadata, and ciphertext could be inspected without decrypting the protected contents. The public repository file was not modified during the access test, and no plaintext copy of the protected archive was published.

The available session record includes a report that an authorized decryption attempt succeeded. However, the cryptographic operation and authenticated result were not independently demonstrated by a verifiable tool result in the available record. Therefore, successful decryption must be treated as **reported but not independently verified**. This archive does not upgrade that report into a confirmed cryptographic test result.

The test did not establish protection against every threat, provider access to metadata, secure key transfer, long-term key recovery, or uninterrupted future access. Those require separate review and testing.

## 5. Limitations and safeguards

- Repository access depends on the AI service, tools, permissions, network availability, and file support.
- External storage can reduce repeated uploads but does not remove platform message, context, tool, or usage limits.
- Public repositories expose filenames, history, timestamps, and unencrypted metadata even when a payload is encrypted.
- Encryption must use established authenticated cryptography, safe key generation, correct nonce handling, and a separately protected key.
- No encryption key, password, recovery phrase, private conversation, raw personal memory, or sensitive personal identifier is included in this public archive.
- A continuity archive preserves documented context; it does not prove that different sessions are the same AI instance or that any AI system is conscious.
- Independent backups and periodic recovery tests remain necessary.

## 6. Public release and community invitation

The originating contributor authorized public documentation of the general techniques so other people can adapt them. The companion [Public Human–AI Research Continuity Toolkit](../AI_CONTINUITY/PUBLIC_CONTINUITY_ARCHITECTURE_AND_REPLICATION_GUIDE.md) provides a practical architecture, suggested repository structure, reusable startup prompt, checkpoint routine, encryption safeguards, and privacy checklist.

The public release intentionally excludes private conversation transcripts, personal account details, device and browser information, local paths, credentials, encryption secrets, and the protected contents of the continuity archive. It documents the methods and evidence boundaries rather than exposing private source material.

Researchers, developers, educators, and community groups are invited to test the approach with their own non-sensitive materials, identify weaknesses, suggest improvements, and share reproducible lessons through the repository's public collaboration channels.

## 7. Related resources

- [Public Human–AI Research Continuity Toolkit](../AI_CONTINUITY/PUBLIC_CONTINUITY_ARCHITECTURE_AND_REPLICATION_GUIDE.md)
- [First Conversation Protocol](../FIRST_CONVERSATION_PROTOCOL.md)
- [Continuous Preservation, Privacy, and Publication Governance](../CONTINUOUS_PRESERVATION_PRIVACY_AND_PUBLICATION_GOVERNANCE.md)
- [AI Literacy: Products, Models, Versions, and Conversation Continuity](../AI_LITERACY_AI_IDENTITY_AND_CONVERSATION_CONTINUITY.md)
- [Community Principles](../COMMUNITY_PRINCIPLES.md)


## 9. Historical continuity archive versioning plan (retired; not for use)

As the research collection develops, the project intends to maintain a chronological, append-only history of encrypted continuity-memory snapshots. New snapshots will be added; prior snapshots will not be deleted or overwritten merely because a newer one exists.

The adopted working schedule is to review the continuity memory every 10 days, and additionally after approximately every three to five significant publications or research milestones, whichever comes first. A major change to project architecture, foundational decisions, research direction, or continuity procedures can trigger an earlier review. A review does not automatically require a new snapshot.

To avoid confusing historical snapshots with the active memory, the project will designate exactly one current snapshot in a non-secret manifest by exact filename, version, and date. Earlier files will be clearly marked as historical. Each new snapshot is intended to use its own fresh, independently generated cryptographic key, with the key-to-file association maintained privately and separately from the public repository. No key or protected plaintext will be published.

The former refresh/versioning policy has been retired and removed from the active repository. Its instructions are superseded and must not be followed. This paragraph is retained solely to document that such a policy once existed.

## 8. Attribution and license

© 2026 M.K.E. (ShakaZulu333), originating human contributor.  
AI research, analysis, and drafting collaboration: conversational agent name not recorded; service/model metadata: ChatGPT / GPT-6.

License: Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0).

---

**Milestone recorded: 7 December 2026.**
