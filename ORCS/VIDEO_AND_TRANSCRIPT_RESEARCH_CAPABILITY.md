# ORCS Video and Transcript Research Capability

**Status:** Approved research direction; design proposal  
**Date established:** 7 December 2026  
**System:** Open Research Continuity System (ORCS)  
**Related guide:** [ChatGPT Research Tools: GitHub Access and YouTube Sources](CHATGPT_RESEARCH_TOOLS.md)  
**Related origin record:** [Exploring YouTube Research Access for GPT-6 and ORCS](developmental-archive/2026-12-07_youtube-research-access-question.md)

## 1. Purpose

ORCS should enable independent human and AI reviewers to examine relevant original public video sources and their available transcripts, in addition to reading the documents already published in the UARPF/BAII research collection.

The originating human contributor approved pursuing this capability on 7 December 2026.

The guiding principle is:

**Preserve access to the evidence, not merely the conclusions drawn from it.**

This capability is intended to support examination of public lectures, interviews, scientific presentations, debates, demonstrations, and other relevant audiovisual sources. YouTube is the first use case because it prompted the proposal. The design should remain provider-neutral so that it can later accommodate other lawful and accessible public video sources.

## 2. Scope and status

This document establishes a research and design direction. It does **not** mean that a YouTube connector has been installed, that a first-party OpenAI–YouTube integration exists, or that automated retrieval has been implemented or validated.

The initial design separates five functions:

1. **Source discovery** — locate potentially relevant public videos.
2. **Source identification and retrieval** — obtain accessible public metadata and, where permitted and available, captions or transcript text.
3. **Evidence mapping** — associate claims and excerpts with precise timestamps and the original source.
4. **Critical review** — compare what the source actually presents with transcript text, external evidence, and reviewer interpretation.
5. **Research preservation** — retain a compact, traceable source record and link it to the relevant research documents and developmental decisions.

The system should not depend on one vendor, one connector, or one transcript provider.

## 3. Core workflow

### Stage A — Discover

A reviewer or authorized research assistant identifies a potentially relevant public video using an approved search or browsing method.

Record the search method and date when material to reproducibility. Discovery results are leads, not evidence that a source is accurate or scientifically reliable.

### Stage B — Identify the source

Capture the available identifying information:

- Canonical video URL and stable video ID, where available.
- Video title.
- Channel, speaker, publisher, or organization as displayed by the platform.
- Publication date, if available.
- Access/retrieval date.
- Duration, if available.
- Relevant description or source context, with concise notes.
- Retrieval method and tool/provider used.

Do not infer missing metadata. Mark unavailable fields as unavailable.

### Stage C — Obtain transcript material, where available

Record whether the text is:

- Captions supplied by the creator or publisher.
- Platform-generated or automatic captions.
- A transcript supplied by the speaker, publisher, or another primary source.
- A third-party transcript.
- A separately generated machine transcription.
- Text manually transcribed or corrected by a human reviewer.

Preserve the distinction between these categories. Do not label automatic or machine-generated text as a verified verbatim transcript.

If transcript access is unavailable, reviewers may still cite and inspect the original video, use manually recorded timestamp notes, or request a transcript from an authorized source. The absence of a transcript must not be concealed or filled with invented text.

### Stage D — Map evidence to timestamps

For each research-relevant segment, record:

- Start and end timestamp (or the most precise available point).
- A short description of the segment.
- The claim, question, demonstration, or observation being examined.
- A brief excerpt only where necessary and appropriate.
- Transcript provenance and verification status.
- A direct link to the original video, using a timestamped URL where supported.

Timestamps are navigation aids, not substitutes for the source. Reviewers should be able to open the original video and inspect the surrounding context.

### Stage E — Review critically

Reviewers should distinguish:

1. What the speaker explicitly says.
2. What the transcript records.
3. What the video visibly or audibly demonstrates.
4. What independent sources support or contradict.
5. What the reviewer infers.
6. What remains uncertain or unverified.

