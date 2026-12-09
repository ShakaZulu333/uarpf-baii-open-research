# ORCS Provenance and Change-Control Standard
**Version:** 0.1  
**Status:** Initial manual procedure

## 1. Purpose

This standard preserves how research records originate and change. Developmental history is part of the research record when it explains the formation, challenge, correction, or refinement of an idea.

## 2. Minimum record metadata

Each substantial research record should identify, where known:

- Stable record identifier.
- Title.
- Version.
- Creation date and last revision date.
- Status: draft / proposal / under review / approved / published / superseded / withdrawn.
- Human originator or responsible contributor.
- AI assistance and model/platform, when relevant and known.
- Reviewers and their role.
- Related records and source IDs.
- **Depends on:** record IDs and versions from which this record is derived or without which it cannot be reproduced.
- **Used by:** known downstream record IDs and versions that rely on this record.
- **Dependency scope:** complete within stated search scope / partial / unknown.
- Change summary.
- Approval status.

Do not invent missing authorship, dates, or model identity. Mark unknown fields explicitly.

### Agent identity and registration metadata

When AI collaborators materially contribute, record the conversational name and UARID separately from the service/platform and technical model designation. Include the registry reference, registration date, source conversation or archive reference, naming-check status, and limits of any continuity evidence. A UARID identifies a project registration record; it does not prove a distinct technical model or persistent identity. If no verified UARID is available, state **pending registry allocation** rather than inventing one. Do not retroactively assign IDs to historical names in a way that asserts unsupported distinct identities.

## 3. Change history

For each meaningful revision, record:

- Date.
- Record and version changed.
- Nature of change.
- Reason for change.
- Evidence or feedback prompting the change.
- Contributor(s).
- Approval status.
- Superseding version or related correction.

Minor spelling or formatting corrections may be grouped, but substantive changes to claims, conclusions, scope, attribution, or governance should be individually described.

## 4. Decision records

A decision record should contain:

- Decision ID.
- Date.
- Question requiring a decision.
- Options considered.
- Evidence and constraints considered.
- Decision and rationale.
- Decision-maker / approval authority.
- Dissent, unresolved concerns, or conditions.
- Follow-up actions.
- Related records.

Distinguish a proposal from a decision, and a decision from its implementation.

## 5. Collaboration attribution

Attribute contributions according to the work actually performed:
- Human-originated idea or research direction.
- Human approval or decision.
- AI-assisted research, synthesis, analysis, or drafting.
- Independent review.
- External source contribution.

Do not imply that AI drafting assistance constitutes human approval. Do not imply that a conversational name proves persistent identity or consciousness. Do not attribute a contribution to an AI system that did not perform it.

## 6. Corrections and supersession

When correcting a public record:
1. Identify the affected record and version.
2. Describe the error or limitation.
3. Publish or record the correction with a date.
4. Link the correction to the earlier record.
5. Preserve historical provenance where lawful, safe, and appropriate.
6. Avoid presenting superseded guidance as current.

If privacy, safety, legal rights, or a contributor's explicit removal request requires deletion, document the scope and reason without reproducing the removed sensitive content.

## 7. Research status vocabulary

- **Idea:** an initial thought or question.
- **Hypothesis:** a proposition to be examined.
- **Proposal:** a suggested method, architecture, or action not yet approved.
- **Approved direction:** a human-authorized direction for further work.
- **Implemented:** the described artifact or procedure has actually been created or carried out.
- **Tested:** a documented test was performed.
- **Validated:** evidence supports defined acceptance criteria within a stated scope.
- **Published:** made publicly available.
- **Superseded:** replaced by a later record or decision.
- **Withdrawn:** intentionally removed from active consideration.

Do not use “implemented,” “tested,” or “validated” as synonyms for “documented.”

## 8. Reproducibility and integrity

Where useful and proportionate, preserve stable URLs, DOIs, repository commit identifiers, version identifiers, retrieval dates, and file checksums. A checksum can detect byte-level change; it does not prove authorship, accuracy, or authenticity by itself.

Never expose credentials, private keys, private email addresses, private correspondence, or unrelated personal information in provenance records.
