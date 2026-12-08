# ORCS Cross-Domain Dependency Discovery Exercise

**Exercise ID:** ORCS-DEP-CROSS-001  
**Test ID:** ORCS-T11  
**Date:** 8 December 2026  
**Branch:** `orcs-operational-pilot-001`  
**Status:** Limited partial pass  
**Method:** Same-collaborator manual review of four bounded research areas  
**Purpose:** Test whether ORCS can distinguish different kinds of relationships across research areas without treating every mention or thematic connection as evidentiary dependence.

## 1. Scope

Four areas were examined using accessible repository records:

1. **Research-continuity principle:** HARKT foundational document, HARKT source record, and HARKT claim map.
2. **Research-continuity implementation:** ORCS README, onboarding standard, provenance/change standard, source-record template, and operational handoff/QA records.
3. **BAII brain/Frontier energy pilot:** pilot README, source records, claim map, and six-source/five-claim dependency exercise.
4. **BAII video/transcript provenance pilot:** pilot README and its source/access classifications.

This is a bounded sample, not a repository-wide dependency audit. The exercise did not inspect every branch, historical commit, private conversation, unpublished record, or external archive.

## 2. Relationship vocabulary

To avoid false dependency edges, this exercise uses the following distinctions:

- **Derives from / operationalizes:** a downstream record applies or implements a stated principle or requirement.
- **Direct evidence dependency:** a claim relies on a particular source record for factual support.
- **Methodological dependency:** a record uses another source or record to define a limitation, method, or interpretation.
- **Contextual relation:** records concern related subject matter, but one does not establish the other's claims.
- **Administrative relation:** shared onboarding, provenance, QA, or governance infrastructure.
- **Does not support:** a relationship was examined and deliberately not treated as evidentiary support.
- **Unknown / partial:** the available record set is insufficient to establish the relationship or its completeness.

A topical similarity alone is not a dependency.

## 3. Cross-domain map

| Upstream record / area | Downstream record / area | Relationship | Scope and consequence |
|---|---|---|---|
| HARKT foundational principle | ORCS architecture | Derives from / operationalizes | ORCS presents itself as practical document-based infrastructure implementing HARKT's continuity and transfer direction. This is a design relationship, not proof of effectiveness. |
| HARKT foundational principle | ORCS onboarding standard | Operationalizes | Onboarding procedures translate continuity, honest access reporting, chronology, attribution, and privacy into collaborator steps. |
| HARKT foundational principle | ORCS provenance/change standard | Operationalizes | Provenance fields and change history support preservation of intellectual development and attribution. |
| ORCS source-record template | BAII energy source records | Administrative / template use | The source records use the shared registration structure; the template does not itself prove the scientific claims. |
| ORCS evidence/review procedures | BAII energy claim map | Methodological / procedural | Claim mapping separates source statements, quantitative claims, inference, and limitations. It does not independently validate the claims. |
| BAII energy source records SRC-001 through SRC-006 | BAII claims CLM-001 through CLM-005 | Direct and methodological dependencies | The existing six-source/five-claim matrix defines the bounded links; see the pilot dependency map for detailed impact pathways. |
| BAII video/transcript event page and listing metadata | BAII video/transcript pilot record | Direct provenance dependency | The pilot's classifications depend on the organizer page and platform listing metadata actually inspected. It does not depend on an acquired transcript because none was retrieved. |
| BAII video/transcript pilot | BAII energy numerical claims | Contextual relation only | Both are BAII-adjacent research pilots, but the lecture listing/minutes do not support the brain/Frontier energy measurements or ratios. |
| BAII energy pilot | BAII video/transcript pilot | Contextual relation only | Shared broad BAII research context; no direct source-to-claim dependency established. |
| HARKT claim map | BAII scientific claims | Does not support | HARKT is a normative research-continuity principle, not scientific evidence for brain metabolism, Frontier power, or BAII architecture performance. |
| ORCS handoff and QA records | BAII energy and video pilot records | Administrative / quality-process relation | These records document how research records are transferred and checked; they do not supply scientific evidence for pilot claims. |

## 4. Dependency-discovery observations

### 4.1 A cross-domain relationship is not automatically an evidence dependency