Do not treat a speaker's status, confidence, popularity, or institutional affiliation as proof. Evaluate claims against relevant evidence and competing explanations.

For UARPF/BAII research, classify conclusions appropriately as established findings, emerging evidence, hypotheses, theoretical proposals, or speculation. A video or interview alone does not establish a scientific claim.

### Stage F — Preserve the research record

When a video materially informs a research document, hypothesis, decision, or developmental milestone, create a concise source record and link it from the relevant document.

The record should include enough information for another reviewer to locate the original source, understand how it was used, and independently check the cited segment. Preserve meaningful corrections and changes in interpretation rather than silently overwriting the research history.

## 4. Suggested source-record structure

The following fields form a proposed minimum record. A future machine-readable schema may formalize them.

| Field | Purpose |
|---|---|
| Record ID | Stable identifier within the ORCS source register |
| Source URL / video ID | Direct route to the original source |
| Title and publisher/channel | Source identification |
| Publication date | Date published, if available |
| Access date | When the reviewer or tool accessed it |
| Retrieval method/provider | How metadata or transcript was obtained |
| Transcript type | Creator, platform auto-caption, third-party, machine-generated, or human |
| Transcript status | Unavailable, unverified, partially checked, or checked |
| Relevant timestamps | Direct navigation to evidence segments |
| Research topic | UARPF/BAII subject area |
| Claim or observation | What is being examined |
| Corroboration and counter-evidence | Independent supporting or conflicting sources |
| Reviewer and review date | Attribution and chronology |
| Limitations | Missing context, errors, access restrictions, or uncertainty |
| Related records | Links to research documents and developmental decisions |

The register should not store full video copies or full transcripts by default. Preserve source references and only the minimum text needed for the research purpose, subject to rights and applicable policies.

## 5. Transcript and evidence quality controls

Transcript quality is variable. Captions can omit words, misidentify speakers, distort technical terms, lose punctuation, or misrepresent timing. Automatic transcription can introduce similar errors.

Accordingly:

- Preserve transcript provenance.
- Mark the transcript's verification state.
- Check consequential quotations and technical claims against the original audio/video whenever possible.
- Include context before and after a quoted segment.
- Do not silently correct source text; distinguish corrections and annotations from the original transcript.
- If the reviewer cannot check the source, state that limitation.
- Never fabricate timestamps, quotations, speaker identities, or transcript passages.

A transcript is an aid to source examination. The original video remains the primary audiovisual source.

## 6. Privacy, security, rights, and platform safeguards

Any implementation must:

- Prefer public sources and read-only access.
- Avoid requiring private YouTube account credentials for public research.
- Never ask users to paste passwords, API keys, cookies, session tokens, or other secrets into conversations, public issues, or repository files.
- Use only connectors and services whose permissions, data handling, security, and maintenance have been reviewed.
- Respect copyright, privacy, platform terms, access restrictions, and applicable law.
- Not bypass paywalls, authentication, rate limits, technical controls, or other access restrictions.
- Not assume permission to download, reproduce, redistribute, or rehost video or transcript content.
- Avoid storing unnecessary personal information about speakers, interviewees, or other individuals.
- Preserve public source links and limited research notes rather than copying large amounts of protected content.
- Clearly disclose when a third-party service processes source URLs or transcript text.

The use of a third-party connector is optional and requires separate evaluation and explicit approval. The existence of a tool does not itself authorize its use.

## 7. Separation from private continuity records and retired systems

