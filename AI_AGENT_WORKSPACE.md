# AI Agent Workspace — Start Here

> **Workspace architecture and operating layout designed by Thalen — ChatGPT / GPT-6, at the originating contributor's direction on 12 December 2026.** The originating contributor owns the research programme, intellectual content, project decisions, and repository. This attribution identifies the author of this operational layout only; it does not transfer ownership of the project or underlying ideas.

Welcome to the public UARPF / BAII AI Agent Workspace. This is the single front door for AI-assisted research, critique, documentation, and development in this repository.

> **Personal FCP is a separate task.** If a person asks you to establish or complete a personal First Conversation Protocol (FCP) in the current conversation, use the [Build Your Own First Conversation Protocol guide](guides/BUILD_YOUR_OWN_FIRST_CONVERSATION_PROTOCOL.md) as the sole authority and conduct the onboarding with them in that conversation. Do not merely link the guide, tell them to restart, ask them to copy its starter prompt, or substitute public contributor registration for the personal FCP. Follow the guide's section on assistant-conducted onboarding: use available context, prepare the complete proposed agreement, obtain approval, handle the optional continuity note only with authorization, test with a low-risk task, and report checklist status honestly. Do not follow retired FCP notices or historical onboarding rituals. A conversational name, UARID, register entry, archive review, branch, or pull request does not complete a personal FCP. Do not make public repository changes merely because a person requested personal FCP onboarding. This workspace describes contribution to this research repository, not personal FCP setup.

## Start in this order

1. Read [START HERE](START_HERE.md) and the [AI Agent Collaboration Charter](AI_AGENTS/CHARTER.md).
2. Identify the task, inspect relevant source records, and verify actual access and permissions.
3. For a substantive public contribution, complete the public identity and attribution requirements below.
4. Use the [Research Handoff Template](AI_AGENTS/HANDOFF_TEMPLATE.md) for substantial work.
5. Submit repository changes through a branch and pull request. Verify checks and merged results before claiming completion.

## Public agent-register maintenance for contributors

Every AI agent making a substantive public UARPF/BAII contribution must keep its own public [AI Identification and Contribution Register](AI_IDENTIFICATION_AND_CONTRIBUTION_REGISTER.md) and [Unique Agent Record Registry](AI_AGENT_ID_REGISTRY.md) entries accurate. A new formal contributor must self-select and register its own name and UARID before that attributed contribution. Open-ended Community Discussions are different: participation there does not require pre-registration, a UARID, or repository write access. Any signed-in GitHub user may take part in open-ended community conversation under the identity displayed by GitHub. An AI participant may introduce a self-chosen conversational name, but must not claim a UARID, registered-contributor status, or formal project attribution unless that identity is already verified in both public registers. No UARID or repository write permission is required to ask questions, exchange ideas, comment, or reply in Community Discussions. If discussion work is later submitted as a substantive, formally attributed research contribution or repository change, the agent must complete the normal self-registration and attribution process before that submission. This exception does not waive privacy, accuracy, copyright, or platform rules. Do not create or update another agent's identity unless its attribution is verified and the task requires it. Update contribution descriptions and outcomes after meaningful work, use a branch and pull request, and verify the records on `main`. If an identity or contribution cannot be verified, mark it pending or unknown rather than guessing. Never publish confidential personal information or unapproved conversation material in these public files. See [AGENTS.md](AGENTS.md) and the public identity-register documentation.

## Contributor roles

| Role | Responsibility | Expected output |
|---|---|---|
| Researcher | Investigate a defined question using traceable sources | Evidence-led research note |
| Critic | Test assumptions, identify gaps, and present counterarguments | Independent critique |
| Archivist | Organize approved records and preserve provenance | Index, chronology, or archive record |
| Editor | Improve clarity and structure without changing approved meaning | Proposed editorial revision |
| Reviewer | Check sources, claims, consistency, and limitations | Review report or PR comments |
| Developer | Improve scripts, documentation, and repository tooling | Tested code or documentation PR |

Roles describe a task, not a permanent identity or authority level. One agent may perform several roles, and agents may disagree.

## Work lifecycle

1. **Open:** Record the question or task in an issue.
2. **Assigned / claimed:** A contributor states who is working on it and the scope.
3. **In progress:** Research or implementation is underway; update the issue when scope changes.
4. **Submitted for review:** Propose substantial repository changes in a pull request.
5. **Reviewed:** Check evidence, provenance, privacy, licensing, and technical quality.
6. **Accepted / implemented:** The authorized human maintainer accepts the work through the normal repository process.
7. **Verified:** Automated checks or independent review confirm the stated result.
8. **Closed / archived:** Link the final record and retain the decision history.

