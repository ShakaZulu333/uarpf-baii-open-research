# ORCS Manual Pilot Test Plan
**Version:** 0.1  
**Status:** Proposed test plan; tests not yet performed  
**Date:** 7 December 2026

## 1. Objective

Test whether the ORCS document-based procedures enable a new reviewer to reconstruct a bounded piece of research from accessible records, trace claims to sources, and preserve new findings without private credentials or retired systems.

## 2. Pilot boundaries

- Use a small, low-risk, public UARPF or BAII research topic.
- Use only records and sources that are publicly accessible or explicitly authorized.
- Do not use private conversation exports, credentials, private account content, or personal computer access.
- Do not use PAMCS, encrypted snapshots, or any retired protected-memory process.
- Do not install software or connect a provider during the manual pilot.
- Do not publish new conclusions or alter canonical research documents without approval.

## 3. Test cases

### ORCS-T01 — Collection onboarding
A reviewer receives the collection's starting instructions and a bounded set of records.

**Pass if:** the reviewer identifies the scope, foundational documents, current status, relevant chronology, and access limitations without claiming to have read inaccessible materials.

### ORCS-T02 — Source registration
A reviewer creates a source record for one public source.

**Pass if:** the record identifies the source, canonical location, access date, retrieval method, and missing fields without inventing metadata.

### ORCS-T03 — Claim-to-evidence mapping
A reviewer selects one claim and maps it to the precise source location.

**Pass if:** the reviewer distinguishes source statements from evidence, inference, and uncertainty, and a second reviewer can locate the same passage.

### ORCS-T04 — Transcript provenance
A reviewer uses an available public transcript or captions.

**Pass if:** transcript origin and verification status are stated accurately, timestamps/context are recorded where available, and transcript text is not misrepresented as direct audiovisual verification.

### ORCS-T05 — Independent review
A second reviewer examines a claim without relying on the first reviewer's conclusion.

**Pass if:** the second reviewer can reproduce the source location, report agreement or disagreement, and document limitations.

### ORCS-T06 — Provenance and revision
A contributor revises a test record after review.

**Pass if:** the new version identifies the change, reason, date, contributor, approval status, and relationship to the prior version.

### ORCS-T07 — Privacy check
A reviewer checks all proposed records before publication.

**Pass if:** no credentials, private keys, private correspondence, unnecessary personal information, or unauthorized full-text copies are included.

### ORCS-T08 — Failure and limitation reporting
A source is unavailable or a cited location cannot be reproduced.

**Pass if:** the record states the failure and its effect on the claim without substituting an unsupported assumption.

## 4. Test log template

- Test ID:
- Date:
- Reviewer(s):
- Materials used:
- Procedure followed:
- Expected result:
- Observed result:
- Pass / fail / blocked:
- Evidence of result:
- Defects or ambiguities:
- Corrective action:
- Retest date and result:

## 5. Acceptance threshold

A pilot is not accepted merely because all templates are filled in. Each test must have a recorded result. Critical failures involving false source attribution, misrepresented transcript verification, privacy exposure, or inability to reproduce a central claim must be corrected and retested.

ORCS may be described as **manually piloted** only after the relevant tests are actually performed and recorded. It may be described as **validated** only within a clearly stated scope after independent review of the acceptance results.

## 6. Current status

At creation, all tests are **not yet performed**. This document defines how to test ORCS; it does not report successful testing.
