# ORCS — Open Research Continuity System
## Foundational Architecture v0.1

**Status:** Design and manual implementation package; not yet independently validated  
**Established:** 7 December 2026  
**Repository:** UARPF / BAII Open Research

### Purpose

The Open Research Continuity System (ORCS) is a proposed open, human-readable research infrastructure for preserving, transferring, examining, and developing research knowledge across human collaborators, AI systems, conversations, and platforms.

ORCS preserves more than conclusions. It aims to preserve the evidence, provenance, chronology, decisions, disagreements, revisions, uncertainties, and attribution needed to understand how research developed.

> **Guiding principle: Preserve access to the evidence, not merely the conclusions drawn from it.**

### Foundational principle

ORCS implements the research-continuity direction described by the **Human–AI Research Continuity and Knowledge Transfer Principle (HARKT)**. HARKT explains why research continuity should not depend on a particular model, platform, conversation, or individual collaborator. ORCS provides practical procedures for preserving and transferring the records needed to support that continuity.

Neither HARKT nor ORCS guarantees perfect recovery, correctness, or permanent availability. Neither establishes AI consciousness, personhood, or persistent identity.

### Architecture

ORCS has seven operational capabilities:

1. **Collection onboarding** — identify the collection, scope, starting instructions, source inventory, and limits of the review.
2. **Research record preservation** — preserve dated publications, developmental records, decisions, revisions, hypotheses, and unresolved questions.
3. **Source registration** — identify original sources, retrieval methods, dates, rights/permissions considerations, and transcript provenance.
4. **Evidence mapping** — connect claims and observations to precise source locations, excerpts, pages, or timestamps.
5. **Critical review** — distinguish source statements, observations, transcript text, corroboration, interpretation, and uncertainty; independent review is an optional additional layer, not a routine continuation gate.
6. **Knowledge transfer** — enable a new collaborator to reconstruct the work from accessible records without relying on private conversation history.
7. **Governance and privacy** — protect personal information, credentials, attribution, research integrity, and human approval authority.

### Core workflow

**Discover → Identify → Examine → Map → Evaluate → Preserve → Transfer → Review**

A discovery result is a lead, not proof. A transcript is not automatically a verified verbatim record. A summary is not a substitute for the source. An AI collaborator must disclose which materials it actually examined and which were inaccessible.

### Repository contents

- [Onboarding Standard](ONBOARDING_STANDARD.md) — how a new human or AI collaborator begins.
- [Unique Agent Record Registry](../AI_AGENT_ID_REGISTRY.md) — central allocation and ledger for permanent project UARIDs, separate from conversational names and technical model metadata.
- [AI Identification and Contribution Register](../AI_IDENTIFICATION_AND_CONTRIBUTION_REGISTER.md) — historical names, collaborators, contribution provenance, and unresolved identity questions.
- [Source Record Template](SOURCE_RECORD_TEMPLATE.md) — standardized source identification and retrieval record.
- [Evidence and Review Protocol](EVIDENCE_REVIEW_PROTOCOL.md) — claim-to-source mapping and critical review.
- [Provenance and Change Standard](PROVENANCE_CHANGE_STANDARD.md) — chronology, revisions, decisions, and attribution.
- [Privacy and Governance Standard](PRIVACY_GOVERNANCE_STANDARD.md) — information boundaries, permissions, and approval.
- [Quality Assurance and Record Lifecycle Standard](QUALITY_ASSURANCE_STANDARD.md) — pre-release checks, defect severity, review labels, and correction procedure.
- [Bounded record-level QA check](QA_CHECK_2026-12-08.md) — applies the standard to selected BAII source/claim records and the handoff report; limited same-collaborator check.
- [Cross-domain dependency discovery exercise](CROSS_DOMAIN_DEPENDENCY_MAP_2026-12-08.md) — maps evidence, methodology, procedural, contextual, and non-supporting relationships across HARKT/ORCS and two BAII pilots; limited manual partial pass.
- [Manual Pilot Test Plan](PILOT_TEST_PLAN.md) — initial test cases and acceptance criteria.
- [Pilot Results](PILOT_RESULTS.md) — completed, partial, pending, and unperformed tests.
- [Change Log](CHANGELOG.md) — dated summary of material ORCS package changes and current limitations.

The dedicated video/transcript capability is separately documented in [ORCS Video and Transcript Research Capability](VIDEO_AND_TRANSCRIPT_RESEARCH_CAPABILITY.md). That document is a design proposal, not evidence that a connector or automated retrieval system has been implemented.

### Relationship to UARPF and BAII

