# ORCS Multi-Record Dependency and Correction Exercise

**Exercise ID:** ORCS-EXAMPLE-DEPENDENCY-001  
**Status:** Simulated procedural test; not research evidence  
**Date:** 8 December 2026  
**Purpose:** Test whether a correction to an upstream record can be traced through dependent calculations and summaries.

> All records, values, authors, source names, and events in this exercise are invented. The exercise tests a manual procedure only. It does not describe a real experiment, source, or finding.

## 1. Test question

When an upstream source record is corrected, can a contributor identify dependent calculations and summaries, update each affected record, preserve the old versions, and show that no known dependent record was silently left stale?

## 2. Synthetic record set — before correction

### ORCS-EX-DEP-SRC-001 — Synthetic source record

- **Version:** 0.1
- **Status:** Draft example
- **Synthetic source:** Invented Table A, row 1
- **Recorded value:** 100 centimetres
- **Unit:** centimetres
- **Provenance:** invented solely for this exercise
- **Verification:** no external source exists

### ORCS-EX-DEP-CALC-001 — Derived calculation

- **Version:** 0.1
- **Status:** Draft example
- **Depends on:** ORCS-EX-DEP-SRC-001 v0.1
- **Claim:** The sample length is 1.00 metre.
- **Calculation:** 100 cm ÷ 100 cm/m = 1.00 m

### ORCS-EX-DEP-SUM-001 — Summary statement

- **Version:** 0.1
- **Status:** Draft example
- **Depends on:** ORCS-EX-DEP-CALC-001 v0.1
- **Statement:** The sample length was approximately one metre.

## 3. Dependency map

```text
ORCS-EX-DEP-SRC-001 v0.1
          |
          v
ORCS-EX-DEP-CALC-001 v0.1
          |
          v
ORCS-EX-DEP-SUM-001 v0.1
```

The arrows mean “derived from” or “depends on,” not merely “related to.”

## 4. Injected correction

A fictional erratum to the fictional table states that the original entry should have been **120 centimetres**, not 100 centimetres.

- **Defect ID:** ORCS-EX-DEP-DEF-001
- **Severity:** Major, because the correction changes a derived quantity and its summary.
- **Trigger:** Synthetic erratum, invented for this test.
- **Containment:** Mark dependent records as requiring review; do not continue using the old derived result as current.
- **Important distinction:** The erratum is part of the simulation. It is not a real-world source or external correction.

## 5. Impact assessment

The contributor searches the ORCS record set for explicit dependency references and identifies:

1. ORCS-EX-DEP-CALC-001 depends directly on the corrected source record.
2. ORCS-EX-DEP-SUM-001 depends on the calculation record and is therefore transitively affected.
3. Any additional record referencing either dependent record must be checked. No additional dependent records are included in this bounded exercise.

**Impact result:** two downstream records identified; both require revision.

## 6. Corrected record versions

### ORCS-EX-DEP-SRC-001 — version 0.2

- **Corrected value:** 120 centimetres
- **Correction reason:** synthetic erratum to invented Table A
- **Prior version:** v0.1 retained as superseded history
- **Current status:** corrected example; synthetic only

### ORCS-EX-DEP-CALC-001 — version 0.2

- **Depends on:** ORCS-EX-DEP-SRC-001 v0.2
- **Correct calculation:** 120 cm ÷ 100 cm/m = 1.20 m
- **Corrected claim:** The sample length is 1.20 metres.
- **Prior version:** v0.1 marked superseded
- **Re-check:** arithmetic manually recalculated from the corrected synthetic input

### ORCS-EX-DEP-SUM-001 — version 0.2

- **Depends on:** ORCS-EX-DEP-CALC-001 v0.2
- **Corrected statement:** The sample length was approximately 1.2 metres.
- **Prior version:** v0.1 marked superseded
- **Re-check:** summary compared with the corrected calculation

## 7. Test execution record

| Check | Expected result | Observed result | Outcome |
|---|---|---|---|
| Identify direct dependency | Calculation record found | One direct dependent record identified | Pass |
| Identify transitive dependency | Summary record found | One transitive dependent record identified | Pass |
| Recalculate | 120 cm converts to 1.20 m | 120 ÷ 100 = 1.20 | Pass |
| Update summary | Summary reflects 1.20 m | Updated to approximately 1.2 m | Pass |
| Preserve history | Old versions remain identified | v0.1 versions marked superseded in this exercise | Pass |
| Trace dependency versions | New records point to corrected versions | v0.2 references recorded | Pass |
| Search for further dependents | Scope and search limits disclosed | Only this three-record synthetic set was searched | Limited |
| Independent review | Independent reproduction | Not performed; not required for this simulated procedural exercise | Not performed |

## 8. Defect and correction log

| ID | Record | Defect / change | Severity | Result |
|---|---|---|---|---|
| ORCS-EX-DEP-DEF-001 | Source v0.1 | Synthetic source value corrected from 100 cm to 120 cm | Major | Corrected source v0.2 |
| ORCS-EX-DEP-DEF-002 | Calculation v0.1 | Derived value updated from 1.00 m to 1.20 m | Major | Corrected calculation v0.2 |
| ORCS-EX-DEP-DEF-003 | Summary v0.1 | Summary updated from approximately 1 m to approximately 1.2 m | Major | Corrected summary v0.2 |

## 9. Acceptance assessment

**Passed within the bounded simulation:**
- The direct dependent calculation was identified.
- The transitive dependent summary was identified.
- Both downstream records were updated.
- The corrected calculation was reproducible from the synthetic input.
- Prior versions and correction reasons were retained in the exercise record.
- Dependency references were updated to the corrected versions.

**Not demonstrated:**
- Automatic dependency discovery or notifications.
- Completeness across a large repository.
- Cross-repository dependency detection.
- Concurrent edits or conflict resolution.
- Multi-contributor review.
- Independent review.
- Cryptographic integrity or immutable audit history.

## 10. Result and limitations

**Result:** Partial pass for a small, manually enumerated dependency chain.

This demonstrates that ORCS can describe and document a correction propagation procedure when dependencies are explicitly recorded and the search scope is small. It does not prove that a human or AI reviewer will find every dependency in a large archive. Manual dependency inventories can be incomplete.

For real research, every substantive record should include a “depends on” or “used by” relationship where practical. When the full dependency set is unknown, state that the impact assessment is bounded rather than claiming that all downstream effects were found.

**Review type:** Same-collaborator procedural check of the exercise; not independent review.  
**Approval:** Example only; no project publication approval implied.
