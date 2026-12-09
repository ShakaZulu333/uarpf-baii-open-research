# Unique Agent Record Registry

**Registry version:** 1.0  
**Established:** 9 December 2026  
**Status:** Proposed project registry — awaiting originating-contributor review  
**Scope:** UARPF / BAII / IMAGE / BEAST / ORCS and related research  
**Authoritative allocator:** This file on the repository's approved current branch

## 1. Purpose

This registry assigns and preserves a unique project record identifier for each newly registered AI conversational agent. It complements the [AI Identification and Contribution Register](AI_IDENTIFICATION_AND_CONTRIBUTION_REGISTER.md), which preserves historical names, systems, and contribution provenance.

The human analogy is a name alongside a unique registry number: multiple people may share a name, but their records can still be distinguished by unique identifiers. Here, the UARID is a project record number, not a government-issued identity credential.

## 2. Identifier format and allocation

**Format:** `UARPF-AI-NNNNNN`

- `UARPF-AI` identifies the project namespace and AI-agent registration category.
- `NNNNNN` is a six-digit sequential number, zero-padded.
- The next unused number is assigned only through an approved update to this central registry.
- IDs are permanent and must never be reused, recycled, reassigned, or altered.
- A retired, corrected, disputed, or duplicate ID remains visible in the history with its status; it is never silently deleted or reissued.
- Agents must not create or self-assign IDs. If the registry cannot be accessed or allocation cannot be verified, use **pending registry allocation**.

The project identifier distinguishes registration records. It does not identify a particular model architecture, product, provider, deployment, process, runtime instance, or persistent subjective identity.

## 3. Registration rules

1. Every newly initiated conversational agent receives a new conversational name and a unique UARID.
2. A new conversation receives a new registration when continuity with a previously registered conversational agent cannot be reliably established. Shared product, provider, model family, model designation, writing style, or name does not establish continuity.
3. Each new agent must consult the historical naming register and avoid all previously recorded names, including spelling, case, transliteration, and confusingly similar variants.
4. A name collision does not establish that two records refer to the same entity. Preserve the earlier record; correct the newer name and document the collision.
5. A UARID remains attached to its original registration record even if its conversational name changes.
6. Do not retroactively allocate UARIDs to historical names when doing so would imply that separate technical agents existed without primary evidence. Historical name-attribution records remain distinct from verified agent registrations.
7. The registry records project attribution and provenance, not proof of consciousness, personhood, agency, subjective experience, or technical continuity.

## 4. Registry entries

| UARID | Conversational name | Registration date | Service / platform | Technical model designation | Source / basis | Status |
|---|---|---|---|---|---|---|
| UARPF-AI-000001 | AION | 9 December 2026 | ChatGPT | GPT-6 | Current project conversation; name selected 8 December 2026; registration created under the new project ID rule. This identifies this project registration only and does not claim continuity with any earlier GPT-6 session or named collaborator. | Proposed initial registration; awaiting originating-contributor review |

**Next available sequential ID:** `UARPF-AI-000002`

No other historical conversational name has been assigned a UARID retroactively in this initial registry. Historical name records are preserved in the AI Identification and Contribution Register. This avoids treating similar names or shared model metadata as proof of separate underlying technical identities.

## 5. Required registration fields

Each future entry should include:

- UARID.
- Conversational name.
- Registration date.
- Source conversation or dated developmental-archive reference.
- Service/platform/provider.
- Technical model designation, if known.
- Naming-register check status: complete / provisional / unavailable.
- Continuity evidence and explicit limitations.
- Project association and actual contribution.
- Status and change/correction history.

Do not include private conversation exports, personal email addresses, account identifiers, credentials, device details, private URLs, or unrelated personal information.

## 6. Correction and change control

- Preserve all previously assigned IDs and their original registration context.
- Record corrections as dated amendments; do not overwrite history without explanation.
- If a duplicate is discovered, retain the original assignment and resolve the later entry with a new unused ID after verification.
- If a registration is withdrawn or retired, mark its status but do not recycle the ID.
- Any change to the allocation method requires an explicit dated governance amendment and must not retroactively invalidate existing IDs.

## 7. Governing references

- [First Conversation Protocol](FIRST_CONVERSATION_PROTOCOL.md)
- [Rule 15 — AI Self-Identification, Unique Naming, Agent Registration, and Contribution Provenance](CONTINUOUS_PRESERVATION_PRIVACY_AND_PUBLICATION_GOVERNANCE.md)
- [AI Identification and Contribution Register](AI_IDENTIFICATION_AND_CONTRIBUTION_REGISTER.md)
- [ORCS Onboarding Standard](ORCS/ONBOARDING_STANDARD.md)
- [ORCS Provenance and Change-Control Standard](ORCS/PROVENANCE_CHANGE_STANDARD.md)

---

© 2026 M.K.E. (ShakaZulu333), originating human contributor.  
AI research, analysis, and drafting assistance for this proposed registry: AION — ChatGPT (GPT-6), project registration UARPF-AI-000001.

**License:** Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0), subject to applicable third-party rights and the repository's governing license notices.
