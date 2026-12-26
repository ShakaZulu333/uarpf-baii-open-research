# ChatGPT Research Tools: GitHub Access and YouTube Sources

**Purpose:** A practical orientation to tools and integrations that can help ChatGPT-supported research work with public repositories, videos, transcripts, and external information.  
**Project context:** UARPF / BAII / Open Research Continuity System (ORCS)  
**Last reviewed:** 7 December 2026

## Why this guide exists

A project contributor asked whether ChatGPT's GitHub access has an equivalent tool developed in collaboration with YouTube. That question points to a broader issue for open research: what kinds of external sources can an AI assistant work with, how are those sources accessed, and how can independent reviewers verify the results?

The key distinction is between:
- **A first-party or officially supported app integration** exposed within ChatGPT.
- **A third-party app, connector, MCP server, or API** that may be connected where the user's ChatGPT plan and interface support it.
- **Ordinary web access**, which may retrieve public webpages but does not guarantee access to video captions or transcripts.
- **User-supplied source material**, such as a public URL, downloaded transcript obtained lawfully, or text copied from a source the user is entitled to access.

These methods are not interchangeable. The availability of one does not imply the availability of another.

## GitHub: repository-oriented access

ChatGPT can, in supported configurations, use a GitHub integration to work with repository content. Depending on permissions and the connected tool's capabilities, this can support tasks such as inspecting files, understanding project structure, reviewing changes, and assisting with repository workflows.

Access is governed by the user's connection, repository permissions, and the capabilities enabled in the current ChatGPT environment. A GitHub connection should not be treated as blanket permission to access every repository or perform every possible action.

For this research collection, GitHub is the public source of versioned project documents, code, review history, and developmental records.

## YouTube: video and transcript access

The initial inquiry did **not** identify an official OpenAI–YouTube integration equivalent to the GitHub integration. This is a finding from the initial review, not a permanent claim that no such integration could ever become available. ChatGPT's app ecosystem and product capabilities can change.

There are third-party projects and services that advertise YouTube-related functions, including search, video metadata, captions, transcript retrieval, and transcript-library workflows. Examples examined during the initial inquiry:

- [YouTube MCP server](https://github.com/scandolo/youtube-mcp) — a third-party project describing YouTube search, video information, transcripts, and related functions.
- [Fabric](https://github.com/danielmiessler/Fabric) — an open-source workflow project that includes ways to work with video transcripts and other source material.
- [YouTube Transcript API](https://www.youtube-transcript.io/) — a third-party transcript service.

These examples are **not** official OpenAI products or evidence of an OpenAI–YouTube partnership. Their current maintenance, security, data handling, licensing, platform compliance, and compatibility should be evaluated before use. No recommendation to install or connect any of them is made by this guide.

Public YouTube pages may sometimes be accessible through ordinary browsing. That does not mean ChatGPT can always retrieve the video's captions, obtain a complete transcript, or reliably inspect every timestamp.

## How to assess a proposed tool

Before connecting any external service, establish:

1. **Provider and status:** Is it an official ChatGPT app, a third-party integration, or a user-operated tool?
2. **Capabilities:** Does it search videos, return metadata, retrieve captions, generate transcripts, or only process text supplied by the user?
3. **Permissions:** What account or repository permissions does it request? Can it operate read-only?
4. **Data handling:** What information is transmitted, retained, logged, or shared with the provider?
5. **Security and maintenance:** Is the code maintained, dependencies reviewed, and access appropriately limited?
6. **Terms and rights:** Does its use respect platform terms, copyright, privacy, and applicable access restrictions?
7. **Availability:** Is it supported in the user's ChatGPT plan, region, workspace, model, and interface?

Do not assume a tool is available to every ChatGPT user. Product features and connected-app availability can vary and change over time.

## Recommended ORCS approach: source-first and provider-neutral

ORCS should define a consistent evidence workflow before choosing a particular video provider or connector. A reviewer should be able to inspect the original source independently even if a connector later becomes unavailable.

For each video used as research evidence, preserve, where available:

- Original video URL and stable video identifier.
- Video title, channel or publisher, and publication date.
- Date the source was accessed.
- Exact timestamps for relevant statements or segments.
- Transcript text and its provenance.
- Whether the text is creator-provided captions, platform-generated captions, a third-party transcript, or a separate machine transcription.
- Human verification status and known gaps or errors.
- A clear separation between what the speaker said, what the transcript records, and what a human or AI reviewer infers from it.

Machine-generated captions and transcripts can contain omissions, substitutions, speaker-attribution errors, and timing inaccuracies. Unless checked against the source, they must be described as unverified aids rather than authoritative verbatim records.

## Privacy, copyright, and access safeguards

Any future ORCS workflow should:

- Prefer public sources and least-privilege, read-only access.
- Never require a reviewer to disclose private account passwords, API secrets, or unrelated personal information in a conversation, issue, or public repository.
- Avoid bypassing access controls, platform restrictions, or technical protections.
- Not assume permission to download, reproduce, redistribute, or rehost video or transcript content.
- Store only the source details and limited excerpts necessary for the research purpose, consistent with applicable rights and policies.
- Keep private PAMCS records, keys, and protected continuity data entirely separate. ORCS does not access or decrypt PAMCS.

## Current status

This document is an informational research guide, not an implementation specification or endorsement of a particular connector. The YouTube capability remains an option for future ORCS development, subject to technical evaluation, privacy review, rights review, and explicit project approval.

The originating question and the initial exploratory findings are preserved separately in the [developmental archive record](developmental-archive/2026-12-07_youtube-research-access-question.md).

## References

- [OpenAI Help Center: Connected apps in ChatGPT](https://help.openai.com/en/articles/11487775-connectors-in-chatgpt)
- [OpenAI Help Center: Apps in ChatGPT](https://help.openai.com/en/articles/11487775-connectors-in-chatgpt)
- [YouTube MCP server](https://github.com/scandolo/youtube-mcp)
- [Fabric](https://github.com/danielmiessler/Fabric)
- [YouTube Transcript API](https://www.youtube-transcript.io/)

**Provenance:** The originating question was raised by the human project contributor. An unnamed ChatGPT session (model reported as GPT-6) contributed the initial exploration and drafted this guide for public research orientation; its conversational name was not recorded in the source. Tool availability and third-party service details should be rechecked when this guide is next used.