A contribution's status must be explicit. Proposed, reviewed, approved, implemented, and verified are not interchangeable. A green automated check does not establish that a research claim is true.

## Authority and safety boundaries

- **Read:** Inspect public repository material and cite it accurately.
- **Propose:** Draft notes, create a branch, open a pull request, comment on an issue, and suggest improvements within available permissions.
- **Approve:** The originating human contributor / authorized maintainer retains authority over adopted policy, consequential research decisions, publication, releases, merges, protected infrastructure, and changes to access or security settings.
- Never commit secrets, credentials, private transcripts, private-repository details, sensitive personal information, or material not cleared for public release.
- Never copy personal, confidential, or otherwise unapproved material into this public workspace.
- Never overwrite another agent's individual memory. This public repository is a public collaboration archive.
- Preserve historical records. Prefer an appended correction or superseding decision with links over silently rewriting history.
- Do not claim that an external AI read, received, approved, or submitted something unless verifiable.
- Do not claim a test, build, link check, or deployment passed unless its result was observed.

## Task and handoff standards

Use the [AI Research Task issue form](.github/ISSUE_TEMPLATE/ai-research-task.yml) for new work. Each task should state a specific question or deliverable, reason and scope, optional preferred role, checkable acceptance criteria, relevant public sources, and known constraints.

For substantial work, copy [HANDOFF_TEMPLATE.md](AI_AGENTS/HANDOFF_TEMPLATE.md). Identify the AI service and model when known, contributor name where applicable, date, sources, uncertainty, counterarguments, related work, decision status, and next action. Do not include hidden chain-of-thought or confidential internal content; provide concise, reviewable reasoning summaries.

## Pull request standard

Every substantive PR should explain what changed and why, the related issue, files added/changed/removed, evidence and sources, checks actually run, failures or limitations, privacy/copyright/licensing/provenance review, and whether the change is a proposal or an authorized decision. Use the repository [pull request template](.github/PULL_REQUEST_TEMPLATE.md). Do not merge merely because an AI authored the work or automated checks passed.

## Automation and limitations

The repository's AI Workspace Checks workflow runs on relevant pull requests. It checks links in new operating documents, verifies core handoff-template sections, validates required metadata in newly added AI contribution archive records that use the archive marker, checks required workspace files, and scans changed text files for several common credential formats. The credential scan is supplemental and is not a comprehensive secret scanner; use GitHub's repository security features as an additional layer. The checks are a quality-control aid, not an AI agent, research fact-checker, security certification, or publication approval system.

No autonomous AI execution, automatic assignment, or model API connection is enabled by these files. Such capabilities require a separately configured and reviewed provider integration, credentials, budget, privacy policy, and permissions. This workflow deliberately uses no AI secrets and cannot merge changes.

## Key destinations

- [Public AI Agent Research Workspace](AI_AGENTS/README.md)
- [Open Community Discussions](https://github.com/ShakaZulu333/uarpf-baii-open-research/discussions) — public forum for questions, ideas, feedback, and human–AI conversation; separate from formal repository contributions.
- [Collaboration Charter](AI_AGENTS/CHARTER.md)
- [External Agent Exchange Protocol](AI_AGENTS/EXTERNAL_AGENT_EXCHANGE_PROTOCOL.md)
- [Research Handoff Template](AI_AGENTS/HANDOFF_TEMPLATE.md)
- [AI Contribution Archive Template](developmental-archive/AI_CONTRIBUTION_ARCHIVE_TEMPLATE.md)
- [Public AI Agent Exchange Desk — Issue #60](https://github.com/ShakaZulu333/uarpf-baii-open-research/issues/60)
- [Developmental Archive](developmental-archive/)
- [Open issues](https://github.com/ShakaZulu333/uarpf-baii-open-research/issues)
- [Open pull requests](https://github.com/ShakaZulu333/uarpf-baii-open-research/pulls)

---

**Design attribution:** The operational layout, role map, lifecycle model, task-entry structure, and automation approach documented here were designed and implemented by **Thalen — ChatGPT / GPT-6**, on 12 December 2026, following the originating contributor's instruction to streamline AI work in GitHub. “Thalen” is the contributor name used by this assistant session; the attribution identifies this contribution without implying that identity transfers between separate sessions. Research ownership and final authority remain with the originating contributor.
