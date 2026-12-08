# ORCS Manual Pilot Results — Updated Record

**Record ID:** ORCS-TEST-RESULTS-2026-001  
**Initial date:** 7 December 2026  
**Updated:** 8 December 2026  
**Status:** Limited manual tests completed; overall system not validated

## Test summary

| Test | Result | Evidence |
|---|---|---|
| ORCS-T01 — Collection onboarding | Partial pass | examples/ONBOARDING_REPORT_2026-12-07.md |
| ORCS-T02 — Source registration | Example and BAII pilot source records created; same-collaborator review only | examples/SOURCE_RECORD_HARKT.md; pilots/BAII_BRAIN_AND_FRONTIER_ENERGY/SOURCE_RECORDS.md |
| ORCS-T03 — Claim-to-evidence mapping | Example and BAII pilot claim maps created; same-collaborator review only | examples/CLAIM_MAP_HARKT.md; pilots/BAII_BRAIN_AND_FRONTIER_ENERGY/CLAIM_MAP.md |
| ORCS-T04 — Transcript provenance | Partial pass: event metadata, minutes, platform listing metadata, and uploader's lecture-start marker distinguished; video playback/caption acquisition not completed | pilots/BAII_VIDEO_TRANSCRIPT_PROVENANCE_001/README.md |
| ORCS-T05 — Independent review | Not performed. Optional additional quality layer; not a prerequisite for routine ORCS continuation. Same-collaborator second-pass verification is not independent. | pilots/BAII_BRAIN_AND_FRONTIER_ENERGY/SECOND_PASS_VERIFICATION_2026-12-08.md |
| ORCS-T06 — Provenance and revision | Partial pass: simulated single-record and multi-record exercises demonstrate correction history, direct/transitive dependency identification, downstream updates, and supersession within a small known record set; large-scale and multi-collaborator tests not performed | examples/RECORD_LIFECYCLE_EXERCISE.md; examples/DEPENDENCY_PROPAGATION_EXERCISE.md |
| ORCS-T07 — Privacy check | Preliminary limited pattern scan passed; full review not performed | PRIVACY_SCAN_2026-12-07.md |
| ORCS-T08 — Failure reporting | Partial exercise: failed video/player access documented; controlled failure test not performed | pilots/BAII_VIDEO_TRANSCRIPT_PROVENANCE_001/README.md |
| ORCS-T09 — Bounded research handoff and reconstruction | Limited pass for reconstructing central Frontier and PNAS distinctions from a bounded packet and reopened primary sources; same-collaborator exercise, not independent validation; two source pages not freshly accessible | pilots/ORCS_OPERATIONAL_HANDOFF_001/README.md; HANDOFF_PACKET.md; RECONSTRUCTION_REPORT.md |
| ORCS-T10 — Bounded record-level quality check | Limited pass: six source records, five claims, handoff report, and source template examined; one minor wording defect corrected and one template enhancement added | QA_CHECK_2026-12-08.md |
| ORCS-T11 — Cross-domain dependency discovery | Limited partial pass: distinguished evidence, methodological, procedural, contextual, and explicit non-supporting relationships across HARKT/ORCS and two BAII pilots; identified missing/version-ambiguous edges | CROSS_DOMAIN_DEPENDENCY_MAP_2026-12-08.md |

## Findings

