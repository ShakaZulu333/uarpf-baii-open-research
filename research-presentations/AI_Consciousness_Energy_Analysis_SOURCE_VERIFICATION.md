# AI Consciousness and Energy Consumption — Source Verification and Revision Memo

## Scope

This memo reviews the 11-slide contributor-supplied presentation, *AI Consciousness & Energy Consumption*. It identifies claims that can be responsibly retained, claims that require correction or qualification, and material that should be removed or clearly labeled until its source is recovered.

The presentation is an educational discussion aid, not a peer-reviewed paper. It should not be used to claim that current AI systems are conscious or that energy efficiency establishes consciousness.

## Findings that can be retained with citations

### Human brain energy use

The approximate 20 W figure is a widely used estimate of the human brain's metabolic energy demand. It is not a direct measure of electrical power used for computation alone. A useful source is the NCBI Bookshelf chapter *Regulation of Cerebral Metabolic Rate*, which derives an approximate 20 W whole-brain metabolic rate from cerebral oxygen consumption: https://www.ncbi.nlm.nih.gov/books/NBK28194/

A more recent review of brain energy budgets also discusses the complexity of allocating metabolic expenditure across signaling and non-signaling processes: https://pmc.ncbi.nlm.nih.gov/articles/PMC6092772/

**Recommended slide wording:** “The adult human brain's total metabolic energy demand is commonly estimated at roughly 20 W. This is a whole-organ metabolic estimate, not a direct measure of computational work or a directly comparable AI-performance metric.”

### DishBrain / living-neuron Pong experiment

The 2022 Neuron paper *In vitro neurons learn and exhibit sentience when embodied in a simulated game-world* describes DishBrain: cultured human- and rodent-derived neuronal networks interfaced with a simulated Pong environment through a high-density multielectrode array. The authors report apparent learning under closed-loop feedback conditions. The paper's title uses “sentience,” but the result should not be presented as proof of human-like consciousness, personhood, or general intelligence.

Primary paper: https://doi.org/10.1016/j.neuron.2022.09.001
PubMed record: https://pubmed.ncbi.nlm.nih.gov/36228614/
UCL institutional summary: https://www.ucl.ac.uk/news/2022/oct/human-brain-cells-dish-learn-play-pong

**Recommended slide wording:** “DishBrain demonstrated adaptive, learning-like changes in cultured neuronal networks connected to a closed-loop Pong simulation. This is a notable biological-computing experiment; it does not establish human-like understanding or consciousness.”

### Anthropic's J-space research

The presentation's “JSpace” reference appears to correspond to Anthropic's published research, *A global workspace in language models*. Anthropic describes a “J-space” representation that holds a few dozen concepts and reports functional effects when it is ablated. Anthropic explicitly says the experiments do not show that Claude has experiences or feels things.

Primary source: https://www.anthropic.com/research/global-workspace

**Recommended correction:** Use the paper's spelling, “J-space,” not “JSpace.” Describe it as a model-internal representation studied in relation to global-workspace theory. Do not describe it as a 25-idea “thinking space” unless that exact capacity is supported by the paper. The paper does not establish phenomenal consciousness.

## Claims that remain unverified or should be removed pending source recovery

### Frontier power figure — 21 MW

The current deck associates approximately 21 MW with the Frontier system/facility. The exact figure and measurement boundary have not yet been confirmed against an official ORNL/Frontier specification in this review. Do not present 21 MW as a verified current figure until an official source specifies whether it refers to IT load, the machine, facility infrastructure, or another boundary.

Until verified, retain only the general point that large-scale supercomputing installations require vastly more total power than a human brain, and avoid a precise ratio.

### “Doris Sao” / binocular rivalry / 15 Hz

The researcher attribution and the specific 15 Hz interpretation could not be verified from a primary paper. Remove the name, sample size, and frequency claim until the original publication is identified. More generally, binocular rivalry is a useful research paradigm for studying perceptual awareness, but it does not show that consciousness itself switches fully on and off at a fixed frequency.

### 25-idea capacity

Anthropic's J-space paper supports “a few dozen concepts” as a qualitative description, but the deck's exact “25-idea-capacity” statement needs a precise source and context. Prefer the source's own wording rather than converting it into a fixed capacity.

### 0.15%–15% probability of AI consciousness

The deck identifies this as a range in source notes but does not identify a sufficiently precise named analysis, author, method, or assumptions. Remove the numerical range unless the original source is recovered and accurately described. A numerical probability should not be represented as scientific consensus or an empirical measurement.

### Doom, device wattage, and other hardware claims

Any claim that cultured neurons played Doom, any “40–100 W per AI device” statement, and any per-server wattage comparison must be tied to a named experiment or specified hardware, workload, and measurement boundary. Do not conflate an accelerator, a workstation, a server, a rack, and a data center.

## Recommended revised structure

1. Title and scope: energy, information processing, and consciousness are distinct questions.
2. What energy measures: power versus energy; whole-brain metabolism versus computing-system electricity.
3. The brain's approximate metabolic budget: cite the NCBI source and state the boundary.
4. Large-scale computing: use an official, clearly bounded Frontier figure only after verification; otherwise omit the number.
5. What energy comparisons can and cannot tell us: no inference from watts to consciousness.
6. Perceptual awareness research: explain binocular rivalry without the unverified attribution or frequency.
7. DishBrain: summarize the 2022 primary paper accurately.
8. Anthropic J-space: describe the published findings and Anthropic's explicit consciousness caveat.
9. What is established, unsettled, and unsupported.
10. Conclusion: capability, learning, energy use, and subjective experience require different evidence.
11. References: primary sources with dates, authors, publication details, and stable links.

## Editorial principles

- Separate established measurements, source-reported findings, interpretations, hypotheses, and speculation.
- State units and system boundaries whenever comparing power.
- Prefer primary papers and official institutional specifications over video summaries.
- Do not turn an experiment's authors' terminology into a stronger conclusion than the methods support.
- Do not imply that a system is conscious because it learns, uses little energy, forms internal representations, or behaves unexpectedly.
- Preserve open questions without manufacturing certainty in either direction.

## Current review status

The brain-energy, DishBrain, and Anthropic J-space references have identifiable sources and can be cited with the qualifications above. The exact Frontier 21 MW boundary, “Doris Sao” attribution and 15 Hz claim, fixed 25-idea capacity, 0.15%–15% probability range, Doom comparison, and generic device-wattage claims remain unresolved.

**Revision artifact status (2 December 2026):** The contributor-approved revised 11-slide edition has completed its slide-by-slide visual review. The revised PDF is present in this repository as `AI_Consciousness_Energy_Analysis_REVISED.pdf` (212,732 bytes). The editable revised PowerPoint source, `AI_Consciousness_Energy_Analysis_REVISED.pptx`, is located in the contributor's ChatGPT Library and is available for direct retrieval there, but it is not yet present in this GitHub repository. The GitHub connection available for this task can create binary Git objects only when the complete Base64 payload is supplied; the file is not automatically transferred from the Library's file storage into that upload action. Therefore, the editable PPTX upload remains outstanding. The original contributor-supplied presentation remains preserved as the source version and has not been overwritten. The revised PDF and this memo document the approved content while the editable source upload remains pending.
