# Second-Pass Verification — BAII Brain and Frontier Energy Pilot

**Pilot ID:** ORCS-PILOT-BAII-ENERGY-001  
**Pass ID:** ORCS-VERIFY-BAII-ENERGY-002  
**Date:** 8 December 2026  
**Verifier:** Ari — ChatGPT (GPT-6), separate verification pass  
**Independence status:** NOT INDEPENDENT — same AI collaborator as initial mapping  
**Purpose:** Re-check source wording, arithmetic, units, scope, and internal consistency. This is a reproducibility check, not an external peer review.

## 1. Source re-check

### Brain metabolic power
- NCBI Bookshelf, “Regulation of Cerebral Metabolic Rate,” states that the energy equivalent of total cerebral metabolic rate is approximately 20 W, derived from cerebral oxygen consumption and carbohydrate oxidation.
- A separate peer-reviewed review, “Evaluating the gray and white matter energy budgets of human brain function” (2018), describes the adult human brain estimate as 10–20 W.
- Levy and Calvert (2021) explicitly caution that the oft-quoted 20 W is not simply the cost of computation and communication; their paper partitions the energy budget using its own accounting assumptions.
- Result: the broad 10–20 W range is a more defensible summary across the registered literature; 20 W remains the selected denominator for the pilot's illustrative ratios and must be labeled as a conventional approximate whole-organ metabolic estimate.

### Frontier operational power
- ORNL/TM-2023/3218 states that it used one year of measurements from 1 January through 31 December 2022, with data stored at 15-minute intervals.
- The report gives annual system energy use as approximately 1 × 10^8 kWh.
- It gives monthly average system power of 6.5–16.5 MW, idling power of 0.8 MW, and peak power of 27.9 MW.
- It separately gives cooling-system monthly average power of 0.4–0.9 MW, minimum 0.15 MW, and peak 1.53 MW.
- Result: the original pilot correctly kept the cooling-system values separate and described the 6.5–16.5 MW range as historical 2022 monthly averages, not a current live specification.

### Frontier 21 MW/EF clarification
- The existing source record identifies 21 MW/EF on slide 5 as a power-per-performance metric and 29 MW on slide 6 as system power consumption.
- Result: the unit distinction remains valid. MW/EF must not be shortened to MW.

## 2. Arithmetic reproduction

Using the conventional 20 W denominator:

| Input | Conversion | Ratio |
|---|---:|---:|
| 6.5 MW | 6,500,000 W ÷ 20 W | 325,000 |
| 16.5 MW | 16,500,000 W ÷ 20 W | 825,000 |
| 27.9 MW | 27,900,000 W ÷ 20 W | 1,395,000 |
| Annualized mean | (100,000,000 kWh ÷ 8,760 h) = 11.4155 MW; then 11,415,525 W ÷ 20 W | approximately 570,776 |

All four calculations reproduce. The annualized mean is derived from the report's rounded annual energy figure; it is not a separately reported direct average. A 365-day year (8,760 hours) is used.

## 3. Corrections and refinements

1. The pilot README's current assessment used “10–20 W,” while its executive summary and claim map emphasized “approximately 20 W.” These are not irreconcilable, but the wording was inconsistent and insufficiently sourced in the original source list.
2. Add the 2018 peer-reviewed review that explicitly gives a 10–20 W range.
3. Standardize the summary: literature estimates are often described in the approximate 10–20 W range; the NCBI source specifically derives approximately 20 W; the ratio table intentionally uses 20 W as its selected conventional denominator.
4. No arithmetic correction is required.
5. Preserve the distinction between whole-organ metabolic energy and the much narrower modeled energy categories for cortical computation/communication.

## 4. Limits that remain

- This pass is not independent: it is performed by the same AI collaborator that produced the initial map.
- The NCBI page was directly accessible through a fresh search-indexed extract in this pass, but the earlier record's retrieval history should remain intact; do not rewrite history to imply that the initial pass had full-page access.
- The Frontier measurements are from 2022 and the report is from 2023.
- The comparison is between different system boundaries and energy forms. Ratios express power magnitudes only.
- No claim about equivalent task performance, comparative intelligence, BAII feasibility, or BAII energy efficiency follows from these calculations.

## 5. Verification outcome

**Outcome:** Arithmetic reproduced; main source claims reproduced within stated scope; one wording/source-list inconsistency identified and corrected; external independent review still pending.

**Recommended next step:** A reviewer other than the original mapper should complete REVIEW_CHECKLIST.md, independently retrieve the sources, and document any contrary evidence or corrections.

## Sources added or rechecked
- NCBI Bookshelf, “Regulation of Cerebral Metabolic Rate”: https://www.ncbi.nlm.nih.gov/books/NBK28194/
- Levy & Calvert (2021), PNAS: https://pmc.ncbi.nlm.nih.gov/articles/PMC8106317/
- “Evaluating the gray and white matter energy budgets of human brain function” (2018): https://pmc.ncbi.nlm.nih.gov/articles/PMC6092772/
- Gao et al. (2023), ORNL/TM-2023/3218: https://info.ornl.gov/sites/publications/Files/Pub207081.pdf
- Atchley (2022), ORNL Frontier Architecture presentation: https://www.olcf.ornl.gov/wp-content/uploads/Frontiers-Architecture-Frontier-Training-Series-final.pdf


## Project status addendum — 8 December 2026

The recommendation above was recorded at the time of the second-pass verification. The project contributor has since stated that an external reviewer is not needed for continued ORCS refinement. No external review has been performed, and none is currently being pursued. This does not change the historical independence classification of this second pass: it remains a same-collaborator reproducibility check, not independent review. The optional checklist and reviewer packet are retained as reference materials only and are not prerequisites or blockers.
