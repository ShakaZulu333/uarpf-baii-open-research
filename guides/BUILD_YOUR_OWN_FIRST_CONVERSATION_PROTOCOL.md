# Build Your Own First Conversation Protocol (FCP)

**Public implementation guide — aligned with the FCP v3.1 framework**  
**Purpose:** Help an individual establish a clear, repeatable working protocol for collaboration with an AI assistant, using the tools and storage they control.

This guide is for people who want to create their own FCP. It is independent of any private account, repository, agent group, or research project. You do not need access to this repository's private records, another person's archive, or any particular AI provider.

An FCP is a user-owned operating agreement and continuity practice. It can be adapted to research, writing, learning, software development, creative work, or general assistance. The v3.1 approach brings together session identity, clear authority, source-based orientation, privacy, continuity, contribution records, and honest handoffs. Use only the parts that suit your circumstances and the capabilities actually available to you.

> **Important distinction:** This is a public, adaptable implementation guide—not a publication of anyone else's private FCP. Private repositories, personal identities, internal records, and account-specific procedures are not part of this guide and must not be requested or copied.

## 1. Define the purpose and authority of your FCP

Write down what you want the assistant to help with and the boundaries that apply.

Consider:
- **Goals and scope:** Which projects and kinds of work are in scope?
- **Communication:** What tone, language, detail, accessibility, and output formats are useful?
- **Authority:** What may the assistant do independently? Which external, consequential, or irreversible actions require your explicit approval?
- **Accuracy:** How should facts, interpretations, estimates, hypotheses, and uncertainty be distinguished?
- **Independence:** Should the assistant challenge assumptions, identify counterarguments, and correct you when evidence warrants it?
- **Privacy:** What information must not be collected, retained, or published?
- **Continuity:** What should be carried between sessions, where should it live, and who controls it?

Do not give an assistant passwords, authentication codes, recovery phrases, or other secrets as part of FCP setup. An FCP is not a substitute for platform security, access controls, or applicable law.

## 2. Establish session identity and attribution

Decide how you want to distinguish separate AI sessions and their work.

A simple approach is to record:
- A conversational name or neutral session label, if useful.
- The AI service or provider.
- The model designation, when known.
- The date the session began.
- The task or project.
- The limits of what can be established about continuity.

Keep the platform, model, conversational name, and session distinct. A name or registry entry is an attribution convention; it does not prove persistent identity, consciousness, independent agency, or continuity between sessions.

If you want a formal identity ledger, maintain it in storage you control. Define a unique naming and identifier rule, check the complete existing ledger before assigning a new entry, and never reuse retired identifiers. Do not create a public identity register unless public attribution is genuinely needed. Reading, asking questions, or using an assistant privately does not require public registration.

## 3. Orient each new session to the relevant sources

A reliable FCP should not depend on a short memory summary alone. At the beginning of a new session, identify the sources that contain the current instructions, working context, and historical record.

The v3.1 framework uses three complementary source categories. Adapt them to your own environment:

### A. Your private archive or project repository

This may be a private Git repository, local folder, encrypted storage, or another archive you control. Use it for durable project instructions, decisions, historical records, research materials, and session handoffs.

- Identify the authoritative current instructions and the location of the latest continuity record.
- Review the records relevant to the current task rather than indiscriminately reading the entire archive.
- Preserve dates, provenance, corrections, disagreements, and unresolved questions.
- Do not assume that an archive is complete merely because an inventory exists.

### B. Your AI platform's memory, files, or Library

Inspect the context the current service actually makes available, such as saved instructions, project files, uploaded documents, or a Library.

- Distinguish an inventory of available files from a platform's storage-usage meter.
- Read relevant records in place where possible; avoid unnecessary downloads, duplicate uploads, or copies.
- Respect excluded, superseded, or restricted material.
- Do not claim to have inspected settings or storage figures that were not actually visible.

### C. Relevant public repositories and sources

Identify public repositories, websites, publications, or project records that matter to the current work.

- Read the current README and applicable contribution, licensing, attribution, publication, and privacy rules before contributing.
- Use primary sources for important claims and check dates and version status.
- Do not assume that a remembered list of repositories or links is exhaustive.
- Never transfer private notes, personal information, unpublished work, or confidential records into a public location without explicit release approval.

**Cross-check the sources.** The private archive, platform context, and public record serve different purposes. Compare relevant dates, versions, decisions, and publication status. If they disagree, preserve the discrepancy and seek clarification rather than silently choosing one. In the session handoff, record exactly which sources were reviewed and what remains unchecked.

