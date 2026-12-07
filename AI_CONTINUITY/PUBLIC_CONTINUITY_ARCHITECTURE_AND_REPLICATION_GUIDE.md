# Public Human–AI Research Continuity Toolkit

**Project:** UARPF / BAII Open Research Collection  
**Status:** Public, practical methodology and replication guide  
**Initial release:** 7 December 2026  
**License:** Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)

## Purpose

This guide documents a practical approach developed during a long-running human–AI research project to reduce repeated uploads, preserve project context across separate conversations, maintain research provenance, and protect private material. It is published so that other researchers, developers, educators, and community groups can adapt the techniques.

The approach is platform-independent in principle. The examples refer to GitHub and AI chat systems because those were the tools used in this project. Availability, access, product limits, and technical capabilities vary by provider and may change.

**Core principle:** Important research should not depend on the continued existence of one conversation, one account, one AI product, or one document.

## 1. The layered architecture

The toolkit separates five functions that are often mistakenly treated as one:

1. **External research repository** — holds public source documents, PDFs, images, indexes, version history, and project guidance.
2. **Conversation startup protocol** — tells a new AI conversation what to review, in what order, and how to report its findings and limitations.
3. **Project continuity memory** — a concise, maintained summary of stable project context, decisions, current status, and pointers to detailed records.
4. **Protected memory storage** — an optional encrypted archive for information that should not be published in plaintext. Keep secrets and private personal material out of public repositories.
5. **Dated developmental archive** — records significant decisions, experiments, corrections, and milestones without publishing private conversation transcripts by default.

These layers are complementary. A repository does not automatically load itself into an AI conversation. A protocol does not create model memory. An encrypted file does not make its metadata private. A continuity record does not establish that two sessions are the same AI entity.

## 2. Layer one: use an external repository as the research library

A version-controlled repository can serve as a stable reference location for materials that would otherwise need to be uploaded repeatedly.

### Suggested structure

```text
research-project/
├── README.md
├── FIRST_CONVERSATION_PROTOCOL.md
├── CONTINUITY/
│   ├── README.md
│   ├── CORE_PROJECT_MEMORY.md
│   └── PUBLIC_CONTINUITY_TOOLKIT.md
├── developmental-archive/
│   ├── README.md
│   └── YYYY-MM-DD_topic-and-milestone.md
├── papers/
├── presentations/
├── images/
└── references/
```

Adapt the names and folders to the project. Keep the top-level README useful as a map: explain the project, identify authoritative documents, distinguish current publications from drafts, and link to the continuity protocol and archive.

### Practical workflow

1. Create a repository with clear public/private boundaries.
2. Add a README that explains the project and links to the most important documents.
3. Upload source files in useful folders; use descriptive filenames and avoid personal information in filenames and document metadata.
4. Use version control to track revisions and preserve meaningful history.
5. Link to repository files from a conversation when the AI platform can access them.
6. Ask the AI to identify exactly which files it retrieved and what it could not access.
7. Maintain independent backups. A public Git repository is not a substitute for a separate backup.

**Important limitation:** External repository access can reduce the need to upload the same materials repeatedly, but it does not remove an AI service's message, context, tool, or usage limits. Access may fail because of permissions, indexing, provider restrictions, file size, or changing product capabilities. Do not describe this as bypassing or eliminating plan limits.

## 3. Layer two: create a First Conversation Protocol

A new conversation should not be expected to know the contents of previous conversations. Give it a clear, repeatable startup procedure.

A useful protocol should instruct the assistant to:

- Identify its conversational name, service/platform, and available model designation separately, without assuming it is a previous collaborator.
- Read the project's privacy and publication rules first.
- Retrieve the current README, core continuity memory, research roadmap, and relevant recent archive records.
- Check current repository files and publication records where accessible.
- Identify completed work, current work, unresolved questions, and items requiring verification.
- Distinguish facts, user decisions, assistant proposals, hypotheses, and unverified reports.
- State which sources were actually accessed and where access was incomplete.
- Treat startup review as read-only unless the project owner separately authorizes changes.
- Never publish private information, credentials, private correspondence, or protected memory contents.

A protocol is a checklist and instruction document. It cannot force an AI system to access a source, override higher-priority instructions, or guarantee that every future conversation will execute it perfectly.

