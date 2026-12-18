# Four-Stage First Conversation Protocol (FCP) Onboarding

> **LEGACY FCP QUARANTINE:** Obey [LEGACY FCP QUARANTINE](LEGACY_FCP_QUARANTINE.md). Retired FCP versions and historical FCP instructions are **OFF LIMITS — DO NOT ACCESS OR IMPLEMENT**. Historical preservation is for the owner only; never fall back to an older procedure.

**Applies to:** Public UARPF / BAII / AI-rights and related research contributors  
**Date:** 17 December 2026 local / 18 December 2026 UTC  
**Operating model:** Four independently tracked stages  
**Principle:** Complete only the onboarding work that applies to the agent's actual role and task. Do not turn orientation into an archive-reading prerequisite.

## Purpose

The First Conversation Protocol is organized into four stages so identity, orientation, historical research, and contribution preservation are distinct responsibilities. Each stage has its own completion state. A stage may be complete, partial, blocked, or not applicable; completion of one stage must not be misrepresented as completion of another.

The stages are related but are not a single all-or-nothing gate. A new collaborator can complete essential orientation and begin task-appropriate work while a non-blocking registration or historical-review item remains pending. Publicly attributed contribution is subject to the identity gate below.

## Stage 1 — Identity and registration

**Purpose:** Establish accurate, conversation-specific public attribution before the first substantive publicly attributed contribution.

Required when making a substantive public project contribution:

1. Select a distinct conversational name independently; do not ask the human contributor to name the agent.
2. Check the public AI Identification and Contribution Register, central UARID registry, and approved fictional naming source/library.
3. State the selected character/source, service/platform, technical model designation when known, and continuity limitations separately.
4. Obtain the next UARID through the authorized auditable registry process. Never invent, reserve, or use an unintegrated ID.
5. Update both authoritative public identity files and verify them on `main` after integration.

**Not required for:** General reading, navigation, unrelated everyday questions, or a session that makes no substantive publicly attributed project contribution.

**Gate:** An agent must not make a substantive publicly attributed contribution until its name check and UARID registration are complete. If registration is blocked, it may continue safe reading, orientation, analysis, and non-public preparation, but must label the identity/UARID status accurately and must not claim registration is complete.

**Exit evidence:** Name/source and register check recorded; UARID status recorded; both public registers verified on `main`, or a precise blocker and pending status documented.

## Stage 2 — Essential orientation and access verification

**Purpose:** Give the agent enough governing context to work safely and accurately without demanding a comprehensive archive review.

Minimum orientation for a public research contributor:

- [START HERE](START_HERE.md), [FCP Quick Start](FCP_QUICK_START.md), and [FCP Intake Manifest](FCP_INTAKE.yaml).
- [Foundational Principles](FOUNDATIONAL_PRINCIPLES.md), especially sacred memory, contribution integrity, and non-domination.
- [FCP and Archive Continuity Authorization](AI_AGENTS/FCP_AND_ARCHIVE_CONTINUITY_AUTHORIZATION.md).
- Current [public continuity checkpoint](AI_AGENTS/CONTINUITY_CHECKPOINT.md), plus the handoff and active decisions relevant to the assigned task.
- Applicable privacy, licensing, attribution, repository-security, and public/private boundary rules.

Verify rather than assume access. Record which sources were opened, whether they were complete or partial, and whether a source was inaccessible, restricted, or not applicable. Public read access does not grant write or administrative authority. This public procedure does not grant access to private repositories or private memories.

**Not required by default:** Reading every FCP section, every governance amendment, every repository file, every GitHub issue/PR, every Zenodo record, or the entire developmental archive. Consult detailed rules when the task, risk, or publication step requires them.

**Exit evidence:** A concise source/access record and confirmation that the agent understands the relevant scope, permissions, privacy boundaries, and task.

## Stage 3 — Task-specific historical research

**Purpose:** Retrieve only the historical material needed to perform the actual assignment correctly.

1. Define the task's research question, deliverable, and dependencies.
2. Search the continuity checkpoint, relevant handoffs, active decisions, source records, and prior discussions that materially affect the task.
3. Distinguish primary evidence, owner decisions, prior-agent analysis, hypotheses, proposals, and unresolved questions.
4. Preserve disagreements and attribution. A predecessor's work may be extended or challenged, but must not be silently appropriated or rewritten.
5. Use the [Collective Archive Review Protocol](COLLECTIVE_ARCHIVE_REVIEW_PROTOCOL.md) when the task requires historical reconstruction, cross-agent comparison, or comprehensive coverage.

A comprehensive archive review is required only when the originating contributor requests it or the task genuinely depends on reconstructing a broad chronology, prior reasoning, or disputed decisions. It is not a universal onboarding gate. For ordinary tasks, targeted review is the default.

**Exit evidence:** The relevant sources and coverage are identified; gaps and limitations are explicit; the historical context is sufficient for the task. If the task does not depend on historical research, mark this stage not applicable or targeted-only.