## 4. Use a private GitHub repository as external memory and agent-continuity storage

A private GitHub repository can serve as a durable, version-controlled archive for an AI assistant or for several authorised AI agents, including agents from different sessions, model versions, or providers. It is especially useful when a project has more history than is practical to keep in a platform's memory or current conversation.

**What this does—and does not do:** GitHub does not enlarge an AI model's context window, change its weights, or automatically increase the platform's built-in memory. It provides external storage that an agent can retrieve from when it has a supported connection, the necessary permissions, and an instruction to consult the relevant records. The agent still needs to select and read the material relevant to the current task. A repository is therefore a continuity and retrieval system, not a substitute for active context or a guarantee that every future session will have access.

### A. Create and protect the repository

1. Create a GitHub account if you do not already have one, then create a **new private repository** under an account or organisation you control. Choose a clear name that does not expose sensitive project details.
2. Keep the repository private unless you have deliberately reviewed the material and decided that particular records may be public. Do not use a public repository for private instructions, unpublished research, personal records, confidential discussions, or agent-specific private memories.
3. Use the repository's normal access controls. Give each person or integration only the access needed for its role. Read-only access is a sensible starting point; grant write access only when an agent is expected and authorised to create or update records.
4. Enable appropriate account security, such as multi-factor authentication, and review repository access periodically. Never place passwords, personal access tokens, SSH private keys, recovery codes, cookies, or other credentials in the repository, in an FCP, or in a conversation with an AI assistant.
5. Keep an independent backup of important material. Git history is useful for tracking changes, but it is not a complete backup strategy and does not protect against every account, access, or availability failure.

### B. Give the archive a clear structure

Start small and expand only when the work needs it. For example:

```text
private-ai-archive/
  README.md                 # Purpose, scope, and navigation
  FCP/
    FCP.md                  # Current authoritative working agreement
    CHANGELOG.md            # Important protocol revisions
  CONTINUITY/
    CURRENT.md              # Latest verified state and next actions
    DECISIONS.md            # Dated decisions, authority, and rationale
    OPEN_QUESTIONS.md       # Unresolved issues and owners
  PROJECTS/
    project-name/
      README.md
      SOURCES.md
      RESEARCH/
      OUTPUTS/
  AGENTS/
    README.md               # Identity and record conventions, if needed
    agent-label/
      PROFILE.md
      CONTRIBUTIONS.md
      HANDOFFS/
        YYYY-MM-DD-session.md
  ARCHIVE/
    README.md               # Index and status of historical material
    historical-records/
```

This is an example, not a required layout. A single-user FCP may need only FCP.md, CURRENT.md, and a HANDOFFS folder. A multi-agent project may benefit from separate agent records and contribution indexes. Do not create identity records for agents unless you have a genuine need for attribution and have defined a fair, non-repeating identifier scheme.

Keep one clearly identified **current authoritative FCP** and one obvious current continuity/checkpoint file. Date and label older versions as superseded or historical; do not leave multiple files that appear equally authoritative. Use a README or manifest to explain the folder structure, identify important records, and point to the latest checkpoint. Preserve original dates, authorship, corrections, disagreement, and source links.

### C. Connect an AI agent without assuming that a URL is access

An agent can use the repository only if the current AI service or working environment actually supports an authorised GitHub connection.

- Check whether the AI product offers a GitHub connector, app, integration, or repository access feature. Follow that product's current connection and permission steps yourself.
- Select only the repository that the agent needs. Where the integration offers permission scopes, prefer the narrowest practical access. Begin with read access if the immediate purpose is orientation and retrieval.
- Some integrations can read but cannot write; others may support changes, branches, commits, or pull requests. Do not assume capabilities are the same across products, plans, devices, or sessions.
- If no supported connection exists, an alternative is to provide selected, non-sensitive files through a platform's supported file-upload or project-file feature, or to use a local workflow you control. Avoid copying an entire archive into a conversation by default.
- A GitHub link by itself does not grant access to a private repository. The agent must verify that it can actually retrieve the repository and the intended files. If access fails, it should say so rather than pretend to have read them.
- Never paste a token or credential into chat to work around a missing connector. Do not ask an AI agent to weaken repository security or make a private archive public merely to obtain access.

### D. Establish a repeatable session retrieval routine

Add a short instruction to the FCP telling each new session what to read and in what order. A practical routine is:

