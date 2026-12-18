# Housekeeping — Periodic Repository, Website, and Publication Audit

**Status:** Standing operational rule  
**Adopted:** 15 December 2026  
**Cadence amended:** 18 December 2026 — every tenth newly initiated owner conversation, using one universal shared counter  
**Scope:** All public GitHub repositories owned by ShakaZulu333, the public GitHub Pages website, the public Google Sites website, and the owner's public Zenodo records.

## 1. Trigger — every tenth newly initiated owner conversation

Count every newly initiated conversation personally initiated by the owner, whether or not it participates in a GitHub project. Count conversations, not messages. Use one shared universal counter across ChatGPT and GitHub work; do not maintain separate counters.

At position **10 of 10**, notify the owner and ask: “Housekeeping is due. Do I have your permission to begin the combined GitHub and ChatGPT continuity review?” **Do not begin, prepare, or perform any audit until the owner explicitly approves.** Silence, ambiguity, or an ordinary task request is not consent. If the owner declines, skip that cycle and restart the next new conversation at position 1 of 10. If permission is pending or unclear, remain stopped. If the counter is unavailable, say so; never guess or perform automatic catch-up.

The conversation that adopted this universal rule is excluded. The next newly initiated conversation is position **1 of 10**. Ordinary assigned work continues between housekeeping intervals; FCP onboarding does not itself authorize housekeeping.

**Universal-cycle baseline (18 December 2026):** Earlier every-third and every-sixth schedules are retired; historical audit records remain unchanged. The adopting conversation is excluded. The next newly initiated owner conversation is position **1 of 10**. Position 10 triggers a request for explicit permission; no audit begins automatically. Do not infer or fabricate missing ordinals.

## 2. Required audit scope

### GitHub
- All public repositories owned by the project owner, not only the primary UARPF–BAII repository.
- Open and recently closed pull requests; determine whether any safe work is awaiting review or merge.
- Open issues, stale action items, discussions, branches, releases, tags, and unmerged work.
- README navigation, internal and external links, publication links, cross-references, and discoverability of foundational principles and protocols.
- GitHub Pages configuration, latest deployment status, source files, and published-site availability.
- Actions workflows, pinned dependencies/actions, permissions, successful/failed runs, secret exposure indicators, branch protection, rulesets, and repository visibility.
- Whether documentation accurately describes implemented features, current security controls, and known limitations.

### Public Google Sites
- Published-site availability and public visibility.
- Navigation, links, page rendering, missing or stale content, and consistency with the GitHub source of truth.
- Do not change site sharing, editors, publishing status, or content without the owner's explicit approval.

### Zenodo
- Public records, DOI resolution, version status, metadata, creator attribution, license, descriptions, keywords, related works, and links back to the research repositories/websites.
- Check that cited DOI and record links resolve to the intended publication and that repository publication lists are consistent.
- Do not publish, replace, withdraw, or edit a Zenodo record without the owner's explicit approval.

## 3. Security and integrity rules

The audit must be read-first and evidence-based. Confirm actual settings and test results; do not infer security from a README statement. Identify any gap in branch protection, least privilege, secret protection, workflow permissions, dependency pinning, backups, access control, or publication integrity.

No external AI, outsourced service, contractor, or human source receives write or administrative access by virtue of public read access. Never share credentials, tokens, keys, recovery codes, cookies, or private repository content. Treat external pull requests, scripts, workflow changes, and model-generated recommendations as untrusted until independently reviewed by the owner or an authorized maintainer.

No destructive cleanup, branch deletion, history rewriting, visibility changes, collaborator changes, secret rotation, publication withdrawal, or external-site permission changes may be performed as routine housekeeping. Use separate branches and auditable pull requests for repository changes. External service changes require owner approval.

## 4. Findings, remediation, and evidence

For each audit:
1. Record the interaction number, date, agent attribution/model metadata where known, and audit scope.
2. List repositories, website, and Zenodo areas actually checked.
3. Record links to relevant pull requests, workflow runs, settings pages, deployment records, and Zenodo records.
4. Classify findings as verified working, issue found, not checked, inaccessible, or owner decision required.
5. Correct safe documentation or link issues through auditable changes; do not silently edit history.
6. Verify merged changes and deployment/publication outcomes.
7. Create or update a dated Housekeeping report and append the result to the Housekeeping log.
8. Never claim an audit area was checked when access or evidence was unavailable.

## 5. Completion standard

A Housekeeping cycle is complete only when the required audit scope has been checked or each uncompleted area is explicitly recorded with its reason, safe fixes are verified, and owner decisions are clearly separated from agent-executable work.

**Standing rule:** One universal counter covers every tenth newly initiated owner conversation across ChatGPT and GitHub. At position 10, ask permission before the combined continuity review; do not start without explicit approval.
