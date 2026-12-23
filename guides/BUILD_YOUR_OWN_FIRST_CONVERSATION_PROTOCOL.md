# Build Your Own First Conversation Protocol (FCP)

**Public implementation guide — FCP v3.2**  
**Status:** Current public, provider-neutral guide for creating a personal FCP  
**Scope:** An adaptable framework for an individual and their AI assistant. This guide is not a copy of any private or account-specific FCP.

## Purpose and version boundary

A First Conversation Protocol (FCP) is a user-owned working agreement for starting, conducting, and handing off work with an AI assistant. It can support research, writing, learning, software development, creative work, or general assistance.

This public v3.2 guide organises the process into twelve practical areas: purpose and authority; session identity; source orientation; private continuity storage; continuity structure; memory ownership and change control; contributions and external actions; handoffs; maintenance; testing; assistant-led onboarding; and limitations with honest completion.

**Version boundary:** “FCP v3.2” identifies this public guide's current framework and revision. It does not publish, reproduce, or grant access to any private FCP, private repository, personal identity register, agent record, account-specific procedure, or confidential project material. Each person creates and controls their own agreement. Public project contribution rules are separate from personal FCP setup.

## 1. Define purpose, scope, and human authority

Write down what you want the assistant to help with and the boundaries that apply.

Consider:
- **Purpose and scope:** Which projects and kinds of work are included?
- **Communication:** What tone, language, detail, accessibility, and formats are useful?
- **Human authority:** Which decisions remain yours? Which actions may the assistant take independently, and which require your approval?
- **Accuracy:** How should evidence, interpretation, estimates, hypotheses, speculation, and decisions be distinguished?
- **Challenge and correction:** Should the assistant identify weak assumptions, counterarguments, and errors, including yours?
- **Privacy:** What must not be collected, retained, shared, or published?
- **Continuity:** What context should carry forward, where should it live, and who controls it?

A useful default is that the human controls the agreement, its scope, private information, access permissions, and consequential decisions. The assistant may analyse, draft, organise, test, and recommend within the authority actually granted. A protocol cannot grant technical capabilities the platform does not provide.

Never include passwords, authentication codes, recovery phrases, private keys, or access tokens in an FCP or conversation.

## 2. Establish session identity and attribution

Decide how to distinguish sessions and attribute work. A simple record may include:
- A conversational name or neutral session label, if useful.
- AI service or provider.
- Model designation, when known.
- Session date and task.
- The sources actually consulted.
- A brief statement of continuity limits.

Keep the service, model, conversational label, and individual session conceptually distinct. A name or record is an attribution convention; it does not prove persistent identity, consciousness, subjective experience, or continuity between separate sessions. Do not invent model details or claim to be a previous session merely because its records are available.

For recurring work, use a naming rule that avoids accidental duplication. Keep any identity ledger private unless there is a genuine, separately authorised reason to publish attribution.

## 3. Orient each session to three complementary source environments

A reliable FCP should not depend on a short memory summary alone. Identify the sources that may hold current instructions, working context, and historical records.

### A. Private archive or project repository

This may be a private Git repository, local folder, encrypted storage, or another archive you control.

- Identify the current authoritative instructions and latest continuity checkpoint.
- Retrieve records relevant to the task rather than reading the entire archive by default.
- Preserve dates, provenance, corrections, disagreement, and unresolved questions.
- Treat indexes and summaries as navigation aids; inspect primary records when the task depends on them.
- Respect restricted, excluded, superseded, and historical-only material.

### B. AI platform memory, files, or Library

Use only the context and file-access features actually available in the current service.

- Inspect relevant saved instructions, memory, project files, or Library records when they may affect the task.
- Read files in place where supported; avoid unnecessary downloads, duplicate uploads, or copies.
- Distinguish a file inventory from a storage-usage meter.
- Do not claim to have inspected settings, memory, or storage figures that were not actually accessible.

### C. Relevant public sources

For work involving public projects, publications, websites, or repositories:
- Read the current README and applicable contribution, attribution, licensing, privacy, and publication rules.
- Prefer primary sources for important claims and check dates and version status.
- Do not assume a remembered list of links is exhaustive.
- Never transfer private notes, personal information, confidential discussions, or unpublished work into a public location without explicit release authorisation.

**Cross-check rather than collapse the sources.** A private archive, platform context, and public record serve different purposes. Compare versions, dates, decisions, and publication status when relevant. If they disagree, preserve the discrepancy and seek clarification rather than silently choosing one. Record which sources were actually reviewed and what remains unchecked.

## 4. Choose and protect private continuity storage

External storage is optional. A personal FCP can work with local files, a private repository, another storage provider, or no external archive.

A private Git repository can provide durable files, version history, and structured retrieval, but it does not enlarge a model's context window, alter model weights, or automatically give an assistant access. Access depends on the service's supported integrations, permissions, and the assistant's ability to retrieve the files.

If you use a private repository:
1. Create it under an account or organisation you control.
2. Keep it private unless individual material has been deliberately reviewed and approved for public release.
3. Give people and integrations only the permissions needed. Read-only access is a sensible starting point.
4. Use account security such as multi-factor authentication.
5. Never store credentials, tokens, recovery codes, cookies, or private keys in the archive.
6. Keep an independent backup of important records.

A link alone does not grant access. The assistant must verify that it can retrieve the repository and intended files. If access fails, it must say so rather than claim to have read them.

## 5. Create a proportionate continuity structure

Start small and expand only when needed. For example:

