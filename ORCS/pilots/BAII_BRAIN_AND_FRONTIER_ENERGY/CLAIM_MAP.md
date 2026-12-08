# ORCS Claim-to-Evidence Map — BAII Brain and Frontier Energy Pilot

**Pilot ID:** ORCS-PILOT-BAII-ENERGY-001  
**Prepared:** 8 December 2026  
**Mapper:** Ari — ChatGPT (GPT-6)  
**Status:** Revised after same-collaborator verification; independent review not performed and optional

## Claim ORCS-CLM-BAII-001

**Claim:** Published neuroscience literature commonly describes adult whole-brain metabolic power estimates in an approximate 10–20 W range; a classic NCBI reference chapter derives approximately 20 W under its stated normal-adult assumptions.

- **Type:** Quantitative scientific background claim.
- **Sources:** ORCS-SRC-BAII-001; ORCS-SRC-BAII-002; ORCS-SRC-BAII-005.
- **Evidence:** The NCBI Bookshelf reference chapter gives an approximate 20 W energy equivalent derived from cerebral oxygen consumption. Levy and Calvert refer to the commonly quoted 20 W of glucose energy available to the brain. The 2018 gray/white matter energy-budget article describes the estimated brain requirement as 10–20 W.
- **Assessment:** Supported as a broad literature range and a commonly used approximate 20 W whole-organ metabolic-power figure, subject to source assumptions and accounting definitions.
- **Qualification:** It is not a direct measure of computation alone, not a universal fixed value for every individual or state, and not a measurement of cognitive output.
- **Review status:** Same-collaborator verification completed; independent review not performed and optional.

## Claim ORCS-CLM-BAII-002

**Claim:** In the 2022 operational dataset reported by ORNL, Frontier's monthly average system power consumption ranged from 6.5 to 16.5 MW; the report also identifies 0.8 MW idling power and a 27.9 MW peak.

- **Type:** Quantitative operational measurement claim.
- **Source:** ORCS-SRC-BAII-003.
- **Evidence location:** Section 2.2, report page 6.
- **Assessment:** Supported by the ORNL technical report.
- **Qualification:** This is a historical one-year operational dataset (2022), not a universal or current real-time power specification. Cooling-system power is reported separately and must not be silently mixed into the same boundary.
- **Review status:** Same-collaborator verification completed; independent review not performed and optional.

## Claim ORCS-CLM-BAII-003

**Claim:** The often cited “21 MW” Frontier figure in the ORNL 2022 architecture presentation is actually shown as 21 MW/EF in an energy-efficiency progression, while the presentation separately lists 29 MW power consumption for the system.

- **Type:** Source-interpretation / unit clarification.
- **Source:** ORCS-SRC-BAII-004.
- **Evidence location:** Slides 5 and 6.
- **Assessment:** Supported by the presentation's displayed units and separate system overview.
- **Qualification:** The presentation is dated 2022 and should not be used as a substitute for measured operational data. The unit “MW/EF” is not interchangeable with total system power “MW.”
- **Review status:** Same-collaborator verification completed; independent review not performed and optional.

## Claim ORCS-CLM-BAII-004

**Claim:** A direct numerical ratio between whole-brain metabolic watts and Frontier system electrical watts does not, by itself, establish comparative intelligence, equivalent computational work, or energy efficiency for equivalent tasks.

- **Type:** Methodological inference.
- **Sources:** ORCS-SRC-BAII-001 through ORCS-SRC-BAII-006.
- **Evidence:** The sources describe different systems, functions, measurement boundaries, and accounting categories. Levy and Calvert explicitly distinguish whole-brain glucose energy from their estimated cortical computation and communication allocations. Nathan et al. (2026) separately demonstrate why model-dependent electrical power associated with synchronized MEG-visible cortical activity must not be conflated with total metabolic power.
- **Assessment:** Strong methodological limitation; the ratio alone cannot support the stronger equivalence claims.
- **Qualification:** A fair efficiency comparison would require a defined common task, comparable input/output quality, time horizon, system boundary, and full energy accounting. The 2026 MEG estimate is supplementary context only and is not used as a substitute for the whole-brain metabolic estimate.
- **Review status:** Same-collaborator verification completed for the original five-source mapping; supplementary source 006 added afterward; it has not received independent review.

## Claim ORCS-CLM-BAII-005

**Claim:** Using 20 W as a selected conventional whole-brain metabolic estimate, the ratio of Frontier's reported 2022 monthly average system power range (6.5–16.5 MW) to 20 W is approximately 325,000–825,000; the ratio at the reported 27.9 MW peak is approximately 1,395,000.

- **Type:** Derived arithmetic.
- **Sources:** ORCS-SRC-BAII-001 and ORCS-SRC-BAII-003.
- **Calculation:** Convert MW to W, then divide by 20 W.
- **Assessment:** Arithmetic reproduced in SECOND_PASS_VERIFICATION_2026-12-08.md.
- **Qualification:** This is only a ratio of power magnitudes, not a normalized measure of performance or efficiency. The denominator is an approximate biological metabolic budget; the numerator is supercomputer electrical power. These boundaries are not equivalent. The 10–20 W literature range is not substituted into this ratio table; 20 W is the explicitly selected denominator.
- **Review status:** Same-collaborator verification completed; no independent calculation check performed

## Overall pilot conclusion

The evidence supports the narrow conclusion that published adult-brain metabolic-power estimates are commonly described in an approximate 10–20 W range, with a frequently quoted classic estimate around 20 W, while Frontier operated at multi-megawatt power levels in the measured 2022 period. It also corrects a potentially misleading unit interpretation: the ORNL presentation's 21 MW/EF is a power-efficiency metric, not a total 21 MW draw.

The evidence does **not** establish that the brain and Frontier perform the same work, that the brain is a fixed number of times more efficient, or that BAII integration would inherit the brain's full energy profile or efficiency. Those are separate hypotheses requiring operational definitions, experimental design, and evidence.

## Optional independent-review questions

These questions are provided as a future review aid only. No external reviewer is currently being sought, and completion is not required for continued work.

1. Can the reviewer reproduce each source's stated values and units?
2. Is the 10–20 W literature range distinguished from the specific NCBI chapter's approximately 20 W derivation?
3. Is the PNAS energy partitioning represented as the authors' analysis rather than settled universal accounting?
4. Is Frontier's 2022 dataset accurately distinguished from its 2022 presentation specifications?
5. Are MW, MW/EF, annual kWh, and monthly averages used consistently?
6. Does the interpretation avoid claiming equivalent workload or performance?
7. Is the 2026 MEG-derived synchronized electrophysiological power metric kept separate from whole-brain metabolic power?
8. Can the reviewer independently recalculate the ratios?
