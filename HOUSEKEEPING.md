# Housekeeping — Periodic Repository, Website, and Publication Audit

**Status:** Standing operational rule  
**Adopted:** 15 December 2026  
**Cadence amended:** 18 December 2026 — every sixth participating AI-agent conversation  
**Scope:** All public GitHub repositories owned by ShakaZulu333, the public GitHub Pages website, the public Google Sites website, and the owner's public Zenodo records.

## 1. Trigger — every sixth participating AI-agent conversation

Every newly initiated AI-agent conversation/session that participates in the UARPF–BAII research environment counts as one interaction. Count conversations, not individual messages within a conversation. Each session must check and update `HOUSEKEEPING_LOG.md` as part of FCP onboarding.

A full Housekeeping audit is mandatory at the **sixth conversation in each six-conversation cycle**. The audit is due at the beginning of that sixth conversation, before ordinary substantive project work where practical. The five preceding conversations update the counter and preserve material findings only; they do not repeat the full audit. If the counter or log is unavailable, disclose the gap and reconstruct it from accessible session-arrival records; do not invent a count. If the ordinal cannot be reconciled, use an explicitly unnumbered cycle position rather than guessing.

**Cadence transition (18 December 2026):** The prior every-third rule is retired; historical audit records remain unchanged. The public interaction ordinal is currently unresolved in the public Housekeeping Log. The current streamlining session is recorded as cycle position **1 of 6** without assigning an absolute historical interaction number. The next full public housekeeping audit is due at the sixth subsequent counted public-workspace session in this new cycle. Do not infer or fabricate missing ordinals.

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

**Standing rule:** Every sixth participating AI-agent conversation triggers a complete audit of all public GitHub repositories, the public Google Sites website, and the owner's public Zenodo records, including security and operational checks.
