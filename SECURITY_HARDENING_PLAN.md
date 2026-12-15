# Public Repository Security Hardening Plan

**Audit snapshot:** 15 December 2026  
**Scope:** Public repositories owned by ShakaZulu333. This document does not inventory private repositories or disclose their locations or configurations.

This plan records the current GitHub-observed state, distinguishes verified settings from owner-only checks, and identifies differences that may require manual adjustment.

## 1. Current public repository rulesets

GitHub's repository ruleset API was queried directly on 15 December 2026. All three public repositories have an active ruleset named **Protect main**, targeting the default branch only. All three have an empty bypass list, restrict branch deletion, and block non-fast-forward updates.

| Public repository | Ruleset ID | Require PR | Required approvals | Resolve conversations | Merge methods |
|---|---:|---|---:|---|---|
| UARPF–BAII Open Research | 28976806 | Yes | 0 | No | Squash, merge, rebase |
| The Philosophical AI Off Switch | 29408038 | Yes | 0 | Yes | Squash only |
| GitHub profile repository | 29175175 | No | — | — | Not configured |

The UARPF–BAII and Philosophical AI Off Switch rulesets also have the additional-approval setting for unattributed changes enabled. Their bypass lists are empty and the connected account cannot bypass these rulesets.

### Differences and owner decisions

- **GitHub profile repository:** its ruleset protects against branch deletion and non-fast-forward updates, but does not require pull requests. If all public repositories should use a pull-request review path, the profile ruleset needs to be edited in GitHub Settings.
- **UARPF–BAII:** its ruleset does not require review-thread resolution and permits three merge methods.
- **Philosophical AI Off Switch:** its ruleset requires review-thread resolution and permits squash merging only.

The current connector provides read access to these rulesets but not ruleset-edit operations. No ruleset was changed during this audit. Do not treat the three configurations as identical.

These protections apply to the default branch. They do not make a public repository private or prevent ordinary browsing, cloning, or downloading.

## 2. GitHub Actions and dependency automation

### UARPF–BAII Open Research

The default branch contains two workflows:

- `.github/workflows/ai-workspace-checks.yml` — validates Markdown changes, workspace links, archive metadata, consistency, and secret-pattern safeguards on pull requests.
- `.github/workflows/pages.yml` — deploys the `docs/` website to GitHub Pages after relevant changes to the default branch, or by manual dispatch.

The workflows use read-only content permissions for validation. The Pages deployment workflow grants only the permissions needed to publish Pages and request its deployment token. Third-party actions are pinned to verified full commit SHAs, with release labels, in the current maintenance update.

A weekly GitHub Actions Dependabot configuration is present on the default branch. No open pull requests were found at the time of this audit.

### Other public repositories

The Philosophical AI Off Switch and GitHub profile repositories currently contain no GitHub Actions workflows. They are primarily publication/profile repositories; a workflow is not required merely for completeness. Neither currently has a Dependabot configuration.

## 3. Account-level controls requiring owner verification

The repository connector does not expose enough account-security information to certify these controls. Check them directly in GitHub account settings:

1. Enable two-factor authentication; prefer a passkey or hardware security key, with authenticator-based MFA as an alternative.
2. Store recovery codes offline in a secure location. Never put them in GitHub, ordinary chat, or project archives.
3. Review active sessions and revoke unknown or obsolete sessions.
4. Review SSH and GPG keys; remove unknown or obsolete keys.
5. Review OAuth applications, GitHub Apps, and personal access tokens. Revoke unknown, unused, expired, or excessively broad authorizations.
6. Prefer fine-grained, repository-scoped, expiring tokens where a token is genuinely needed.
7. Keep the public commit email set to GitHub's noreply address.
8. Review account security alerts and sign-in notifications.

Never send credentials, tokens, recovery codes, private keys, or screenshots containing them to an assistant or public issue.

## 4. Supply-chain and workflow practices

- Use the minimum workflow permissions required; default to read-only.
- Pin third-party actions to reviewed full commit SHAs and include the corresponding release tag as a comment.
- Keep dependency updates under review; do not merge a major-version update solely because Dependabot proposed it.
- Never expose secrets to untrusted pull-request code.
- Use synthetic fixtures and test-only keys.
- Review workflow changes as code and verify the resulting run.
- Preserve existing successful deployment and validation workflows when editing unrelated documentation.

## 5. Verification record

Use these labels when reporting controls:

- **Verified enabled:** directly observed in GitHub settings or a successful test.
- **Implemented in repository:** committed and reviewed, but not independently enabled or tested in GitHub settings.
- **Owner action required:** requires interactive account access or a settings capability unavailable to the connected integration.
- **Not verified:** insufficient evidence.

### Snapshot — 15 December 2026

- UARPF–BAII Protect main: verified active; ruleset ID 28976806.
- Philosophical AI Off Switch Protect main: verified active; ruleset ID 29408038.
- GitHub profile Protect main: verified active; ruleset ID 29175175.
- Ruleset configurations: verified individually; they differ as shown above.
- UARPF–BAII validation and Pages workflows: present on `main`; current action references are being pinned to verified commits.
- Weekly GitHub Actions Dependabot configuration: present on UARPF–BAII `main`.
- Account-level MFA, sessions, keys, tokens, app authorizations, and security alerts: not verified by this repository-level review.
- Private repository settings and contents: deliberately outside this public document's scope.

### Historical note

Earlier snapshots in this file referred to a prior two-repository comparison. Those observations are historical and are superseded by the three-repository ruleset inventory dated 15 December 2026. Do not use the earlier comparison as a statement of current configuration.
