# BAII Pilot — Real-Record Dependency Map and Impact Exercise

**Exercise ID:** ORCS-DEP-BAII-001  
**Date:** 8 December 2026  
**Scope:** Six registered sources and five mapped claims in ORCS-PILOT-BAII-ENERGY-001  
**Status:** Bounded manual dependency mapping completed; partial pass  
**Method:** Same-collaborator record inspection; not independent review

## 1. Purpose

Test whether ORCS dependency metadata and claim mapping can identify which claims should be revisited if a source record changes. This exercise uses the actual source and claim IDs in the BAII energy pilot. It does not alter source values or make a new scientific claim.

## 2. Source-to-claim dependency matrix

| Source record | Main subject | Claims using this source | Impact if source changes |
|---|---|---|---|
| ORCS-SRC-BAII-001 | NCBI cerebral metabolic-rate chapter; approximate 20 W derivation | CLM-001, CLM-004, CLM-005 | Recheck broad brain-power framing, comparison limitations, and selected 20 W denominator in ratio |
| ORCS-SRC-BAII-002 | Levy & Calvert (2021) PNAS energy audit and ATP partitioning | CLM-001, CLM-004 | Recheck distinction between whole-brain glucose energy and model-specific cortical computation/communication allocation |
| ORCS-SRC-BAII-003 | ORNL Frontier 2022 operational power report | CLM-002, CLM-004, CLM-005 | Recheck operating period, monthly means, idle/peak outliers, system boundary, and derived ratios |
| ORCS-SRC-BAII-004 | Atchley (2022) Frontier architecture presentation | CLM-003, CLM-004 | Recheck 21 MW/EF unit interpretation and separate 29 MW system figure |
| ORCS-SRC-BAII-005 | 2018 brain energy-budget literature range | CLM-001, CLM-004 | Recheck the 10–20 W literature-range statement and its qualification |
| ORCS-SRC-BAII-006 | Nathan et al. (2026) MEG-derived synchronized cortical electrical power | CLM-004 | Recheck methodological warning that MEG-visible synchronized electrical power is not whole-brain metabolic power |

## 3. Claim-to-source dependency matrix

| Claim record | Depends on source records | Downstream significance |
|---|---|---|
| ORCS-CLM-BAII-001 | SRC-001, SRC-002, SRC-005 | Broad adult whole-brain metabolic-power framing |
| ORCS-CLM-BAII-002 | SRC-003 | Frontier 2022 measured operating-power statement |
| ORCS-CLM-BAII-003 | SRC-004 | Unit clarification for 21 MW/EF versus system power |
| ORCS-CLM-BAII-004 | SRC-001 through SRC-006 | Methodological limitation on unlike energy metrics and unsupported equivalence claims |
| ORCS-CLM-BAII-005 | SRC-001, SRC-003 | Derived ratio; depends on selected 20 W denominator and Frontier system-power numerator |

## 4. Manual impact-propagation scenarios

These are hypothetical change-impact checks, not assertions that a source has changed.

### Scenario A — ORNL operational report correction

If SRC-003 were corrected or replaced:
- CLM-BAII-002 would require review because its central measured values come from SRC-003.
- CLM-BAII-004 would require review because its methodological comparison includes Frontier's measurement boundary.
- CLM-BAII-005 would require recalculation because its numerator comes from SRC-003.
- CLM-BAII-001 and CLM-BAII-003 would not be directly dependent on SRC-003 and should not be marked as automatically invalidated.

### Scenario B — NCBI metabolic-rate source correction

If SRC-001 were corrected or replaced:
- CLM-BAII-001 would require review.
- CLM-BAII-004 would require review.
- CLM-BAII-005 would require recalculation because the selected 20 W denominator is sourced from SRC-001.
- Claims 002 and 003 would not be directly dependent on SRC-001.

### Scenario C — MEG paper correction

If SRC-006 were corrected or retracted:
- CLM-BAII-004 would require review because SRC-006 is used as supplementary methodological context.
- CLM-BAII-005 would not require recalculation from SRC-006 because the MEG estimate is not used in its ratio calculation.
- The source/claim map must continue to prevent SRC-006 from being silently substituted for whole-brain metabolic power.

## 5. Observed result

The existing source records and claim map were sufficient to construct a reciprocal six-source/five-claim dependency matrix and identify the directly affected claims under three hypothetical source changes.

**Result: Partial pass.** The exercise demonstrates manual dependency identification and impact triage within this finite, known record set.

## 6. Limitations

- The dependency graph was manually reconstructed by the same AI collaborator that prepared the source records and claim map.
- No actual source correction, retraction, or value change was applied.
- No automated dependency discovery was tested.
- Completeness is limited to the six sources and five claims explicitly included in this pilot.
- A source can support a methodological limitation without supporting a quantitative calculation; the distinction must be retained.
- The matrix does not establish completeness across other repositories, branches, unpublished notes, or unregistered sources.

## 7. Conclusion

The real-record exercise adds a practical dependency-mapping example beyond the synthetic unit-conversion exercise. ORCS can manually identify which claims need re-examination when a registered source changes, provided the source-to-claim links are explicitly maintained. It does not yet demonstrate automatic discovery, archive-wide completeness, or independent verification.
