# ORCS Quality Assurance and Record Lifecycle Standard

**Version:** 0.1  
**Status:** Proposed operating standard for manual ORCS records  
**Applies to:** Research records, source records, claim maps, developmental archives, pilot reports, and future ORCS tooling

## 1. Purpose and governing rule

This standard defines a lightweight, repeatable quality-control process for ORCS records. Its purpose is not to make every record elaborate. It is to make each record understandable, traceable, appropriately qualified, and safe to reuse.

**Core rule: a record must never claim a stronger status than its evidence and review history support.**

Quality assurance is continuous and may be performed by the originating contributor, an AI collaborator, or another reviewer. The identity and independence of each reviewer must be stated accurately. Independent review is valuable where proportionate, but it is not a universal prerequisite for continuing research or maintaining a draft record.

## 2. Quality dimensions

Assess each substantial record against the dimensions relevant to its purpose:

1. **Identity:** stable identifier, title, record type, version, date, and status are clear.
2. **Source traceability:** cited sources resolve to the intended source and relevant locations are specific enough to find.
3. **Provenance:** origin, retrieval method, transformations, contributors, and material changes are recorded where relevant.
4. **Claim discipline:** facts, source statements, observations, calculations, interpretations, hypotheses, proposals, and speculation are not conflated.
5. **Reproducibility:** another reader has enough information to repeat the stated lookup, calculation, or procedure within the stated limits.
6. **Uncertainty:** missing, conflicting, inaccessible, stale, or unverified information is disclosed.
7. **Privacy and rights:** the record contains only necessary information and respects authorization, copyright, license, and access restrictions.
8. **Attribution:** human decisions, AI assistance, source contributions, and review roles are accurately distinguished.
9. **Version integrity:** changes are traceable and links to superseded records are maintained where safe and appropriate.
10. **Usability:** a new reader can understand the purpose, scope, status, and next action without relying on private conversation history.

Not every dimension applies equally to every artifact. Mark a dimension “not applicable” with a short reason rather than silently omitting a material concern.

## 3. Record lifecycle

Use the following lifecycle as a default. A record may move backward when corrections are needed.

- **Proposed:** a need or outline has been identified; content is not yet ready for use.
- **Draft:** content is being assembled; claims and fields may be incomplete.
- **Ready for check:** the author believes the record is complete enough for a defined quality check.
- **Checked:** specified checks were performed and their scope is recorded. This does not mean independently reviewed or scientifically validated.
- **Approved:** the designated human approval authority has approved the stated use or release.
- **Published:** the approved artifact has been made publicly available.
- **Superseded:** a later record replaces it for current use; retain a safe historical link where appropriate.
- **Withdrawn:** the record is no longer relied upon; document the reason without reproducing removed sensitive content.

A record can be checked but not approved, approved but not published, or published with disclosed limitations. Status must describe the actual artifact, not the intended next step.

## 4. Minimum pre-release checklist

Before a substantial record is shared or published, confirm:

- [ ] Title, stable ID (where appropriate), date, version, and status are present.
- [ ] Scope and exclusions are explicit.
- [ ] Every material factual claim has a source or is clearly labeled as contributor-reported, inferred, or unresolved.
- [ ] Citations identify the relevant page, section, figure, table, paragraph, timestamp, or dataset field when available.
- [ ] Quotations are accurate, proportionate, and permitted; paraphrases do not distort source meaning.
- [ ] Calculations show inputs, units, formula, and rounding.
- [ ] Source retrieval failures and unexamined materials are disclosed.
- [ ] Transcript, OCR, machine-generated, or extracted text has its origin and verification status stated.
- [ ] Limitations and material counterevidence are recorded.
- [ ] Attribution and review independence are accurate.
- [ ] Privacy, permissions, copyright, and license have been considered.
- [ ] Changes from the prior version and approval status are recorded.
- [ ] Links and file references point to the intended artifacts.

A checklist is evidence of a check only when the check was actually performed. Do not tick items based on intention.

## 5. Defect severity and response

Classify identified defects so that correction effort is proportionate.