HARKT informs ORCS's design, and ORCS supplies procedures used by the BAII pilots. That chain is an infrastructure and implementation relationship. It does not mean HARKT is scientific evidence for BAII energy values or that ORCS QA procedures prove those values correct.

### 4.2 Shared project labels can create false edges

The two BAII pilots share project context but examine different source sets and questions. The video/transcript pilot does not support the energy pilot's numerical claims. The map therefore records a contextual relation rather than a source dependency.

### 4.3 Negative dependency statements are useful

Explicitly recording that HARKT does not support the BAII numerical claims, and that the video pilot does not support the energy ratios, helps prevent thematic association from being mistaken for evidence.

### 4.4 The ORCS records themselves form a procedural dependency chain

The source-record template and provenance/review standards shape the way source and claim records are constructed. QA and handoff records then evaluate whether those procedures can be applied. These are dependencies among research-process artifacts, not scientific evidence edges.

## 5. Gaps and ambiguous relationships found

1. **HARKT source/claim map status wording:** the example claim map still contains legacy wording that says independent review is pending, while current ORCS policy makes independent review optional and not a continuation gate. This is a status-consistency defect to correct in a later controlled edit.
2. **HARKT-to-ORCS links:** the conceptual relationship is explicit in the ORCS README, but the example HARKT claim map does not yet include a formal downstream dependency field pointing to the ORCS implementation records.
3. **Version-specific edges:** some records refer to stable paths rather than pinned file versions or commit identifiers. The map is therefore a current branch snapshot, not a version-complete historical graph.
4. **External-source graph:** the exercise did not reconstruct every external source-to-source relationship or all source records underlying the video and energy pilots.
5. **Cross-branch and archive scope:** no completeness claim is possible for records outside the examined branch and selected paths.

## 6. Result

**Limited partial pass.**

The exercise successfully distinguished:

- normative principle-to-implementation relationships;
- administrative/procedural dependencies;
- direct source-to-claim evidence dependencies;
- methodological dependencies;
- contextual relationships; and
- relationships that must explicitly not be treated as evidentiary support.

It identified specific gaps and one status-consistency defect. It did not establish complete discovery, automated graph construction, repository-wide completeness, or independent review.

## 7. Acceptance assessment

| Criterion | Result | Note |
|---|---|---|
| Identify at least three distinct research areas | Pass | HARKT/ORCS, BAII energy, BAII video/transcript |
| Distinguish evidence dependencies from contextual relations | Pass | BAII pilot relationship explicitly classified as contextual |
| Identify procedural dependencies | Pass | HARKT-to-ORCS and ORCS-to-pilot workflow links |
| Record negative/non-supporting relationships | Pass | HARKT and video pilot not treated as evidence for energy claims |
| Identify missing or ambiguous edges | Pass | Five limitations/gaps recorded |
| Demonstrate archive-wide completeness | Not tested | Scope is deliberately bounded |
| Demonstrate automation or independent review | Not tested | Manual same-collaborator exercise |

## 8. Boundaries

- No canonical UARPF or BAII scientific conclusion was changed.
- No external source was represented as newly verified beyond the inspected repository records.
- No private exports, credentials, private account data, or personal information were used.
- No personal computer was accessed or operated.
- No software, connector, or automation was installed or used.
- PAMCS remains retired and was not accessed or used.
- No merge or publication is requested by this exercise.

## 9. Conclusion

The cross-domain exercise shows that manual dependency discovery becomes more reliable when ORCS distinguishes evidence, methodology, implementation, administration, context, and explicit non-support. The most important finding is that a research archive needs to preserve not only what a record depends on, but also what it does **not** establish. The next useful improvement is to correct the identified HARKT claim-map status inconsistency and add explicit, version-aware dependency fields where the current records can support them.


## 10. Limited text-pattern scan

After the exercise and related documentation edits, six changed or created text files were re-fetched from this branch and checked for four limited pattern categories: email-like addresses, PEM private-key header markers, GitHub token-like strings, and OpenAI API-key-like strings.

**Result:** No matches in the six examined files across those four categories.

This narrow scan does not inspect images, binary files, Git metadata, commit history, PR discussion, forks, caches, external copies, or files outside the six-file scope. It is not a full privacy or security audit.