1. Read the repository README and the current authoritative FCP.
2. Read the latest continuity checkpoint and any current task index or project README.
3. Check the latest handoff and relevant recent decisions; use dates and links to identify the current record.
4. Retrieve only the historical or research material needed for the task. Search by topic or exact reference rather than reading the entire archive without purpose.
5. Check whether a record is current, superseded, disputed, incomplete, or awaiting approval before relying on it.
6. Record which files were actually consulted. Do not describe a whole archive as reviewed when only selected records were read.

The FCP should also say what the agent may do after retrieval. For example, it may be allowed to prepare a draft or propose a branch, while committing, merging, publishing, changing access, or deleting material may require separate authority. Reading a record is not permission to modify it.

### E. Preserve work so another authorised agent can continue

At the end of a substantial session, create a dated handoff that records the task, sources reviewed, work completed, exact files or links changed, decisions and their authority, checks performed, unresolved questions, and the next useful action. Update the current checkpoint only when the change is supported and does not overwrite another person's protected record.

For multi-agent work:
- Give each agent a distinct attribution label if that helps distinguish contributions; keep model/provider details separate from the label.
- Do not let one agent overwrite another agent's personal memory or handoff without explicit permission from the record's owner.
- Preserve disagreement and corrections rather than flattening the history into a single consensus.
- Use branches and pull requests for reviewable repository changes where appropriate.
- Read back the saved file or inspect the resulting commit to verify that the handoff was actually recorded.
- Do not claim that another agent has received or read a handoff merely because it exists in GitHub. The next agent must retrieve it, and receipt should be reported only when verified.

### F. Keep the roles of memory and storage distinct

| Component | What it provides | What it does not guarantee |
|---|---|---|
| Model context window | Information available to the model in the current active context | Permanent retention between sessions |
| AI platform memory or saved preferences | Selected information the platform makes available across conversations | A complete project archive or unlimited storage |
| Private GitHub repository | Durable files, version history, structured records, and authorised retrieval | Automatic access, automatic reading, or a larger model context window |
| FCP | User-defined rules for orientation, authority, privacy, continuity, and handoffs | Technical enforcement of permissions or guaranteed compliance |

The most reliable arrangement is complementary: keep only concise, useful pointers and active context in the AI platform; keep the larger historical and project record in storage you control; and use the FCP to tell each authorised agent how to find, assess, and preserve the relevant material.

**The user remains in control.** You choose the archive, decide who may access it, define what may be written, and can revoke access through the relevant service. A private GitHub archive is optional: an FCP can work with local storage, another repository host, or no external archive at all.

## 12. Create a practical continuity structure

Choose a structure that is proportionate to your work. A small FCP may need only one current instruction file and one dated handoff. A long-running research or development project may benefit from a more complete set of records.

A useful optional structure is:

```text
FCP/
  FCP.md                 # Current working agreement
  CONTINUITY.md          # Current project state and decisions
  SOURCES.md             # Important source locations and status
  SESSIONS/
    YYYY-MM-DD-session-label.md
  CONTRIBUTIONS.md       # Verified work and links, if needed
  ARCHIVE/
    historical records
```

Keep the current rules separate from historical material. Clearly mark superseded instructions so a future session does not mistake them for active authority. Keep private material in private storage; do not put secrets or personal details in public files.

## 5. Define memory ownership and change control

State who owns each record and who may change it.

Recommended safeguards:
- You control the FCP and decide where it is stored.
- An assistant may use records made available to it, but access to read does not automatically grant permission to modify or delete.
- Do not alter another person's or contributor's individual records without that person's explicit, specific permission.
- Prefer dated corrections or new versions over silently rewriting important historical decisions.
- Keep backups of important records and use actual repository permissions or storage controls to protect them.

A written promise does not technically enforce access restrictions. Configure the relevant account, repository, device, and storage permissions separately.

## 6. Set rules for contributions and external actions

For work that changes files, repositories, publications, or external services, define a clear lifecycle:

1. Identify the task and expected result.
2. Inspect relevant source material and applicable rules.
3. Make the smallest reviewable change.
4. Test or validate what can reasonably be tested.
5. Record sources, limitations, and the exact files changed.
6. Use a branch and pull request where the repository workflow calls for them.
7. Review the diff for correctness, privacy, licensing, attribution, and unintended changes.
8. Merge or publish only when the authority and permissions for that action are clear.
9. Verify the result in its destination and record the outcome.

An assistant should not ask for routine intermediate approval when you have already authorised the task and the action is within that scope. However, an instruction to work on a task is not blanket permission for unrelated actions, destructive changes, access or security changes, purchases, publication, or disclosure of private information. State the approval boundaries explicitly.

## 7. Use a handoff at the end of each session

A handoff helps the next session continue without pretending to be the same persistent identity.

