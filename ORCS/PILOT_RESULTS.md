# ORCS Manual Pilot Results — Updated Record

**Record ID:** ORCS-TEST-RESULTS-2026-001  
**Initial date:** 7 December 2026  
**Updated:** 8 December 2026  
**Status:** Limited manual tests completed; overall system not validated

## Test summary

| Test | Result | Evidence |
|---|---|---|
| ORCS-T01 — Collection onboarding | Partial pass | examples/ONBOARDING_REPORT_2026-12-07.md |
| ORCS-T02 — Source registration | Example and BAII pilot records created; external review pending | examples/SOURCE_RECORD_HARKT.md; pilots/BAII_BRAIN_AND_FRONTIER_ENERGY/SOURCE_RECORDS.md |
| ORCS-T03 — Claim-to-evidence mapping | Example and BAII pilot maps created; external review pending | examples/CLAIM_MAP_HARKT.md; pilots/BAII_BRAIN_AND_FRONTIER_ENERGY/CLAIM_MAP.md |
| ORCS-T04 — Transcript provenance | Partial pass: event metadata and minutes provenance recorded; video/caption acquisition not completed | pilots/BAII_VIDEO_TRANSCRIPT_PROVENANCE_001/README.md |
| ORCS-T05 — Independent review | Not passed / pending: same-collaborator second-pass verification completed, but no independent reviewer completed the protocol | pilots/BAII_BRAIN_AND_FRONTIER_ENERGY/SECOND_PASS_VERIFICATION_2026-12-08.md |
| ORCS-T06 — Provenance and revision | Partial exercise: second-pass changes and rationale documented; full controlled multi-collaborator revision exercise pending | pilots/BAII_BRAIN_AND_FRONTIER_ENERGY/SECOND_PASS_VERIFICATION_2026-12-08.md |
| ORCS-T07 — Privacy check | Preliminary limited pattern scan passed; full review pending | PRIVACY_SCAN_2026-12-07.md |
| ORCS-T08 — Failure reporting | Not performed as a controlled test; access failure documented in transcript pilot | pilots/BAII_VIDEO_TRANSCRIPT_PROVENANCE_001/README.md |

## Findings

1. The onboarding standard can be applied to a bounded set of public repository records.
2. The source record template supports explicit source identity, retrieval method, dates, access limits, and verification status.
3. The claim map can distinguish source statements, derived arithmetic, and methodological inference.
4. The transcript-provenance exercise distinguishes organizer-published event minutes from a verbatim transcript and refuses to invent timestamps.
5. The same-collaborator second pass reproduced the arithmetic and identified a source-list/wording inconsistency in the brain-power range. The correction and its provenance are recorded.
6. The tests continue to expose the need for external independent review and additional bounded exercises.

## Limitations

These are manual exercises by one AI assistant using selected public sources. The second pass is not independent review. The transcript test did not access or play the video and did not retrieve captions. No full archive audit, security audit, scientific validation, or automated software test has been performed. The overall ORCS system remains unvalidated.

## Next test milestone

A reviewer other than the original mapper should complete the BAII pilot review checklist, independently retrieve the sources, reproduce the values and calculations, and record any contrary evidence or corrections. Separately, an ordinary browser user can reproduce the video/caption access steps and determine whether platform captions are available; the record must identify the actual transcript type and source.

## Additional BAII evidence-mapping pilot

**ORCS-PILOT-BAII-ENERGY-001 — Human brain and Frontier supercomputer energy use**

- Five source records now cover whole-brain metabolic power, the brain-energy partitioning analysis, the Frontier operational-energy report, the Frontier architecture presentation, and a separate published 10–20 W estimate.
- Five claims mapped, including the broad brain-power range, Frontier operational power, the 21 MW/EF unit clarification, methodological limits of direct comparison, and derived ratios.
- Same-collaborator second-pass verification completed; arithmetic reproduced and wording/source-list inconsistency corrected.
- Independent review checklist prepared; no external independent review has yet been completed.
- The comparison remains limited to power magnitudes. It does not establish equivalent tasks, intelligence, or energy efficiency for equivalent cognitive work.

See [the BAII energy pilot folder](pilots/BAII_BRAIN_AND_FRONTIER_ENERGY/README.md), [second-pass verification](pilots/BAII_BRAIN_AND_FRONTIER_ENERGY/SECOND_PASS_VERIFICATION_2026-12-08.md), and [video/transcript provenance pilot](pilots/BAII_VIDEO_TRANSCRIPT_PROVENANCE_001/README.md).
