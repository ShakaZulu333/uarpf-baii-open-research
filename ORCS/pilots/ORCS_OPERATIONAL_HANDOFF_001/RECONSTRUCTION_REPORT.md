# ORCS Operational Handoff — Reconstruction Report

**Report ID:** ORCS-HANDOFF-001-RESULTS  
**Date:** 8 December 2026  
**Examiner:** Ari — ChatGPT (GPT-6)  
**Review classification:** Same-collaborator reconstruction; not independent review  
**Result:** Limited pass with unresolved source-access limitations

## 1. Materials and method

The handoff packet and named ORCS source records/claim map were used as the starting record. The original ORNL report, PNAS article, and ORNL architecture presentation were reopened during this trial. The NCBI Bookshelf page and the 2018 PMC article returned access checks rather than their full content in this retrieval session; their claims therefore remain dependent on the previously documented indexed extracts and earlier retrieval notes.

This is a constrained reconstruction exercise, not a true blind test: the examiner is the same AI collaborator that prepared the underlying pilot. It is useful as an operational handoff check but cannot establish independent reproducibility.

## 2. Reconstructed findings

### 2.1 Frontier operational power

The ORNL report describes one year of real-time measurements collected from 1 January through 31 December 2022. It reports annual Frontier electricity use of approximately 1 × 10^8 kWh. The report states that monthly average Frontier system power consumption was 6.5–16.5 MW, with outliers of 0.8 MW idling power and 27.9 MW peak power. These are system-power figures, not the cooling-system figures. The same report separately gives monthly average cooling-system power of 0.4–0.9 MW, with a 0.15 MW minimum and 1.53 MW peak.

The report's introduction also uses an approximate 8–28 MW description. That broad introductory description should not be substituted for the more specific measured monthly-average range and separately identified outliers. The figure boundaries and time basis must remain explicit.

### 2.2 Frontier presentation metric

The July 2022 Frontier architecture presentation lists Frontier at 21 MW/EF in an energy-efficiency progression. In a separate system overview it lists 29 MW power consumption. Therefore, 21 MW/EF is not a total system draw of 21 MW. The presentation is a dated architecture/design overview, not the same evidence type as the 2022 operational measurements in the ORNL report.

### 2.3 Brain energy accounting

The accessible Levy and Calvert PNAS article refers to the oft-quoted 20 W of glucose available to the human brain, then distinguishes that from the authors' particular ATP accounting. Its abstract describes 0.1 W of ATP allocated to cortical computation and 3.5 W to long-distance communication. Its Table 1 gives 17.0 W as whole-brain glucose energy under complete oxidation in the authors' accounting, and 6.19 ATP-W for the whole brain. These values belong to different accounting categories and must not be collapsed into one interchangeable “brain computing power” number.

The article's energy partition is the authors' model and assumptions, not a universal consensus decomposition. It does not justify treating 0.1 W as the total energy use of the brain or as a directly comparable computational output measure for Frontier.

### 2.4 Inaccessible source pages

The NCBI Bookshelf page returned a browser access-check page rather than the full chapter. The 2018 PMC article likewise returned an access-check page. The existing ORCS source records report earlier indexed extracts for these materials. In this trial, those two source records were not freshly reproduced from the full primary pages. Their documented values may be carried forward with that qualification, but this trial cannot upgrade their access status.

## 3. Claim reconstruction table

| Claim area | Reconstructed result | Status |
|---|---|---|
| ORNL data period | 1 Jan–31 Dec 2022 | Reproduced from report |
| Frontier monthly average | 6.5–16.5 MW system power | Reproduced |
| Frontier outliers | 0.8 MW idle; 27.9 MW peak | Reproduced |
| Cooling system | 0.4–0.9 MW monthly average; 0.15 MW minimum; 1.53 MW peak | Reproduced; separate boundary |
| Architecture efficiency | 21 MW/EF | Reproduced; not total system power |
| Architecture system figure | 29 MW | Reproduced; distinct from operational mean |
| PNAS accounting | 20 W oft-quoted glucose; 0.1 ATP-W cortical computation; 3.5 ATP-W long-distance communication; 17.0 W whole-brain glucose oxidation table value | Reproduced with category distinctions |
| NCBI ~20 W chapter | Full page not accessible in this pass | Not freshly reproduced |
| 2018 10–20 W range | Full page not accessible in this pass | Not freshly reproduced |

## 4. Limits on interpretation

These sources concern different systems and different energy-accounting boundaries. A numerical ratio between whole-brain metabolic energy and supercomputer electrical input is only a ratio of power magnitudes. It does not establish equivalent work, comparable input/output quality, equivalent operating conditions, comparative intelligence, or task-normalized energy efficiency.

A meaningful efficiency comparison would require a defined common task, comparable output quality and time horizon, clearly bounded system and facility energy accounting, and a reproducible experimental method.

## 5. ORCS procedure assessment

### What worked

- The handoff packet defined a finite question, named the source set, and stated the evidence limits.
- The source records made it possible to locate the relevant primary documents and identify access limitations.
- The claim map provided a useful guide without replacing the primary sources.
- Reopening primary documents reproduced the main Frontier values and exposed the importance of preserving separate power boundaries.
- The PNAS article's accounting categories could be reconstructed without flattening 17 W, 20 W, 6.19 ATP-W, 3.5 ATP-W, and 0.1 ATP-W into a single number.
- The report format allowed inaccessible sources to remain explicitly unresolved.

### Defects and limitations

1. The test is not independent because the same AI collaborator prepared and examined the records.
2. The NCBI and 2018 PMC primary pages could not be reopened in this session.
3. The trial did not test a second human or AI platform.
4. It did not test simultaneous edits, large-scale archive retrieval, automated dependency discovery, or a software implementation.
5. It did not independently reproduce the 2022 presentation's underlying operational dataset; it checked the presentation's displayed figures.

### Recommended small procedural refinement

For quantitative source records, require a dedicated **measurement boundary and accounting category** field (for example: whole-organ metabolic energy, ATP allocation, system electrical power, cooling-system power, design rating, monthly average, idle, or peak). This field should be added only if future testing confirms it is not already adequately captured by existing source-scope and limitation fields.

## 6. Overall result

**Limited pass** for the narrow handoff objective: a bounded reader can reconstruct central source distinctions from the packet and public primary documents without access to the originating conversation.

**Not demonstrated:** independent review, full reproduction of every source record, comprehensive archive transfer, automated continuity, or system validation.

This result is evidence of one bounded manual exercise only. It must not be generalized into a claim that ORCS is validated.


## 7. Limited publication preflight

A narrow text-pattern scan was run against the eight files created or updated for this follow-on pilot: the three handoff documents, the BAII dependency map and BAII pilot README, the ORCS pilot test plan, pilot results, and ORCS README. The scan checked for email-like addresses, PEM private-key header markers, GitHub token-like strings, and OpenAI API-key-like strings. No matches were found in those eight examined text files. This is a limited preflight only; it is not a complete privacy/security audit and does not cover repository metadata, commit history, PR discussions, forks, caches, external copies, binary files, or files outside the six-file scope.