- **Critical:** credential or sensitive-data exposure; unauthorized publication; fabricated source or quotation; material false attribution; or a claim presented as verified when the source was not examined. Stop release or distribution, contain the issue, and correct before further use.
- **Major:** material factual error; incorrect source location; calculation error affecting a conclusion; misleading transcript status; missing qualification that changes interpretation; or broken provenance for a central claim. Correct and re-check the affected material before relying on it.
- **Minor:** non-substantive typo, formatting defect, broken nonessential link, or metadata omission that does not alter interpretation. Correct in the next appropriate revision and log if useful.
- **Enhancement:** a clarity, usability, or discoverability improvement that does not indicate the current record is wrong. Add to the improvement backlog.

If severity is uncertain, use the higher plausible category until assessed. Never hide a substantive correction inside a cosmetic edit.

## 6. Review and independence labels

Use explicit labels:

- **Author self-check:** the originating author checks their own work.
- **Same-collaborator second pass:** the same person or AI system re-examines the work in a separate pass. Useful for catching errors, but not independent review.
- **Cross-collaborator review:** a different collaborator examines the record; disclose relevant shared context or dependencies.
- **Independent review:** a reviewer not responsible for producing the reviewed claim or analysis examines the source and method independently. Disclose any material conflicts or prior involvement.
- **Not reviewed:** no substantive review has been performed.

A review label must identify the reviewed scope, date, reviewer role, method, outcome, and limitations. Do not use “peer reviewed,” “independently verified,” or “validated” as generic synonyms for a second pass.

Independent review is an optional quality layer, not a gate for routine drafting, iterative improvement, or continuation of an explicitly provisional research record. A project may set stricter requirements for a particular high-stakes claim or publication.

## 7. Correction and version procedure

For a substantive correction:

1. Identify the record, version, and affected claim or section.
2. Describe the defect without repeating sensitive material.
3. Record the correction, date, reason, and responsible contributor.
4. Identify affected dependent records, calculations, summaries, or links using explicit dependency references and a documented search scope.
5. Update each affected downstream record or mark it blocked pending correction. Record transitive dependencies, not only direct links.
6. Re-check the corrected scope and the downstream records.
6. Update status and version.
7. Link the correction to the superseded version where lawful and safe.
8. Record any remaining uncertainty.

Do not rewrite the historical record to imply that the corrected version existed earlier. For privacy or safety removals, preserve only a non-sensitive explanation and do not retain the removed content in the correction log.

## 8. Reproducibility notes

For calculations, record input values, units, formula, conversion factors, rounding, and source locations. For procedural tests, record environment, version, steps, expected result, observed result, and failures. For source reviews, record the access date and exact material examined.

A checksum supports detection of byte-level change but does not by itself establish authorship, correctness, or authenticity. A stable URL does not guarantee future availability. A successful page load does not prove that every linked document or embedded resource was examined.

## 9. Quality record template

- **Record ID / title / version:**
- **Scope checked:**
- **Date:**
- **Checker(s) and roles:**
- **Review type:** self-check / same-collaborator second pass / cross-collaborator / independent / not reviewed
- **Dimensions checked:**
- **Sources and locations examined:**
- **Checks actually performed:**
- **Defects:** none found / listed below / not assessed
- **Severity:** critical / major / minor / enhancement / not applicable
- **Corrections made or required:**
- **Unresolved limitations:**
- **Approval status:**
- **Result:** ready for next step / revise and re-check / blocked / limited use only

## 10. Relationship to external standards

ORCS adopts compatible ideas from the FAIR principles (findability, accessibility, interoperability, and reusability), W3C provenance concepts, and data-on-the-Web best practices. This is an ORCS-specific manual adaptation, not a claim of formal FAIR compliance, W3C PROV conformance, certification, or standards-body endorsement.

Useful references:
- [FAIR principles overview — GO FAIR](https://www.go-fair.org/fair-principles/)
- [W3C PROV Overview](https://www.w3.org/TR/prov-overview/)
- [W3C Data on the Web Best Practices](https://www.w3.org/TR/dwbp/)

## 11. Current implementation limits

This is a document-based manual standard. It does not provide automated validation, access control, audit logging, cryptographic signing, continuous monitoring, or a guarantee of preservation. Those capabilities would require separate design, threat assessment, implementation, and human approval.
