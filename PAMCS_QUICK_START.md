# PAMCS and Research Continuity — Quick Start

**Purpose:** One short, repeatable entry point for a new UARPF/BAII working conversation. This guide complements, and does not replace, the First Conversation Protocol or the full governance policy.

## The five-step startup

1. **Orient:** Read `START_HERE.md` and this quick-start guide.
2. **Select the one current snapshot:** Read `CONTINUITY_SNAPSHOT_INDEX.md`. Retrieve only the exact file it designates. Never guess or fall back to an older snapshot.
3. **Verify privately:** If the owner authorizes decryption, use the local verifier at `tools/pamcs_verify.py`. It prompts for the key without echoing it, verifies AES-256-GCM authentication before decompression, validates JSON, and prints a limited project-context summary. It does not contact a network or modify repository files.
4. **Reconcile current state:** Read `FIRST_CONVERSATION_PROTOCOL.md`, the current privacy/publication governance document, `HUMAN_AI_RESEARCH_CONTINUITY_AND_KNOWLEDGE_TRANSFER_PRINCIPLE.md`, the current roadmap, and only the recent archive records relevant to the task. Check newer repository records against the snapshot; newer records may supersede old status notes.
5. **Report before working:** State the exact sources accessed, decryption/validation result, current decisions, changed or superseded information, open tasks, and inaccessible materials. Then proceed within the user's authorization.

## Key-handling rule

Prefer local decryption. Do not put a key in a repository, issue, commit, screenshot, shell command, command-line argument, or public record. The verifier uses a hidden interactive prompt. Avoid pasting keys into AI conversations when a local verification route is available. Never claim decryption succeeded unless authenticated decryption, decompression, and parsing all passed.

## What each layer is for

| Layer | Role |
|---|---|
| `START_HERE.md` | Human/AI orientation |
| `FIRST_CONVERSATION_PROTOCOL.md` | Full startup and governance procedure |
| `CONTINUITY_SNAPSHOT_INDEX.md` | Single authoritative pointer to the current encrypted snapshot |
| Encrypted PAMCS snapshot | Protected continuity payload |
| Dated developmental archive | Provenance, decisions, corrections, milestones |
| Core continuity summary | Compact, current orientation; links to detailed records |

Do not duplicate the full archive into the core summary. Keep stable decisions and current status in the summary; preserve detail in dated source records.

## Checkpoint routine

At a meaningful milestone, perform one coordinated checkpoint:

1. Save the working artifact.
2. Record the decision, evidence, corrections, provenance, and unresolved questions in a dated archive entry.
3. Update the concise continuity summary only if stable project context or current status changed.
4. Review privacy, attribution, links, and publication status.
5. If the continuity payload materially changed, create a **new append-only snapshot** with a fresh key; retain all historical snapshots.
6. Verify the new snapshot by decrypting it with its matching key before updating the public index.
7. Update the index only after verification and secure key custody are confirmed.
8. Report exactly what was saved, committed, verified, or left pending.

A review is not automatically a new snapshot. Use the adopted 10-day / three-to-five-milestone / major-change triggers in the refresh policy.

## Authorization boundaries

Reading and local verification do not authorize publication, deletion, release replacement, history rewriting, or changes to Zenodo. The human owner must explicitly approve public releases and any destructive repository operation. The existing requirement for the owner to review every ODT before v0.3 publication remains in force.

## Known limitations

This process reduces repeated discovery and prevents false success claims; it does not bypass model context limits, platform usage limits, repository permissions, or file-access restrictions. Local verification does not automatically transfer plaintext into an AI conversation. Share only the reviewed, relevant context needed for the next task.
