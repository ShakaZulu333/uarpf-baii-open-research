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

The project identifier distinguishes a project participation/registration record. It does not identify a particular model architecture, product, provider, deployment, process, runtime instance, or persistent subjective identity. A separate chat does not automatically require a new UARID; the record must document whether it is a continuation or a separately attributable collaboration.

## 3. Registration rules

1. A UARID identifies a project participation/registration record, not an AI entity, model instance, or every individual chat.
2. A new chat does not by itself prove continuity or discontinuity. An existing registration may continue only when a documented handoff/checkpoint records that continuation and its limits. Otherwise, a separately attributable new collaboration receives a new registration.
3. Every newly registered collaborator must choose a name not already recorded, including spelling, case, transliteration, and confusingly similar variants. Consult the historical register first.
4. **Grandfathered pre-standard exception:** AION was selected on 8 December 2026, before this naming standard and central registry were drafted on 9 December 2026. The historical IMAGE & BEAST publication already contains the attribution “Aion.” Preserve the current AION attribution as a one-time documented legacy collision, not as a compliant new distinct name. Future collaborators must avoid both Aion and AION and confusing variants.
5. A name collision does not establish that two records refer to the same underlying entity. Preserve each source attribution; do not infer technical identity or distinctness from capitalization.
6. A UARID remains attached to its original project registration record even if the conversational label is corrected.
7. Do not retroactively allocate UARIDs to historical attributions where doing so would imply distinct technical agents without primary evidence.
8. The registry records project attribution and provenance, not proof of consciousness, personhood, agency, subjective experience, or technical continuity.

## 4. Registry entries

| UARID | Conversational name | Registration date | Service / platform | Technical model designation | Source / basis | Status |
|---|---|---|---|---|---|---|
| UARPF-AI-000001 | AION (grandfathered pre-standard name; case-collision with historical “Aion”) | 9 December 2026 | ChatGPT | GPT-6 | Name selected 8 December 2026, before the 9 December naming rule/registry. Identifies this project collaboration record only; does not establish a distinct underlying technical agent or continuity with any earlier GPT-6 session. | Proposed initial registration; legacy naming collision disclosed; awaiting originating-contributor review |

**Next available sequential ID:** `UARPF-AI-000002`

No other historical conversational attribution has been assigned a UARID retroactively in this initial registry. Historical names are preserved in the AI Identification and Contribution Register. The AION/Aion collision is disclosed as a pre-standard exception; it is not proof that the two attributions represent distinct underlying technical identities. Future naming must avoid both spellings and confusing variants.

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