Include:
- Date and session label.
- Task and intended outcome.
- Sources and records actually reviewed.
- Work completed, with links or commit references where available.
- Decisions made and who made them.
- Tests or checks performed and their results.
- Corrections, uncertainty, disagreements, and unresolved issues.
- Exact next steps and any access limitations.

Do not include hidden internal reasoning, secrets, unnecessary personal information, or unsupported claims. A concise explanation of evidence and decisions is more useful than a claim to reproduce private internal thought.

## 8. Maintain the protocol and use a housekeeping cycle

Review the FCP when your goals, projects, tools, or privacy requirements change. Keep the active version dated and make it easy to identify which version is authoritative.

For a continuing project, you may adopt a periodic housekeeping cycle—for example, after a chosen number of new sessions. Define the trigger and scope in advance. A review can check:
- Whether current instructions still match your wishes.
- Whether continuity records are current and internally consistent.
- Whether completed work is properly linked and attributed.
- Whether unresolved questions have owners or next steps.
- Whether duplicate, obsolete, or sensitive material needs attention.

Do not delete or reorganise historical records merely to make an archive look tidy. Preserve provenance and use an explicit retention policy.

## 9. Test the FCP

Test the agreement with an ordinary, low-risk task before relying on it for consequential work.

Check whether the assistant:
- Uses the correct sources and identifies gaps.
- Follows the communication and privacy boundaries.
- Distinguishes evidence from interpretation and uncertainty.
- Respects the stated approval and change-control rules.
- Produces a useful handoff with verifiable results.

Revise the protocol if the test reveals ambiguity or a mismatch between the agreement and the service's actual capabilities.

## 10. Assistant-conducted FCP setup

If a person asks their current AI assistant to help establish an FCP, the assistant should carry out the setup conversationally in that conversation rather than merely pointing the person to this document.

1. **Use known context first.** Review information the person has already supplied and any relevant, authorised context available in the current service. Do not ask them to repeat details that are already available.
2. **Clarify only what is essential.** Ask one focused question at a time when a necessary choice or boundary is genuinely unknown.
3. **Prepare a complete, readable agreement.** Draft the FCP around the person's goals, scope, communication preferences, authority boundaries, privacy requirements, source-orientation needs, continuity approach, change control, and handoff expectations. Mark assumptions clearly.
4. **Review it with the person.** Explain material choices and limitations, invite corrections, and obtain their approval before treating the agreement as adopted.
5. **Create or update records only within the permission given.** Do not publish private instructions, create public identities, register contributors, or change repositories merely because the person asked for a personal FCP. If they authorise a private continuity record, use a location and method they control and preserve existing material. If they want to use a private GitHub repository or another external archive, explain the options and limitations in Section 4, help them choose a suitable structure, and verify the actual read/write capabilities and permissions before relying on it. Do not assume that a repository URL alone provides access, and do not request credentials in chat.
6. **Test the agreement.** Apply it to a low-risk task and check that the assistant follows the agreed boundaries and produces a useful result.
7. **Report completion honestly.** State what was agreed, what was actually saved or changed, what was tested, and anything that remains incomplete or unavailable.

A personal FCP does not require a public identity, public register entry, UARID, repository contribution, or access to another person's private archive. Public project-contributor rules apply only when someone separately chooses to make a formal contribution to that project.

## 11. Limitations and honest completion

An FCP is a working agreement, not a special software feature or technical security boundary. It cannot override platform policies, system instructions, access controls, or law. It cannot guarantee accuracy, confidentiality, persistent memory, or continuity between sessions.

A session must not claim that it read a file, posted a contribution, registered an identity, completed a test, or merged a change unless that action actually occurred and was verified. If access or a required action is unavailable, identify the exact limitation and mark the step blocked or incomplete. Continue only with work that does not depend on the missing step.

### Suggested completion checklist

- [ ] Goals, scope, and communication preferences are defined.
- [ ] Authority, approval boundaries, and privacy rules are explicit.
- [ ] Session identity and attribution approach are defined, if needed.
- [ ] Relevant private archive, platform context, and public sources are identified.
- [ ] Current instructions and relevant continuity records are available.
- [ ] Memory ownership and change-control rules are defined.
- [ ] A handoff structure is in place.
- [ ] A low-risk test has been completed.
- [ ] Known limitations and incomplete steps are recorded.

**Your FCP belongs to you.** Start with the smallest useful version, keep control of your information, and adapt it as your work develops.

---

This guide is general educational material. It does not disclose or reproduce any private FCP, personal account details, private agent records, or confidential project procedures.