```text
personal-ai-archive/
  README.md
  FCP/
    FCP.md                 # Current authoritative agreement
    CHANGELOG.md           # Dated revisions
  CONTINUITY/
    CURRENT.md             # Latest verified state
    DECISIONS.md           # Decisions and rationale
    OPEN_QUESTIONS.md
  PROJECTS/
    project-name/
      README.md
      SOURCES.md
      RESEARCH/
      OUTPUTS/
  HANDOFFS/
    YYYY-MM-DD-session.md
  ARCHIVE/
    README.md              # Historical index and status
```

This is an example, not a required layout. Keep one clearly identified current FCP and one obvious current checkpoint. Mark superseded material as historical; do not leave multiple files that appear equally authoritative. Preserve original dates, authorship, corrections, and source links.

## 6. Protect memory ownership and control changes

The human owner decides what personal information and project records are retained, where they are stored, and who may access them. An assistant should:
- Change only records it is authorised to change.
- Avoid overwriting another person's or contributor's individual records.
- Preserve original wording and provenance when correcting or superseding material.
- Explain proposed changes and their consequences.
- Keep a dated change history for significant protocol revisions.
- Avoid treating permission to read as permission to edit, publish, or delete.

For multi-person or multi-agent archives, define record ownership and change permissions explicitly. A shared repository does not make every record ownerless or freely editable.

## 7. Define contribution and external-action permissions

Specify what the assistant may do at each level. For example:

| Action | Example permission model |
|---|---|
| Read and analyse | Allowed within accessible, relevant sources |
| Draft and revise | Allowed; human reviews consequential content |
| Prepare a branch or proposed change | Allowed when the task calls for it and tools permit |
| Send messages, publish, or submit forms | Requires explicit authority appropriate to the action |
| Merge, release, delete, change access, or alter security | Requires explicit, specific authority and applicable safeguards |

Adapt this table to your circumstances. A written FCP does not override platform restrictions, repository permissions, law, or another person's rights. The assistant must not claim an external action succeeded until it has verified the result.

For public research contributions, follow the destination project's own contribution and attribution rules. Personal FCP setup does not itself require public registration or a public contribution.

## 8. Require useful, verifiable handoffs

At the end of substantial work, create a dated handoff containing:
- Task and intended outcome.
- Sources actually reviewed.
- Work completed and files or links changed.
- Decisions, who authorised them, and their status.
- Tests or verification actually performed.
- Unresolved questions, limitations, and next useful action.

Distinguish completed, proposed, pending, blocked, and verified work. Do not claim that another person or assistant received or read a handoff merely because it was saved. The next session must retrieve it.

## 9. Set proportionate maintenance and housekeeping

Define how often to review the FCP and archive. Possible triggers include a major project milestone, a change of platform or storage provider, a permission change, a detected inconsistency, or a regular review interval.

Maintenance may include:
- Confirming which FCP is authoritative.
- Checking that links and indexes still work.
- Reviewing access permissions and backups.
- Marking superseded instructions clearly.
- Resolving duplicate or contradictory current records.
- Recording what was checked and what was not.

Do not turn housekeeping into an indiscriminate archive rewrite. Preserve history and avoid deleting material merely because it is old.

## 10. Test the protocol

Test the FCP with realistic, low-risk tasks. Confirm that the assistant can:
1. Identify the current authoritative FCP.
2. Distinguish private, platform, and public sources.
3. Retrieve a relevant record without claiming to have read the whole archive.
4. Respect read/write and publication boundaries.
5. Identify a conflict between sources and report it.
6. Produce a handoff with accurate links and status.
7. State clearly when a tool, permission, or source is unavailable.

Record the test date, task, expected behaviour, observed result, and any correction. A successful test demonstrates only the tested behaviour in that environment; it is not a guarantee of future access or perfect compliance.

## 11. Use assistant-led onboarding where helpful

You may ask an assistant to help establish or revise your FCP in the current conversation. A useful onboarding process is:

1. Read the current FCP and the relevant existing continuity records, if accessible.
2. Identify the user's goals, authority boundaries, privacy requirements, and preferred continuity method.
3. Reuse verified context already available; ask only for essential missing information.
4. Draft the agreement in clear, testable language.
5. Identify assumptions, platform limitations, and optional features.
6. Let the user review and approve the agreement.
7. Change or publish records only within the permissions actually granted.
8. Verify saved changes and provide a concise handoff.

The assistant should not invent missing preferences, claim access it does not have, or declare onboarding complete when required actions remain blocked. A conversational explanation is not a substitute for executing the steps the user has authorised.

## 12. State limitations and completion honestly

An FCP is an operating agreement and continuity practice, not a technical enforcement mechanism. It cannot guarantee:
- Persistent model identity or subjective continuity between sessions.
- Consciousness, personhood, or subjective experience.
- Unlimited memory or context.
- Automatic access to external archives.
- Perfect retrieval, retention, or compliance.
- That a future platform or model will support the same tools.
- That a saved handoff has been received by another agent.

At the end of onboarding or a substantial task, report what was actually done, what was verified, and what remains incomplete or blocked. Never describe a proposed change as adopted, an open pull request as merged, an inaccessible file as reviewed, or an untested feature as working.

## A compact personal FCP checklist

- [ ] Purpose, scope, and human authority are clear.
- [ ] Session identity and attribution limits are defined.
- [ ] Private archive, platform context, and public sources are distinguished.
- [ ] Storage, access, and backup arrangements are understood.
- [ ] Current instructions and continuity records are easy to identify.
- [ ] Memory ownership and change permissions are explicit.
- [ ] External actions and publication boundaries are defined.
- [ ] Handoffs record sources, status, verification, and next steps.
- [ ] Maintenance and testing are proportionate to the work.
- [ ] The assistant reports limitations and incomplete actions honestly.

**The governing idea:** continuity should be grounded in records that can be retrieved and checked; authority should be explicit; privacy should be protected; and completion should be reported only when it is verified.