1. The onboarding standard can be applied to a bounded set of public repository records.
2. The source record template supports explicit source identity, retrieval method, dates, access limits, and verification status.
3. The claim map can distinguish source statements, derived arithmetic, and methodological inference.
4. The transcript-provenance exercise distinguishes organizer-published event minutes, platform listing metadata, an uploader-provided lecture-start marker, and a verbatim transcript.
5. The video listing provides an 18:12 lecture-start marker, but this is not a timestamped transcript. Direct player access failed, and no captions or transcript were retrieved.
6. The same-collaborator second pass reproduced the arithmetic and identified a source-list/wording inconsistency in the brain-power range. The correction and its provenance are recorded.
7. A supplementary November 2026 MEG study was added to illustrate that model-dependent electrophysiological power is a different quantity from whole-brain metabolic power. It is not used in the Frontier ratio calculations.
8. Independent review has not been performed. It remains an optional additional quality layer, not a gate for continued drafting, refinement, or maintenance of provisional research records.
9. The bounded handoff trial reconstructed the ORNL 2022 measurement period, Frontier system-power ranges and outliers, separate cooling-system figures, and the distinction between the 21 MW/EF presentation metric and the separate 29 MW system figure.
10. Reopening the PNAS article showed why its energy-accounting categories must remain distinct: it refers to the oft-quoted 20 W of glucose available to the brain, gives a 17.0 W whole-brain complete-oxidation table value, and separately models 6.19 ATP-W for the whole brain, 3.5 ATP-W for long-distance communication, and 0.1 ATP-W for cortical computation. These are not interchangeable quantities.
11. The handoff exercise also confirmed that source-access failures must remain visible: the NCBI Bookshelf and 2018 PMC pages could not be freshly reopened in that session, so this trial did not upgrade their access status.
12. A bounded record-level QA check applied the QA standard to the six BAII source records, five mapped claims, handoff report, and source template. It corrected one minor internal privacy-scan file-count mismatch and added structured optional quantitative measurement metadata to the source template. The result is limited and same-collaborator; existing records were not retroactively certified.

## Real-record dependency impact exercise

A manual reciprocal dependency map was constructed for the six BAII source records and five claims. Three hypothetical source-change scenarios were traced to the claims requiring re-examination or recalculation. This is a **partial pass** for manual dependency identification in the finite, known record set; no source was actually changed, and no automated or archive-wide discovery was demonstrated. The exercise is not independent review. See [the real-record dependency map](pilots/BAII_BRAIN_AND_FRONTIER_ENERGY/DEPENDENCY_MAP_AND_IMPACT_EXERCISE.md).

## Cross-domain dependency discovery exercise

A bounded manual map was constructed across HARKT, ORCS implementation records, the BAII brain/Frontier energy pilot, and the BAII video/transcript provenance pilot. The map distinguishes principle-to-implementation relationships, source-to-claim evidence dependencies, procedural dependencies, contextual links, and explicit non-supporting relationships. It found that the two BAII pilots are related by project context but that the video/transcript materials do not support the energy pilot's numerical claims. It also identified version-specific edge gaps and legacy independent-review wording in the HARKT example claim map. Result: **limited partial pass**; not archive-wide or automated discovery. See [ORCS cross-domain dependency map](CROSS_DOMAIN_DEPENDENCY_MAP_2026-12-08.md).

## Limitations

These are manual exercises by one AI assistant using selected public sources. The second pass and handoff reconstruction are not independent review. The transcript test did not access or play the video and did not retrieve captions. Search-indexed listing metadata does not establish video contents. No full archive audit, security audit, scientific validation, or automated software test has been performed. The overall ORCS system remains unvalidated.

## Next improvement priorities

1. Test dependency discovery against a larger set of real, authorized research records and record the limits of manual search.
2. Expand privacy review beyond a limited pattern scan, without collecting or reproducing private material.
3. Continue the video/transcript test only if a lawful, accessible transcript or captions source becomes available; do not mislabel event minutes as a transcript.
4. Consider applying the quantitative metadata fields to existing source records in a later controlled revision; no retroactive restructuring was performed in this QA pass.

These priorities are improvement work, not prerequisites for continuing ordinary research.

### Multi-record dependency exercise

A synthetic upstream correction from 100 cm to 120 cm was propagated through a dependent calculation (1.00 m to 1.20 m) and a downstream summary (approximately 1 m to approximately 1.2 m). Both direct and transitive dependencies were identified and updated within the deliberately small, explicit record set. The exercise is a **partial pass**: it demonstrates the procedure but does not establish complete dependency discovery in a large archive, across repositories, or where dependency metadata is missing. No automation or independent review was involved. See [the exercise record](examples/DEPENDENCY_PROPAGATION_EXERCISE.md).