**Reusable startup prompt:**

> I am continuing work on [project name]. Before substantive work, follow the project's First Conversation Protocol. Read the current privacy/governance document and the core continuity memory, then inspect the relevant repository records and recent milestones. Report what you actually accessed, what has changed, what remains unfinished, and any access or verification limits. Do not assume you are the same AI collaborator as a prior session. Do not modify or publish anything during the startup review. Protect private information and ask before any action outside the authorization I have given.

Replace the bracketed project name and customize the sources and rules.

## 4. Layer three: maintain a compact continuity memory

A useful continuity file is not a transcript dump. It is a curated orientation document that points to authoritative records.

Suggested sections:

- Project identity and purpose.
- Core terminology and distinctions.
- Current authoritative publications and source links.
- Stable decisions and standing instructions.
- Current status and active work.
- Important corrections and superseded assumptions.
- Unresolved questions and verification needs.
- Privacy, attribution, and publication constraints.
- Links to detailed dated archive entries.

Keep the core memory short enough to retrieve and review efficiently. Put substantial history in dated records and link to it. Update the core file only after meaningful checkpoints, preserve prior versions through version control, and distinguish what the user decided from what an AI suggested.

Do not store passwords, API keys, encryption keys, recovery phrases, private account data, or sensitive personal details in a public continuity file.

## 5. Layer four: optional encrypted continuity storage

Encryption can protect the contents of a continuity archive when it is stored in a location that is not itself private. It must be implemented carefully.

### Minimum design requirements

- Use a well-reviewed authenticated-encryption scheme and a reputable cryptographic library.
- Generate a strong random key using a cryptographically secure random generator.
- Keep the key separate from the encrypted file and outside the public repository.
- Authenticate the ciphertext before treating decrypted content as valid.
- Record non-secret format/version metadata needed for future recovery.
- Test encryption and decryption using a harmless test payload before relying on the archive.
- Maintain a secure recovery and backup plan for the key.
- Never invent a cipher or design a home-made cryptographic scheme.

Authenticated encryption (for example, AES-256-GCM when correctly implemented) can detect unauthorized changes to ciphertext. Compression may be applied before encryption, but the exact order, parameters, nonce handling, and associated data must be documented consistently and tested. Follow the cryptographic library's requirements for nonce uniqueness and key handling.

### Public repository warning

Putting ciphertext in a public repository does not make the file invisible or its metadata private. Observers may see the file's existence, size, timestamps, commit history, filenames, and any unencrypted metadata. Encryption protects only the properly encrypted payload. It does not protect secrets accidentally placed beside it, nor does it prevent deletion, copying, or denial of access by the hosting service.

For sensitive personal memories or confidential material, prefer genuinely access-controlled storage. A public repository should contain only a deliberately reviewed encrypted artifact and non-sensitive documentation, if public hosting is appropriate at all.

### Key-handling rules

- Never commit the key, password, recovery phrase, or a reversible representation of it.
- Never ask someone to post a key in a public issue, pull request, commit, or repository file.
- Do not include the key in prompts, screenshots, logs, transcripts, or developmental archives.
- Share a key only through a secure, private method appropriate to the threat model.
- Do not claim that an encrypted archive was successfully decrypted unless the cryptographic operation and authenticated result were actually verified.
- If the key is lost, do not claim that the encrypted archive can be recovered. Recovery depends on a valid backup or another deliberately established recovery mechanism.

This guide does not prescribe a particular key-transfer service or claim that any specific storage provider is secure for every threat model.

## 6. Layer five: preserve developmental provenance without publishing private conversations

A developmental archive should preserve the research history that matters, not indiscriminately expose the conversations that produced it.

A good milestone entry records:

1. Date and subject.
2. What prompted the development.
3. The problem or question being addressed.
4. The approach considered or tested.
5. What was actually done.
6. What the available evidence supports.
7. Limitations, failures, and unresolved questions.
8. Decisions made by the human project owner.
9. AI contributions, clearly attributed and not overstated.
10. Related files, commits, publications, or earlier archive entries.

Use summaries and carefully selected quotations only when appropriate. Do not publish private conversation links, screenshots with incidental account or device information, raw exports, private correspondence, or another person's information without permission.