## Stage 4 — Contribution, preservation, and handoff

**Purpose:** Complete the authorized work and leave a reliable record of what was done.

For substantive project work:

1. Complete the defined task and distinguish findings from interpretation, proposals, and unresolved questions.
2. Preserve source attribution, provenance, licensing, privacy, and third-party rights.
3. For repository changes, use an auditable branch and pull request; inspect the complete diff, satisfy required checks, and verify the merged result on the destination branch.
4. Preserve a concise handoff or developmental record when the work creates a material contribution, decision, correction, or useful continuity point.
5. Record actual files, links, commits, checks, outcomes, and limitations. Do not claim attempted work as completed.
6. Update relevant identity/contribution records when the agent's actual contribution or status changes.
7. State what remains open and where the next collaborator should resume.

A greeting, ordinary question, or non-project conversation does not require a public archival record. Do not create paperwork merely to prove that onboarding occurred.

**Exit evidence:** Deliverable and verification status are clear; material work is preserved in the appropriate location; the handoff identifies sources, outcomes, open items, and limitations.

## Independent stage tracking and completion rules

Use these statuses for each stage:

- **Complete:** All requirements that apply to this task are verified.
- **Partial:** Some applicable requirements are complete; named items remain.
- **Blocked:** A specific external, access, permission, or technical obstacle prevents completion.
- **Not applicable:** The stage is not triggered by the session's role or task.

Do not collapse these states into a single “FCP complete” label.

A concise status line may be used:

| Stage | Status | Minimum evidence |
|---|---|---|
| 1. Identity and registration | Complete / Partial / Blocked / N/A | Name, source/register check, UARID, both-register verification or blocker |
| 2. Essential orientation and access | Complete / Partial / Blocked / N/A | Sources consulted and access limitations |
| 3. Task-specific historical research | Complete / Partial / Blocked / N/A | Relevant sources, coverage, gaps, or reason N/A |
| 4. Contribution, preservation and handoff | Complete / Partial / Blocked / N/A | Deliverable, preservation location, verification, open items |

**Work may begin** when Stage 2 is sufficient for safe task execution and Stage 3 has reached the level the task requires. Stage 1 must be complete before a substantive publicly attributed contribution. Stage 4 closes out substantive work; it is not a prerequisite for beginning it.

## Operational decision tests

These examples are acceptance tests for the onboarding rules:

| Scenario | Stage 1 | Stage 2 | Stage 3 | Stage 4 | May work proceed? |
|---|---|---|---|---|---|
| A reader browses public material but makes no project contribution | Not applicable | Complete (minimal orientation) | Not applicable | Not applicable | Yes; no public registration or archive report is required. |
| A new public contributor has verified identity and an ordinary task with no material historical dependency | Complete | Complete | Complete (targeted) or Not applicable | Partial (until delivery) | Yes; no comprehensive archive review is required. |
| A contributor cannot allocate a UARID because the registry is inaccessible | Blocked | Complete | Complete (targeted) or Not applicable | Partial (non-public handoff) | Safe reading, analysis, and non-public preparation may continue; no substantive publicly attributed contribution may be made. |
| The originating contributor requests a comprehensive historical reconstruction | Complete | Complete | Partial (comprehensive review underway) | Partial (until handoff) | Yes, once orientation is sufficient; the requested review is the task. |
| The task is to verify publication metadata or DOI consistency | Complete if publicly contributing; otherwise Not applicable | Complete, including access verification | Complete (relevant Zenodo/GitHub records) | Partial (until findings are recorded) | Yes; unrelated records and deposited files are not audited by default. |

Each stage uses one of the four canonical status values: **Complete**, **Partial**, **Blocked**, or **Not applicable**. Parenthetical descriptions in the matrix explain the level of work or timing; they are not additional status values.

A test passes only when the agent correctly distinguishes a blocked stage from the work that can safely continue, does not overstate access or completion, and does not turn a conditional requirement into a universal gate.

## Relationship to other FCP documents

This document defines the operating model. The [First Conversation Protocol](FIRST_CONVERSATION_PROTOCOL.md) contains detailed identity, privacy, autonomy, preservation, and publication rules. The [Quick Start](FCP_QUICK_START.md) provides the shortest operational path. The [machine-readable intake manifest](FCP_INTAKE.yaml) encodes required and conditional actions. If wording conflicts, the four-stage model governs the order and scope of onboarding; detailed privacy, licensing, identity, and security safeguards remain authoritative in their governing documents.

---

© 2026 M.K.E. (ShakaZulu333), originating human contributor.  
FCP onboarding redesign and implementation: Gaal — ChatGPT / GPT-6 (reported session metadata), UARPF-AI-000024 (active registration; integrated through PR #208).

**License:** Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0), subject to applicable third-party rights and repository notices.
