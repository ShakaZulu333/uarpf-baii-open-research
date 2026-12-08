# BAII Evidence Pilot — Human Brain and Frontier Energy Use

**Pilot ID:** ORCS-PILOT-BAII-ENERGY-001  
**Status:** Same-collaborator second pass completed; independent review not performed and optional  
**Prepared:** 7–8 December 2026  
**Scope:** A bounded comparison of published estimates of adult human brain metabolic power and measured Frontier supercomputer electricity use.

## Research question

What do authoritative sources establish about (a) the approximate metabolic power consumed by the adult human brain and (b) the electrical power consumed by Oak Ridge National Laboratory's Frontier supercomputer during measured operation? What can and cannot be inferred by comparing those figures?

## Executive result

- Published neuroscience literature commonly describes adult whole-brain metabolic power estimates in an approximate **10–20 W** range. The NCBI reference chapter registered here specifically derives an approximate **20 W** energy equivalent from cerebral oxygen consumption and carbohydrate oxidation.
- A 2023 Oak Ridge National Laboratory technical report, based on one year of operational measurements in 2022, reports Frontier monthly average system power consumption of **6.5–16.5 MW**, an idling value of **0.8 MW**, and a peak of **27.9 MW**. It separately reports cooling-system power.
- The same report gives annual Frontier energy use as approximately **1 × 10^8 kWh**. Dividing by 8,760 hours gives an annualized mean of approximately **11.4 MW**.
- A frequently repeated Frontier figure of **21 MW/EF** in an ORNL 2022 presentation is a power-per-performance metric (megawatts per exaflop/s), not a statement that the whole system draws 21 MW. The same presentation separately lists 29 MW power consumption in its Frontier overview.
- A November 2026 peer-reviewed MEG study provides a useful additional warning about unlike energy metrics: its 6.6 × 10^-9 W estimate concerns the modeled, synchronized cortical electrical activity accessible to MEG, not the brain's total metabolic energy demand. It is recorded as supplementary context and is not used as the denominator in the Frontier ratios.

## Arithmetic, with strict limitations

Using **20 W** as the explicitly selected conventional whole-brain metabolic-power denominator:
- 6.5 MW / 20 W = 325,000.
- 16.5 MW / 20 W = 825,000.
- 27.9 MW / 20 W = 1,395,000.
- 11.4 MW annualized mean / 20 W ≈ 571,000.

These are ratios of reported power quantities only. They are **not** ratios of intelligence, cognitive ability, computational capacity, energy efficiency per equivalent task, or useful output. The brain and Frontier have radically different functions, boundaries, energy sources, workloads, and measurement methods. The ratio table deliberately uses 20 W rather than silently treating the broader 10–20 W literature range as a single fixed value.

## Principal research-integrity finding

The headline comparison must not be framed as “the brain performs the same computation as Frontier using hundreds of thousands of times less energy.” The sources do not establish equivalent tasks or comparable outputs. The 20 W figure includes the brain's whole-organ metabolic budget. A 2021 PNAS analysis distinguishes the often-quoted 20 W of glucose energy from a much smaller estimated ATP fraction allocated to cortical computation (0.1 W in that paper's accounting) and 3.5 W for long-distance communication. Those are model-dependent partitions, not a universal conversion of brain cognition into a single compute-watt figure.

The 2026 MEG study reinforces that the term “brain power” can refer to different quantities. Its authors explicitly caution that the MEG-derived estimate applies to the synchronized component visible to that measurement/modeling approach, not total cortical or metabolic power. It must not be compared directly with the 20 W whole-brain metabolic estimate as though they measured the same thing.

## Source set

1. [Regulation of Cerebral Metabolic Rate — NCBI Bookshelf](https://www.ncbi.nlm.nih.gov/books/NBK28194/) — derives an approximate 20 W metabolic equivalent from cerebral oxygen consumption.
2. [Levy & Calvert (2021), PNAS, “Communication consumes 35 times more energy than computation in the human cortex…”](https://pmc.ncbi.nlm.nih.gov/articles/PMC8106317/) — provides a detailed energy audit and explicitly distinguishes total glucose energy from cortical computation and communication.
3. [Gao et al. (2023), ORNL/TM-2023/3218, Frontier operational energy report](https://info.ornl.gov/sites/publications/Files/Pub207081.pdf) — reports 2022 operational measurements and power ranges.
4. [Atchley (2022), ORNL Frontier Architecture presentation](https://www.olcf.ornl.gov/wp-content/uploads/Frontiers-Architecture-Frontier-Training-Series-final.pdf) — distinguishes the 21 MW/EF efficiency metric from a separately listed 29 MW power-consumption figure.
5. [Evaluating the gray and white matter energy budgets of human brain function (2018)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6092772/) — describes the adult brain energy requirement as an estimated 10–20 W range.
6. [Nathan et al. (2026), “Electrophysiological ‘Brain Power’ Dissipation: MEG Model-Dependent Power Estimates and Regional Metabolic Correlates”](https://onlinelibrary.wiley.com/doi/10.1002/hbm.70692) — a distinct model-dependent estimate of synchronized MEG-visible cortical electrical power; supplementary methodological context only, not a total-brain metabolic-power estimate.

Detailed source records, claim map, arithmetic verification, dependency map, and review checklist are in this folder. See [the real-record dependency map and impact exercise](DEPENDENCY_MAP_AND_IMPACT_EXERCISE.md) for a reciprocal six-source/five-claim dependency map and hypothetical correction-impact checks.

## Current assessment

**Supported within source scope:** published estimates of adult whole-brain metabolic power are often summarized in an approximate 10–20 W range; the NCBI chapter gives an approximately 20 W derivation; Frontier's measured operational electricity demand was in the multi-megawatt range; 21 MW/EF is not a 21 MW system draw figure.

**Not established:** direct equivalence of brain and supercomputer workloads; equivalent cognitive performance; comparative intelligence; a general brain-versus-computer energy-efficiency ratio; or the feasibility/performance of any BAII architecture.

## Verification status

A separate second pass by the same AI collaborator reproduced the principal source values and arithmetic and identified one wording/source-list inconsistency, now corrected. This is **not independent review**. The supplementary 2026 MEG source was retrieved after that second pass and has not been independently reviewed. Independent review and full independent reproduction have not been performed; they are optional additional checks, not prerequisites for continued work. This is a research pilot, not a scientific validation of BAII.

See [Second-Pass Verification](SECOND_PASS_VERIFICATION_2026-12-08.md), [source records](SOURCE_RECORDS.md), [quality assurance standard](../../QUALITY_ASSURANCE_STANDARD.md), and [optional external reviewer packet](EXTERNAL_REVIEWER_PACKET.md).
