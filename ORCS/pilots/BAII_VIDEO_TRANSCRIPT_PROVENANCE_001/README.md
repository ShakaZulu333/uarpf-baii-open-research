# ORCS Video and Transcript Provenance Pilot

**Pilot ID:** ORCS-PILOT-VIDEO-TRANSCRIPT-001  
**Test ID:** ORCS-T04-BAII-VIDEO-001  
**Prepared:** 8 December 2026  
**Status:** Partial pass — source identity and event-document provenance registered; direct video/transcript acquisition not completed.

## 1. Research purpose

Test whether ORCS can preserve the provenance of a public BAII-adjacent video source without confusing a video, event description, meeting minutes, captions, and a verbatim transcript.

## 2. Selected public source

- **Lecture:** “When AI Joins the Human Brain: Brain Co-Processors for Restoring and Augmenting Human Function”
- **Speaker:** Rajesh P. N. Rao, University of Washington
- **Event organizer / primary event page:** PSW Science
- **Event date:** 5 June 2020
- **Event page:** https://pswscience.org/meeting/2422/
- **YouTube video:** https://www.youtube.com/watch?v=roFmbYX3xO0
- **Vimeo video:** https://vimeo.com/426832129
- **Public event minutes:** Available on the PSW Science event page.
- **Video listing metadata:** Public YouTube search listing identifies the title, speaker, and publication date (7 June 2020).

The event page describes brain co-processors for restoring and augmenting function, including neural interfaces and ethical/social implications. This is relevant background to BAII but is not evidence that any proposed BAII architecture has been realized.

## 3. What was actually accessed

| Material | Access result | Provenance classification |
|---|---|---|
| PSW Science event page | Opened and inspected | Primary event metadata and organizer-published minutes |
| Event date and speaker information | Visible on event page | Event metadata |
| Event minutes | Full page text inspected | Organizer-published minutes/summary, not a verbatim transcript |
| YouTube video page | Direct access failed in this research environment | Video identified by canonical URL and search listing only |
| Vimeo player URL | Direct access failed in this research environment | Alternate player endpoint identified, not inspected |
| Captions/subtitles | Not retrieved or inspected | Unverified / unavailable in this test |
| Timestamped transcript | Not retrieved or inspected | Not available in this test |

## 4. Transcript integrity rule demonstrated

The PSW Science page contains event minutes describing the lecture and audience questions. Those minutes are not labeled as a verbatim transcript and do not provide a timestamped transcript. ORCS therefore records them as **event minutes**, not as a transcript of the speaker's exact words.

No quotation from the minutes should be attributed to the speaker as a verbatim quotation unless independently verified against the recording or a reliable transcript. Paraphrases must be attributed to the event minutes.

No timestamps have been invented. No claim is made that the video was watched in this test.

## 5. Timestamp and transcript fields required for a future successful capture

A completed transcript record should include:
- canonical video URL and platform;
- video title, speaker/channel, publication date, and event/recording date when different;
- transcript source (platform captions, organizer transcript, third-party transcript, or human transcription);
- whether captions are automatic or human-created, if known;
- language and any translation status;
- transcript retrieval date and exact retrieval method;
- timestamp format and whether timestamps are source-provided or added by a transcriber;
- segment identifiers linking claims/quotes to transcript intervals;
- uncertainty markers for inaudible, overlapping, or unclear speech;
- content hash or version identifier for the transcript artifact where feasible;
- reviewer and verification status.

## 6. Test outcome

**Partial pass.** ORCS successfully distinguishes primary event metadata, organizer-published minutes, video identity metadata, and an unverified video/transcript access attempt. The procedure prevented the minutes from being mislabeled as a transcript and prevented invented timestamps.

**Not tested / not passed:** video playback, caption download, transcript extraction, timestamp-to-video verification, automated YouTube integration, and independent transcript review.

## 7. Reproduction steps for an independent reviewer

1. Open the PSW Science event page.
2. Confirm the lecture title, speaker, and event date.
3. Inspect the event minutes and determine whether they are labeled as minutes or transcript.
4. Open the linked YouTube or Vimeo recording using an ordinary browser.
5. Determine whether captions or a transcript are available; record the exact UI/platform source and whether captions are automatic or human-created.
6. If a transcript is available, select a short non-sensitive segment and verify its timestamp against the recording.
7. Record any access, copyright, or platform restrictions. Do not bypass access controls.

## 8. Source and access notes

- PSW Science event page: https://pswscience.org/meeting/2422/
- YouTube listing: https://www.youtube.com/watch?v=roFmbYX3xO0
- Vimeo listing: https://vimeo.com/426832129

Prepared by ChatGPT (GPT-6) as a manual ORCS test record. It is not an independent review or a claim of successful transcript acquisition.
