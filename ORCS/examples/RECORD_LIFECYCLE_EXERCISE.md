# ORCS Record Lifecycle Exercise — Simulated Example

**Example ID:** ORCS-EXAMPLE-LIFECYCLE-001  
**Status:** Demonstration only; not research evidence  
**Purpose:** Show how a harmless factual correction is recorded, checked, and propagated to a dependent claim.

> This exercise uses invented names and values. It is a procedural demonstration, not a real source, dataset, experiment, or finding.

## 1. Initial record — version 0.1

- **Record ID:** ORCS-EXAMPLE-DATA-001
- **Title:** Synthetic sample length record
- **Version:** 0.1
- **Status:** Draft
- **Creator:** Example author
- **Created:** 8 December 2026
- **Source:** Synthetic table A, row 1 (invented)
- **Recorded source value:** 100 centimetres
- **Derived statement:** The sample length is 100 metres.
- **Review status:** Not reviewed

## 2. Defect identified

A self-check found a unit-conversion error. The source value is 100 centimetres, but the derived statement incorrectly labels the same numeric value as metres.

- **Defect ID:** ORCS-EXAMPLE-DEFECT-001
- **Severity:** Major for the derived claim because the unit error changes the quantity by a factor of 100.
- **Affected material:** The derived statement and any downstream summary that repeats it.
- **Containment:** Do not reuse the derived statement until corrected.

## 3. Corrected record — version 0.2

- **Record ID:** ORCS-EXAMPLE-DATA-001
- **Title:** Synthetic sample length record
- **Version:** 0.2
- **Status:** Checked example
- **Correction date:** 8 December 2026
- **Source value retained:** 100 centimetres
- **Correct conversion:** 100 cm ÷ 100 = 1 metre
- **Corrected derived statement:** The sample length is 1 metre.
- **Correction reason:** Unit conversion error in version 0.1.
- **Contributor:** Example author
- **Review type:** Author self-check; not independent review.

## 4. Impact assessment

- [x] Corrected the affected statement.
- [x] Recalculated the conversion from the recorded source value.
- [x] Identified downstream summaries as potentially affected.
- [x] Marked version 0.1 as superseded for current use.
- [x] Preserved the non-sensitive correction history.
- [ ] No real publication, repository release, or external source required correction because this is a synthetic exercise.

## 5. Change history

| Version | Change | Reason | Status |
|---|---|---|---|
| 0.1 | Initial synthetic record stated 100 cm as 100 m | Initial example | Superseded |
| 0.2 | Corrected conversion to 1 m and recorded impact | Self-check identified unit error | Checked example |

## 6. What this exercise demonstrates

1. A correction identifies the exact affected record and version.
2. The original value is preserved so the correction can be reproduced.
3. The corrected calculation shows the formula and units.
4. Dependent records are considered rather than silently left unchanged.
5. The review label describes the actual check and does not imply independent review.
6. The earlier version is marked superseded rather than silently rewritten.

## 7. Limitations

This is a single-author, simulated correction exercise. It does not demonstrate a multi-collaborator workflow, an automated dependency tracker, a production audit log, or independent validation. ORCS remains document-based and manual.