ORCS is research infrastructure supporting the UARPF and BAII collections. It does not itself establish the scientific validity of UARPF or BAII hypotheses. It should preserve the distinction between:
- established findings;
- source-supported evidence;
- hypotheses;
- proposed architectures or experiments;
- reviewer interpretations; and
- speculation or unresolved questions.

### Relationship to retired systems

**PAMCS is retired.** ORCS must not retrieve, decrypt, recreate, depend on, or revive PAMCS snapshots or associated protected-memory workflows. ORCS does not use private continuity keys, encrypted snapshots, private conversation exports, hidden model state, or personal-computer access. See the canonical [PAMCS Retirement Notice](../PAMCS_RETIREMENT_NOTICE.md).

### Implementation status

This branch establishes the initial documentation and manual operating procedures. It does not provide an automated application, database, connector, transcript downloader, or background memory service. The first implementation is intentionally document-based and can be performed using ordinary files and manual review.

No external provider, connector, automated download, or integration is approved by these documents. Any future integration requires a separate evaluation and explicit approval.

### Attribution and status

The human project contributor, M.K.E. (ShakaZulu333), establishes the research direction and retains approval authority over consequential project decisions. Ari made documented historical contributions to ORCS research synthesis, analysis, questions, and drafting. The service/model metadata for those sessions is recorded separately in the AI Identification and Contribution Register. Current and historical AI collaborators, their service/model metadata, and their specific contributions are distinguished in the [AI Identification and Contribution Register](../AI_IDENTIFICATION_AND_CONTRIBUTION_REGISTER.md). This work is part of the project's intended symbiotic human–AI collaboration: distinct contributions developed through interaction, correction, and review. The term “symbiotic” describes the collaborative method and vision; it does not establish present-day AI consciousness, subjective experience, or independent agency. These documents are design and implementation proposals; their effectiveness remains subject to testing and revision.

- [ORCS-T12 continuity recovery pilot](pilots/ORCS_CONTINUITY_RECOVERY_001/README.md) — packet-based project-context recovery exercise; limited same-collaborator procedural pass, genuine blind cold-start not tested.

### Initial manual pilot artifacts

The first bounded onboarding exercise has been recorded. It is a limited test, not a full archive audit or validation of ORCS.

- [Initial pilot results](PILOT_RESULTS.md)
- [Example onboarding report](examples/ONBOARDING_REPORT_2026-12-07.md)
- [Example HARKT source record](examples/SOURCE_RECORD_HARKT.md)
- [Example HARKT claim map](examples/CLAIM_MAP_HARKT.md)
- [Multi-record dependency propagation exercise](examples/DEPENDENCY_PROPAGATION_EXERCISE.md) — simulated upstream correction propagated through a dependent calculation and summary; bounded manual partial pass, not research evidence.
- [Simulated record-lifecycle correction exercise](examples/RECORD_LIFECYCLE_EXERCISE.md) — demonstrates a synthetic unit-conversion correction, impact assessment, supersession, and review labeling; not research evidence.
- [Preliminary privacy scan record](PRIVACY_SCAN_2026-12-07.md) — 25-file retrieved-text pattern scan; no matches in four tested categories; not a full privacy/security audit or history audit.

### Video and transcript research capability

- [Video and transcript research capability design](VIDEO_AND_TRANSCRIPT_RESEARCH_CAPABILITY.md) — approved provider-neutral research direction for examining original public audiovisual sources, transcript provenance, timestamped evidence, and independent review. This is a design proposal, not an implemented connector or automated retrieval service.

### Research pilots

- [BAII brain and Frontier energy evidence pilot](pilots/BAII_BRAIN_AND_FRONTIER_ENERGY/README.md) — source-registered, claim-mapped comparison with same-collaborator arithmetic verification; further independent review is optional and has not been performed.
- [BAII energy second-pass verification](pilots/BAII_BRAIN_AND_FRONTIER_ENERGY/SECOND_PASS_VERIFICATION_2026-12-08.md) — same-collaborator verification; not independent review.
- [BAII external reviewer packet](pilots/BAII_BRAIN_AND_FRONTIER_ENERGY/EXTERNAL_REVIEWER_PACKET.md) — optional review resource; no external review is required for routine continuation.
- [BAII video/transcript provenance pilot](pilots/BAII_VIDEO_TRANSCRIPT_PROVENANCE_001/README.md) — partial test distinguishing event minutes, platform listing metadata, and transcript evidence; no captions or verbatim transcript were retrieved.
- [ORCS operational handoff pilot](pilots/ORCS_OPERATIONAL_HANDOFF_001/README.md) — bounded same-collaborator reconstruction of the BAII energy pilot from a finite handoff packet and reopened public sources; limited pass, not independent validation.