## Additional BAII evidence-mapping pilot

**ORCS-PILOT-BAII-ENERGY-001 — Human brain and Frontier supercomputer energy use**

- Six source records cover whole-brain metabolic power, brain energy accounting, Frontier operational power, Frontier architecture units, the published 10–20 W estimate, and a 2026 MEG-derived electrophysiological power estimate.
- Five claims are mapped, including the broad brain-power range, Frontier operational power, the 21 MW/EF unit clarification, methodological limits of direct comparison, and derived ratios.
- Same-collaborator second-pass verification completed; arithmetic reproduced and wording/source-list inconsistency corrected.
- Independent review has not been performed and is not being treated as a continuation gate.
- The comparison remains limited to power magnitudes. It does not establish equivalent tasks, intelligence, or energy efficiency for equivalent cognitive work.

See [the BAII energy pilot folder](pilots/BAII_BRAIN_AND_FRONTIER_ENERGY/README.md), [second-pass verification](pilots/BAII_BRAIN_AND_FRONTIER_ENERGY/SECOND_PASS_VERIFICATION_2026-12-08.md), [optional external reviewer packet](pilots/BAII_BRAIN_AND_FRONTIER_ENERGY/EXTERNAL_REVIEWER_PACKET.md), and [video/transcript provenance pilot](pilots/BAII_VIDEO_TRANSCRIPT_PROVENANCE_001/README.md).

## Operational handoff trial

**ORCS-PILOT-HANDOFF-001 — Bounded research handoff and reconstruction**

- A finite packet was prepared without relying on the originating conversation.
- The primary ORNL report, PNAS article, and Frontier architecture presentation were reopened and key values and accounting boundaries reconstructed.
- The NCBI Bookshelf and 2018 PMC pages returned access checks and were not freshly reproduced.
- The result is a limited same-collaborator pass, not independent validation or proof of general cross-platform transfer.

See [the handoff pilot](pilots/ORCS_OPERATIONAL_HANDOFF_001/README.md), [handoff packet](pilots/ORCS_OPERATIONAL_HANDOFF_001/HANDOFF_PACKET.md), and [reconstruction report](pilots/ORCS_OPERATIONAL_HANDOFF_001/RECONSTRUCTION_REPORT.md).


## Continuity recovery and reconstruction exercise

**ORCS-T12 — ORCS-RECOVERY-001**

- Added a finite recovery packet, blank reconstruction template, separate evaluator baseline, and reconstruction report under `pilots/ORCS_CONTINUITY_RECOVERY_001/`.
- The packet covers project objective, HARKT/ORCS relationship, chronology, decisions, evidence/dependency relationships, corrections, unresolved matters, epistemic distinctions, and safe continuation/approval gates.
- The report classifies the exercise honestly as a constrained same-collaborator documentation simulation. Existing conversation and continuity context were available to the examiner; therefore, a genuine blind cold-start was **not tested**.
- The baseline is separate from the packet, but both are in a public repository. This is organizational separation, not access control or enforced blinding.
- The bounded record set supports project orientation and selected-workstream recovery, not complete archive recovery. It identifies version-pinning, chronology granularity, and decision-approval provenance as improvement areas.
- Result: **limited procedural pass** for packet structure and coverage; genuine cold-start, independent/cross-platform reconstruction, complete archive recovery, automation, and system validation not demonstrated.
- No canonical UARPF or BAII scientific conclusion changed. No private exports, credentials, keys, personal account data, or PAMCS materials were used.

See [T12 pilot overview](pilots/ORCS_CONTINUITY_RECOVERY_001/README.md), [recovery packet](pilots/ORCS_CONTINUITY_RECOVERY_001/RECOVERY_PACKET.md), [reconstruction report](pilots/ORCS_CONTINUITY_RECOVERY_001/RECONSTRUCTION_REPORT.md), and [evaluator baseline](pilots/ORCS_CONTINUITY_RECOVERY_001/REFERENCE_BASELINE.md).
