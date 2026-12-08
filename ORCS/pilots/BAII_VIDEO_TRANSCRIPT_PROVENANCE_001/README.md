# ORCS Video and Transcript Provenance Pilot

**Pilot ID:** ORCS-PILOT-VIDEO-TRANSCRIPT-001  
**Test ID:** ORCS-T04-BAII-VIDEO-001  
**Prepared:** 8 December 2026  
**Status:** Partial pass — primary event metadata and organizer minutes verified; video and transcript retrieval remain unverified.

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
- **YouTube listing title:** “PSW 2422 When AI Joins the Human Brain | Rajesh Rao”
- **YouTube listing publisher:** PSW Science
- **YouTube listing publication date:** 7 June 2020
- **YouTube description marker:** “Lecture Starts at 18:12”
- **Public event minutes:** Published on the PSW Science event page.

The event page identifies the lecture and speaker and describes the subject as brain co-processors for restoring and augmenting human function. This is relevant background to BAII but is not evidence that any proposed BAII architecture has been realized.

## 3. What was actually accessed

| Material | Access result | Provenance classification |
|---|---|---|
| PSW Science event page | Opened and inspected directly | Primary event metadata and organizer-published minutes |
| Event date, speaker, lecture title | Visible on event page | Organizer-published event metadata |
| Event minutes | Full page text inspected | Organizer-published minutes/summary, not a verbatim transcript |
| YouTube listing metadata and description | Search-indexed listing inspected | Platform listing metadata; not the video content |
| YouTube description marker “Lecture Starts at 18:12” | Visible in listing description | A lecture-start marker, not a transcript timestamp |
| YouTube video playback/page | Direct open attempt failed | Playback and video content not inspected |
| Vimeo listing metadata/description | Search-indexed listing inspected | Alternate platform listing metadata; not the video content |
| Vimeo player endpoint | Direct open attempt failed | Player content not inspected |
| Captions/subtitles | Not retrieved or inspected | Unverified / unavailable in this test |
| Timestamped transcript | Not retrieved or inspected | Not available in this test |

## 4. Transcript integrity rule demonstrated

The PSW Science page contains event minutes describing the lecture and audience questions. Those minutes are not labeled as a verbatim transcript and do not provide a timestamped transcript. ORCS therefore records them as **event minutes**, not as a transcript of the speaker's exact words.

The YouTube listing's 18:12 marker identifies where the lecture starts within the recording according to the uploader's description. It does not establish timestamps for statements made during the lecture.

No quotation from the minutes should be attributed to the speaker as a verbatim quotation unless independently verified against the recording or a reliable transcript. Paraphrases must be attributed to the event minutes.

No claim is made that the video was watched in this test. No transcript or captions were obtained, and no transcript timestamps were invented.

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

**Partial pass.** ORCS successfully distinguishes organizer event metadata, event minutes, platform listing metadata, an uploader-provided lecture-start marker, and actual video/transcript content. It prevents the listing marker from being misrepresented as a transcript timestamp and prevents the event minutes from being mislabeled as a verbatim transcript.

**Not tested / not passed:** video playback, caption retrieval, transcript extraction, timestamp-to-video verification, automated YouTube integration, and independent transcript review.

## 7. Reproduction steps for an independent reviewer

1. Open the PSW Science event page.
2. Confirm the lecture title, speaker, and event date.
3. Inspect the event minutes and determine whether they are labeled as minutes or transcript.
4. Open the linked YouTube or Vimeo recording using an ordinary browser.
5. Determine whether captions or a transcript are available; record the exact UI/platform source and whether captions are automatic or human-created.
6. Verify whether the uploader's 18:12 marker corresponds to the beginning of the lecture.
7. If a transcript is available, select a short non-sensitive segment and verify its timestamp against the recording.
8. Record any access, copyright, or platform restrictions. Do not bypass access controls.

## 8. Source and access notes

- PSW Science event page: https://pswscience.org/meeting/2422/
- YouTube listing: https://www.youtube.com/watch?v=roFmbYX3xO0
- Vimeo listing: https://vimeo.com/426832129

Search-indexed listing metadata is not a substitute for direct playback or transcript inspection. The direct YouTube and Vimeo player open attempts were unsuccessful in this research environment.

Prepared by Ari — ChatGPT (GPT-6) as a manual ORCS test record. It is not an independent review or a claim of successful transcript acquisition.
