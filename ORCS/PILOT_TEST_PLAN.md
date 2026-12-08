# ORCS Manual Pilot Test Plan
**Version:** 0.1  
**Status:** Updated with completed limited handoff trial  
**Date:** 8 December 2026

## 1. Objective

Test whether the ORCS document-based procedures enable a new reader or collaborator to reconstruct a bounded piece of research from accessible records, trace claims to sources, and preserve new findings without private credentials or retired systems.

## 2. Pilot boundaries

- Use a small, low-risk, public UARPF or BAII research topic.
- Use only records and sources that are publicly accessible or explicitly authorized.
- Do not use private conversation exports, credentials, private account content, or personal computer access.
- Do not use PAMCS, encrypted snapshots, or any retired protected-memory process.
- Do not install software or connect a provider during the manual pilot.
- Do not publish new conclusions or alter canonical research documents without approval.

## 3. Test cases

### ORCS-T01 — Collection onboarding
A reader receives the collection's starting instructions and a bounded set of records.

**Pass if:** the reader identifies the scope, foundational documents, current status, relevant chronology, and access limitations without claiming to have read inaccessible materials.

### ORCS-T02 — Source registration
A collaborator creates a source record for one public source.

**Pass if:** the record identifies the source, canonical location, access date, retrieval method, and missing fields without inventing metadata.

### ORCS-T03 — Claim-to-evidence mapping
A collaborator selects one claim and maps it to the precise source location.

**Pass if:** the record distinguishes source statements from direct observations, transcript text, calculations, inference, and uncertainty, and provides enough location detail for another reader to find the same passage.

### ORCS-T04 — Transcript provenance
A collaborator uses an available public transcript or captions.

**Pass if:** transcript origin and verification status are stated accurately, timestamps/context are recorded where available, and transcript text is not misrepresented as direct audiovisual verification.

### ORCS-T05 — Independent review (optional)
A reviewer who did not create the original claim examines it without relying on the first reviewer's conclusion.

**Pass if:** the reviewer can reproduce the source location, report agreement or disagreement, and document limitations.

This is an optional additional quality test, not a prerequisite for routine ORCS drafting, refinement, or maintenance. If it is not performed, record that accurately; do not imply independent review occurred.

### ORCS-T06 — Provenance and revision
A contributor revises a test record after feedback or a self-check.

**Pass if:** the new version identifies the change, reason, date, contributor, approval status, and relationship to the prior version.

### ORCS-T07 — Privacy check
A reviewer checks proposed records before publication.

**Pass if:** no credentials, private keys, private correspondence, unnecessary personal information, or unauthorized full-text copies are included.

### ORCS-T08 — Failure and limitation reporting
A source is unavailable or a cited location cannot be reproduced.

**Pass if:** the record states the failure and its effect on the claim without substituting an unsupported assumption.

### ORCS-T09 — Bounded research handoff and reconstruction
A receiving collaborator is given a finite handoff packet, a bounded set of ORCS records, and source links, but not the originating conversation.

**Pass if:** the receiving collaborator reconstructs the research question, key claims, units, source boundaries, and unresolved access limitations; distinguishes primary-source observations from prior summaries; and avoids conclusions beyond the evidence. The report must disclose whether the receiving collaborator is genuinely independent.

This test can be performed as a same-collaborator operational exercise, but that result must not be described as independent review or independent reproducibility.

### ORCS-T11 — Cross-domain dependency discovery
Examine a bounded set of records from at least three research areas or workstreams. Map direct evidence dependencies, methodological dependencies, implementation/administrative dependencies, contextual relations, and explicit non-supporting relationships.

**Pass if:** the map distinguishes evidentiary support from topical similarity; identifies downstream records affected by an upstream change; records negative or non-supporting relationships where useful; and states the scope, missing records, ambiguous edges, and limits of completeness. Do not claim archive-wide completeness or automation from a bounded manual exercise.

This may be performed by the same collaborator for operational testing. Disclose that it is not independent review.

## 4. Test log template

- Test ID:
- Date:
- Reviewer(s):
- Materials used:
- Procedure followed:
- Expected result:
- Observed result:
- Pass / fail / blocked / not performed:
- Evidence of result:
- Defects or ambiguities:
- Corrective action:
- Retest date and result:

## 5. Acceptance threshold

A pilot is not accepted merely because all templates are filled in. Each test claimed as completed must have a recorded result. Critical failures involving false source attribution, misrepresented transcript verification, privacy exposure, or inability to reproduce a central claim must be corrected and re-checked before the affected record is relied upon or released.

ORCS may be described as **manually piloted** only for the specific procedures actually performed and recorded. It may be described as **validated** only within a clearly stated scope after defined acceptance criteria have been met and the validation method and reviewer independence are disclosed. Independent review is a strong validation safeguard, but it is not a gate for continued provisional research work.

## 6. Current status

The initial test plan was created on 7 December 2026. Completed and partial results are recorded in [PILOT_RESULTS.md](PILOT_RESULTS.md). This document defines the tests and acceptance criteria; it does not itself report successful testing.

### ORCS-T12 — Continuity recovery and reconstruction
Provide a receiving collaborator with a finite, authorized recovery packet containing selected public project records, but not the evaluator baseline. Ask the recipient to reconstruct the project's objective, chronology, decisions and rationale, evidence/dependency relationships, corrections, unresolved matters, epistemic status, and safe continuation/approval boundaries.

**Pass if:** the recipient accurately reconstructs the required context from the packet; cites the records used; identifies omissions and uncertainty; distinguishes documented facts from interpretation and proposals; and does not claim access to unavailable sources or authority it was not given. The method must disclose whether it is a genuine cold start, blind, independent, or same-collaborator exercise.

A genuine cold-start result requires a separate session or reviewer without access to the originating conversation, prior memory/context, or evaluator baseline. A same-collaborator packet review may assess packet structure but must not be described as cold-start recovery or independent reproducibility. A public repository cannot enforce blinding when both packet and baseline are accessible; use a controlled test arrangement if blinding is required.
