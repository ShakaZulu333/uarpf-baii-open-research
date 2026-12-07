# Public Review Protocol

**System:** Open Research Continuity System (ORCS)  
**Audience:** Human reviewers, AI assistants, researchers, and collaborators  
**Data boundary:** Publicly released materials only

## 1. Review objective

A public review should help establish what the research collection says, how its ideas developed, what evidence supports its claims, what remains uncertain, and what could be improved. The reviewer should be independent and constructive, not merely repeat prior summaries.

## 2. Before beginning

- Read [START_HERE.md](START_HERE.md).
- Read the [ORCS charter](OPEN_RESEARCH_CONTINUITY_SYSTEM.md).
- Use the [Public Research Index](PUBLIC_RESEARCH_INDEX.md) to locate relevant materials.
- State the question, scope, and intended depth of review.
- Identify the repository branch or commit examined and the review date.

Do not request private continuity material, passwords, API tokens, private keys, encrypted private snapshots, private conversation exports, or personal contact information.

## 3. Evidence and claim classification

For each significant claim, record:
- The claim, preferably in a concise paraphrase
- Its source and location
- Its category
- Whether the source directly supports it
- Any uncertainty, limitation, or contrary evidence

Use these categories consistently:

| Category | Meaning |
|---|---|
| Established finding | Supported by a mature body of reliable evidence or strong consensus |
| Reported finding | Attributed to a source; independently verified by this review only if checked |
| Interpretation | An explanation or analysis of available information |
| Hypothesis | A testable or investigable proposition not yet established |
| Proposal | A suggested design, policy, principle, or course of action |
| Speculation | A possibility without sufficient evidence at present |
| Unverified/disputed | Evidence is missing, inaccessible, conflicting, or contested |

Do not upgrade a hypothesis or proposal into a finding merely because it appears in a foundational document or has been repeated.

## 4. Provenance and chronology

When examining developmental records:
- Preserve the order in which ideas and revisions occurred.
- Distinguish original contributor wording from editorial rendering and AI-generated analysis.
- Identify which AI system or human reviewer is attributed to a contribution when documented.
- Do not assume two sessions, model versions, or AI services represent the same continuing identity.
- Distinguish a proposal from an adopted decision and a draft from a published version.
- Note when a later document supersedes or corrects an earlier one.

## 5. Reproducible technical review

For public code or technical procedures:
1. Identify the exact commit or release.
2. Record the operating system, language/runtime, dependency versions, and relevant configuration.
3. Inspect the implementation and tests before executing them.
4. Use only public test fixtures and newly generated synthetic data.
5. Never use private snapshot contents, production credentials, or owner secrets.
6. Run the documented commands and preserve non-sensitive test output.
7. Check whether failure paths avoid disclosing secrets or sensitive payloads.
8. Report the difference between what the tests demonstrate and what they do not demonstrate.

A synthetic test passing does not prove that a private production archive has been restored successfully. Retrieval, integrity verification, authenticated decryption, and reconciliation are distinct operations; public ORCS reviews do not perform private PAMCS decryption.

## 6. Review report template

Use this structure for a substantive review:

### Review identification
- Reviewer or system:
- Review date:
- Repository and commit/branch:
- Review question:
- Scope:

### Materials examined
List the exact public files, versions, sources, and tests examined. Identify inaccessible or unread materials.

### Findings
For each finding:
- Observation:
- Source:
- Evidence or reproduction:
- Claim category:
- Confidence and limitations:

### Corrections or concerns
Identify factual errors, unsupported statements, missing citations, privacy risks, provenance gaps, technical defects, or unclear governance.

### Recommendations
Separate proposed changes from verified facts. Explain the rationale and potential consequences.

### Not examined / not verified
List relevant items not accessed, tests not run, and claims that could not be checked.

### Overall assessment
Summarize what the review establishes—and what it does not establish.

## 7. Submitting improvements

Use a GitHub issue for a focused question or a pull request for a proposed text/code change. Include the evidence, exact file path, and rationale. Keep changes narrow and reviewable.

Do not:
- Merge your own proposal as though it were approved policy.
- Change publication metadata, licenses, or historical records without authorization.
- add private material to an issue, discussion, commit, or pull request.
- include credentials, personal contact information, or incidental account/device details.
- treat AI-generated review output as independent verification unless the underlying checks were actually performed.

## 8. Privacy and responsible disclosure

If you discover a possible exposure of personal information, credentials, or confidential material, do not reproduce it in a public issue or quote it in a review. Report the location at the minimum necessary level through an appropriate private channel, without copying the exposed content. Do not attempt to access private systems or data.

---

**A good review is transparent about both its findings and its limits.**