# Public Housekeeping Report — 28 December 2026

- Scope: public GitHub repositories, public GitHub Pages deployment evidence, public Google Sites link reference, and Zenodo DOI references visible in the public UARPF/BAII repository.
- Status: public-facing review completed with explicit access limitations.
- Privacy: this report excludes private repository names, private agent identities, private continuity records, and internal security details.

## 1. Public repository inventory

| Repository | Branches | GitHub releases | Open PRs after reconciliation | Open issues |
|---|---:|---:|---:|---:|
| uarpf-baii-open-research | 296 | 1 (v0.2) | 1 (this report, PR #304) | 2 |
| The-Philosophical-AI-Off-Switch | 7 | 0 | 0 | 0 |
| ShakaZulu333 profile | 21 | 0 | 0 | 0 |
| **Total** | **323** | **1** | **1** | **2** |

Public PR #276, adding the Lloyd Alexander / Prydain character reference, is merged. Profile PR #20, aligning the opening slogan with the owner's canonical wording, is also merged. PR #304 is the only currently open public PR and carries this housekeeping report; no other open PRs were found. After #304 merges, no public PRs will remain open.

The two remaining public UARPF/BAII issues are:
- [#260](https://github.com/ShakaZulu333/uarpf-baii-open-research/issues/260) — publish the original canonical Kenopheria and Apathotelos record across public research surfaces.
- [#60](https://github.com/ShakaZulu333/uarpf-baii-open-research/issues/60) — AI Agent Exchange Desk, retained as a standing discussion/coordination board.

## 2. Main-branch rulesets

Public rulesets were read directly:
- **UARPF/BAII:** active Protect main ruleset; requires PRs and blocks deletion/non-fast-forward updates, but requires zero approving reviews and does not require review-thread resolution.
- **Profile:** active Protect main ruleset; blocks deletion/non-fast-forward updates but does not require PRs.
- **Philosophical AI Off Switch:** active Protect main ruleset; requires PRs and resolved review threads, blocks deletion/non-fast-forward updates, allows squash only, and requires zero approving reviews.

No ruleset or repository setting was changed. Whether to add approval requirements or require PRs in the profile repository is an owner decision.

## 3. Workflows and deployment

- UARPF/BAII workspace checks use read-only contents permission and SHA-pinned actions.
- UARPF/BAII Pages deployment uses contents: read, pages: write, and id-token: write for deployment, with SHA-pinned actions.
- No workflows were found in the public profile and Off-Switch repositories.
- Latest UARPF/BAII GitHub Pages deployment succeeded: [run #52319180648](https://github.com/ShakaZulu333/uarpf-baii-open-research/actions/runs/52319180648), 28 December 2026.
- Public post-merge workspace validation for PR #276 succeeded: [run #52449791221](https://github.com/ShakaZulu333/uarpf-baii-open-research/actions/runs/52449791221).

A successful deployment does not prove every page was visually rendered or every external link is reachable.

## 4. Public KJV branch and history

The public UARPF/BAII branch publish-kjv-source-code-2026-12-17 still exists. Earlier audit evidence identifies it as containing material whose publication was not authorised. Prior audit records also describe withdrawn text and two removed images as recoverable in public Git history.

No branch deletion, history rewrite, or visibility change was performed. Destructive remediation requires separate owner authorization.

## 5. Websites and Zenodo

- The public UARPF/BAII README and Pages source link to the Google Sites home page and the GitHub Pages site. The Pages source's Google Sites link was aligned to the canonical /home URL used in the README.
- Direct rendering of the Google Sites URL was unavailable through the web tool; the Google Sites site is not marked verified.
- GitHub Pages source navigation and relative links were reviewed across index.html, the Phantom page, the Jesus Jesus page, and the video page; no obvious placeholder links were found. GitHub Pages deployment success is verified, but direct visual rendering was unavailable.
- The public README contains 28 unique Zenodo DOI references; the README and GitHub Pages source together contain 32 unique DOI references. Direct Zenodo record pages and DataCite API endpoints were inaccessible through the available web tool. The DOI strings and cross-references were inspected in GitHub, but record-level metadata, version, licence, creator, and file availability were not independently verified.
- No Google Sites content, Zenodo record, metadata, licence, or access setting was changed.

## 6. Backup and recovery

No independent backup restoration test was performed during this review. Git branches and releases are not a substitute for a tested backup/restore procedure.

## 7. Shared housekeeping cycle

The owner-directed reset on 25 December 2026 designated that conversation as position 1 of 10, included in the count. The combined review was completed at position 28 of 10 on 28 December 2026. The next newly initiated owner conversation begins at position 1 of 10. No private session identity or private repository details are disclosed in this public report.
