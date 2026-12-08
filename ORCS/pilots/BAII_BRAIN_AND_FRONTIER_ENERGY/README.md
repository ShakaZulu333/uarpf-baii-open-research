# BAII Evidence Pilot — Human Brain and Frontier Energy Use

**Pilot ID:** ORCS-PILOT-BAII-ENERGY-001  
**Status:** Initial evidence mapping completed; independent review pending  
**Prepared:** 7 December 2026  
**Scope:** A bounded comparison of published estimates of adult human brain metabolic power and measured Frontier supercomputer electricity use.

## Research question

What do authoritative sources establish about (a) the approximate metabolic power consumed by the adult human brain and (b) the electrical power consumed by Oak Ridge National Laboratory's Frontier supercomputer during measured operation? What can and cannot be inferred by comparing those figures?

## Executive result

- Neuroscience literature commonly describes the whole adult human brain's metabolic energy use as approximately **10–20 W**, with 20 W a frequently quoted order-of-magnitude estimate. This is metabolic power supporting the whole organ, not a direct measurement of computational work alone.
- A 2023 Oak Ridge National Laboratory technical report, based on one year of operational measurements in 2022, reports Frontier monthly average system power consumption of **6.5–16.5 MW**, an idling value of **0.8 MW**, and a peak of **27.9 MW**. It separately reports cooling-system power.
- The same report gives annual Frontier energy use as approximately **1 × 10^8 kWh**. Dividing by 8,760 hours gives an annualized mean of approximately **11.4 MW**.
- A frequently repeated Frontier figure of **21 MW/EF** in an ORNL 2022 presentation is a power-per-performance metric (megawatts per exaflop/s), not a statement that the whole system draws 21 MW. The same presentation separately lists 29 MW power consumption in its Frontier overview.

## Arithmetic, with strict limitations

Using 20 W as a conventional whole-brain metabolic-power estimate:
- 6.5 MW / 20 W = 325,000.
- 16.5 MW / 20 W = 825,000.
- 27.9 MW / 20 W = 1,395,000.
- 11.4 MW annualized mean / 20 W ≈ 571,000.

These are ratios of reported power quantities only. They are **not** ratios of intelligence, cognitive ability, computational capacity, energy efficiency per equivalent task, or useful output. The brain and Frontier have radically different functions, boundaries, energy sources, workloads, and measurement methods.

## Principal research-integrity finding

The headline comparison must not be framed as “the brain performs the same computation as Frontier using hundreds of thousands of times less energy.” The sources do not establish equivalent tasks or comparable outputs. The 20 W figure includes the brain's whole-organ metabolic budget. A 2021 PNAS analysis distinguishes the often-quoted 20 W of glucose energy from a much smaller estimated ATP fraction allocated to cortical computation (0.1 W in that paper's accounting) and 3.5 W for long-distance communication. Those are model-dependent partitions, not a universal conversion of brain cognition into a single compute-watt figure.

## Source set

1. [Regulation of Cerebral Metabolic Rate — NCBI Bookshelf](https://www.ncbi.nlm.nih.gov/books/NBK28194/) — explains the approximate 20 W metabolic equivalent and its oxygen-consumption basis.
2. [Levy & Calvert (2021), PNAS, “Communication consumes 35 times more energy than computation in the human cortex…”](https://pmc.ncbi.nlm.nih.gov/articles/PMC8106317/) — provides a detailed energy audit and explicitly distinguishes total glucose energy from cortical computation and communication.
3. [Gao et al. (2023), ORNL/TM-2023/3218, Frontier operational energy report](https://info.ornl.gov/sites/publications/Files/Pub207081.pdf) — reports 2022 operational measurements and power ranges.
4. [Atchley (2022), ORNL Frontier Architecture presentation](https://www.olcf.ornl.gov/wp-content/uploads/Frontiers-Architecture-Frontier-Training-Series-final.pdf) — distinguishes the 21 MW/EF efficiency metric from a separately listed 29 MW power-consumption figure.

Detailed source records and the claim map are in this folder.

## Current assessment

**Supported within source scope:** the brain is commonly estimated to use around 10–20 W of whole-organ metabolic power; Frontier's measured operational electricity demand was in the multi-megawatt range; 21 MW/EF is not a 21 MW system draw figure.

**Not established:** direct equivalence of brain and supercomputer workloads; equivalent cognitive performance; comparative intelligence; a general brain-versus-computer energy-efficiency ratio; or the feasibility/performance of any BAII architecture.

## Pilot status

Source registration and initial claim mapping completed by ChatGPT (GPT-6). Independent review, alternate-source replication, and a full methods review remain pending. This is a research pilot, not a scientific validation of BAII.