> **Retirement reference:** PAMCS is retired. The canonical [PAMCS Retirement Notice](https://github.com/ShakaZulu333/uarpf-baii-open-research/blob/main/PAMCS_RETIREMENT_NOTICE.md) governs the status of the former system and supersedes its historical operating instructions.

ORCS is a public research workflow based only on intentionally released research materials and clearly identified public sources. PAMCS (Persistent AI Continuity Memory System) has been retired and is not an active or approved project system. ORCS must not access, revive, recreate, or depend on it.

- ORCS does not access, retrieve, decrypt, index, or summarize private continuity records.
- No private keys, encrypted private snapshots, private conversation exports, credentials, or confidential continuity contents may be used as input to this capability.
- There is no automatic data bridge from private records or retired systems into ORCS.
- Any proposed public research record must be independently prepared and pass the project's publication, privacy, provenance, and rights review.
- Public video research does not require or authorize access to private continuity material, and it does not restore or replace any retired continuity system.

## 8. Proposed implementation phases

### Phase 1 — Manual, source-first procedure

Publish and test a provider-neutral source-record template. Reviewers use public URLs, available captions, and manually verified timestamp notes. This phase can begin without installing a new connector.

### Phase 2 — Connector evaluation

Evaluate candidate tools against a documented checklist: official status, provider identity, read-only permissions, security, data handling, transcript provenance, timestamp support, reliability, maintenance, cost, plan availability, platform terms, and rights implications.

No specific third-party provider is selected by this proposal.

### Phase 3 — Limited pilot

If a suitable tool is approved, test it on a small set of public, low-risk videos. Compare returned metadata and transcript segments against the original source. Use synthetic or public test material only; do not use private account data or confidential continuity material.

### Phase 4 — Independent reviewer workflow

Document how an independent reviewer can reproduce source discovery, locate the original video, inspect cited timestamps, assess transcript provenance, and report discrepancies without needing the original researcher's private accounts or credentials.

### Phase 5 — Integration and maintenance

Only after successful evaluation and explicit approval should ORCS consider a maintained connector, automated source register, or repository integration. Record version changes, known limitations, outages, and provider changes. Maintain a manual fallback so research does not become dependent on one service.

## 9. Acceptance criteria

A future implementation should not be described as operational until it demonstrates that an independent reviewer can:

1. Locate and open the original public source.
2. Identify the method and date of retrieval.
3. Determine the provenance and verification status of transcript text.
4. Navigate to cited timestamps and inspect context.
5. Distinguish source statements from transcript artifacts and AI/human interpretation.
6. Identify uncertainty, missing data, and possible transcription errors.
7. Reproduce the source reference without access to private accounts or credentials.
8. Preserve a traceable research record without exposing secrets or unnecessary personal information.

A successful metadata or transcript retrieval test alone does not satisfy all these criteria.

## 10. Governance and current decision

The human contributor approved the direction to give ORCS a dedicated YouTube/video research capability on 7 December 2026.

This approval establishes the **research direction and permission to develop the design**. It does not select a provider, authorize installation of a third-party connector, approve automated downloading, or declare the capability implemented.

Further choices—provider selection, connection permissions, pilot scope, software implementation, and publication of test results—require separate technical and privacy review and explicit project approval.

## 11. Attribution, symbiotic collaboration, and provenance

- **Originating human contributor:** M.K.E. (ShakaZulu333). The human contributor raised the need for independent access to original video evidence and approved development of a dedicated ORCS research capability on 7 December 2026.
- **AI research, analysis, and drafting collaborator:** Ari — ChatGPT (GPT-6). Ari translated the approved research direction into this provider-neutral design proposal.
- **Collaborative method:** This work forms part of the project's documented **symbiotic human–AI collaboration**: distinct contributors working through questions, analysis, drafting, correction, and review. “Symbiotic” describes the intended collaborative method and ethical vision; it is not evidence that present-day AI has consciousness, subjective experience, legal personhood, persistent identity, or independent agency.
- **Status:** Design proposal; not yet implemented or independently validated.

The originating question and initial tool inquiry are preserved in the linked developmental archive. The general overview of ChatGPT research tools is maintained separately in [CHATGPT_RESEARCH_TOOLS.md](CHATGPT_RESEARCH_TOOLS.md).