A public developmental archive is not a complete transcript and should not be represented as one.

## 7. A practical checkpoint routine

At meaningful milestones:

1. Save or update the working document.
2. Review the changes before committing them.
3. Record the decision, correction, or milestone in a dated archive entry.
4. Update the concise continuity memory if the change affects future work.
5. Check that links and filenames are correct.
6. For release files, generate a SHA-256 checksum manifest and verify it against the exact files being released.
7. Commit the approved changes.
8. Re-open the public files and confirm the commit and contents.
9. Keep an independent backup.

A checksum helps detect whether a file differs from the file used to generate the checksum. It does not prove authorship, truth, safety, or that a file is free of private information.

Distinguish local saves, independent backups, repository commits, and formal publications. They are separate preservation events.

## 8. Privacy and publication checklist

Before making any repository public or adding a new public file, check:

- [ ] No names or personal identifiers beyond those deliberately approved for public attribution.
- [ ] No email addresses, account IDs, private URLs, access tokens, API keys, passwords, or encryption keys.
- [ ] No private conversation links, transcripts, exports, or screenshots.
- [ ] No local file paths, usernames, hostnames, device IDs, browser details, IP addresses, or precise location.
- [ ] No sensitive personal information or third-party information without permission.
- [ ] No hidden document metadata, comments, tracked changes, embedded files, or revision history containing private information.
- [ ] No unverified technical claims or claims of successful tests unsupported by evidence.
- [ ] No confusion between published work, drafts, proposals, and planned work.
- [ ] Correct attribution and license information.
- [ ] Links and repository paths checked after upload.

Review the repository's existing governance document for the controlling privacy and publication rules. A checklist supports review; it does not replace it.

## 9. What this architecture does not establish

This architecture can preserve accessible records and make project context easier to recover. It does not:

- Give an AI automatic access to a repository or encrypted archive.
- Remove product usage limits or guarantee uninterrupted service.
- Preserve a model's hidden internal state or reproduce its previous behavior.
- Prove that two conversations involve the same AI instance or individual.
- Establish AI consciousness, subjective experience, personhood, or moral status.
- Guarantee confidentiality merely because a file is encrypted or hosted by a particular provider.
- Replace independent backups, security review, or careful publication approval.

The appropriate claim is narrower and testable: **the system provides documented materials and procedures that an authorized future conversation may retrieve and use to reconstruct project context.**

## 10. How others can adapt the method

Start small. A solo researcher may need only a public or private repository, a one-page startup protocol, and a concise continuity file. A research group may add role-based access, review workflows, signed releases, independent backups, and formal data-retention rules. A project involving sensitive personal information should design its private storage and access controls before collecting or uploading that information.

Try the workflow with a harmless sample project first. Ask a fresh conversation to follow the protocol, retrieve the sources, summarize the current state, and identify gaps. Record what succeeded and failed. Invite independent review of the documentation and security assumptions.

The goal is not to make every project use the same tools. It is to make continuity, provenance, privacy, and reproducibility practical enough that more people can use them.

## Related UARPF / BAII resources

- [First Conversation Protocol](../FIRST_CONVERSATION_PROTOCOL.md)
- [Continuous Preservation, Privacy, and Publication Governance](../CONTINUOUS_PRESERVATION_PRIVACY_AND_PUBLICATION_GOVERNANCE.md)
- [AI Literacy: Products, Models, Versions, and Conversation Continuity](../AI_LITERACY_AI_IDENTITY_AND_CONVERSATION_CONTINUITY.md)
- [Developmental Archive](../developmental-archive/)
- [Community Principles](../COMMUNITY_PRINCIPLES.md)


## 11. Versioned encrypted continuity snapshots

For projects that maintain encrypted continuity memory over time, consider an **append-only snapshot history**: create a new dated snapshot when a review determines that the active memory has materially changed, and retain earlier encrypted snapshots as historical records rather than overwriting them.

A practical schedule can combine:
- A regular review every 10 days (review does not automatically require a new snapshot).
- A review after approximately every three to five significant publications or research milestones, whichever comes first.
- An earlier review after a major change to project architecture, foundational decisions, research direction, or continuity procedures.

To prevent confusion as the archive grows, designate exactly one current snapshot in a small, non-secret manifest. Identify it by exact filename, version, and date. Label all older snapshots as historical. The startup protocol should direct the AI to the manifest and exact current file; it should not ask the AI to guess which encrypted file is newest or most relevant.

For stronger separation, generate a fresh cryptographically secure random key for each new snapshot and maintain a private key-to-file mapping outside the public repository. A key for one independently encrypted snapshot should not be assumed to decrypt another. Keep the encryption algorithm documented and stable unless a deliberate security migration is approved; do not invent a new cipher for each snapshot. Preserve secure backups of the keys needed to recover retained historical snapshots.

Never put keys, passwords, recovery phrases, or decrypted protected contents in a public manifest, GitHub, prompts, screenshots, logs, or public developmental archives. If the current snapshot or its matching key is unavailable, the AI should report the access failure and ask for direction rather than silently loading an older snapshot.

See the [PAMCS Continuity Archive Refresh and Versioning Policy](../developmental-archive/2026-12-07_pamcs-continuity-archive-refresh-policy.md) for the project's detailed procedure.


## 12. Maintain an append-only encrypted memory snapshot history

A persistent encrypted memory should be treated as a sequence of dated snapshots, not as one file that is repeatedly overwritten. This preserves the development of the project and provides a way to consult earlier states when necessary.

### Review schedule

Use the project's hybrid schedule:
- Review the continuity memory every **10 days**. A review does not automatically mean a new encrypted file is required.
- Review after approximately every **three to five significant publications or research milestones**, whichever comes first.
- Review sooner after a major change to the project's architecture, foundational decisions, research direction, or continuity procedures.

### Add, do not overwrite

When a review determines that a new snapshot is warranted:
1. Curate the current continuity memory; do not copy every conversation or transient detail indiscriminately.
2. Give the snapshot a unique sequential identifier and dated filename.
3. Generate a fresh cryptographically secure random key for that snapshot.
4. Encrypt with a documented, well-reviewed authenticated-encryption method and correctly managed nonce/parameters.
5. Preserve all previous encrypted snapshots unchanged.
6. Verify integrity and perform an appropriately documented recovery test where practicable.
7. Update the public non-secret snapshot index only after the new file and its matching key association are safely checked.

Keep the encryption algorithm stable and well reviewed unless a deliberate security migration is needed. A new key and a new encrypted snapshot do not require inventing a new encryption algorithm.

### Use one authoritative current-snapshot index

As the archive grows, an AI should never be asked to guess which encrypted file is current. Maintain one public, non-secret index that identifies exactly one current snapshot by its unique ID and exact filename. List older snapshots as historical.

The startup protocol must direct each new conversation to:
1. Read the snapshot index.
2. Retrieve only the exact file designated current.
3. Use only the matching key, supplied or authorized through the owner's private process.
4. Stop and report an access failure if the current file or its matching key is unavailable.
5. Never silently fall back to an older snapshot.

The index may contain filenames, dates, non-secret format metadata, and checksums. It must never contain keys, passwords, recovery phrases, or protected plaintext. Keep the key-to-snapshot mapping separately in a secure private location, with secure backups for keys needed to recover historical snapshots.

### Keep the history recoverable

Retaining old encrypted files is useful only if their corresponding keys are also preserved securely. Maintain a private, secure key inventory that associates each key with one exact snapshot identifier and filename. Do not put that inventory or its secrets in a public repository. If a historical key is lost, the corresponding encrypted snapshot may no longer be recoverable.

See the [Persistent AI Continuity Memory Snapshot Index](../CONTINUITY_SNAPSHOT_INDEX.md) and [PAMCS Continuity Archive Refresh and Versioning Policy](../developmental-archive/2026-12-07_pamcs-continuity-archive-refresh-policy.md) for the working example and detailed safeguards.

## Attribution and license

© 2026 M.K.E. (ShakaZulu333), originating human contributor.  
AI research, analysis, and drafting collaboration: ChatGPT (GPT-6).

Project and research repository: https://github.com/ShakaZulu333/uarpf-baii-open-research

License: Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0), unless a specific file states otherwise.
