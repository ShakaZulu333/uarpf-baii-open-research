# Repository Security Hardening Plan

**Status:** Proposed controls and operator checklist; not a claim that every control is already enabled.  
**Scope:** Public repositories owned by ShakaZulu333, with particular attention to UARPF/BAII, ORCS, and the PAMCS privacy boundary.

## Confirmed repository-level observations

The connected GitHub inspection reported no protected branches or repository rulesets for the examined branches. The GitHub integration available for this work can read these settings but does not expose write operations for branch protection or rulesets. Therefore, the controls below require an administrator to configure them in GitHub Settings.

The public UARPF/BAII repository contains an encrypted PAMCS snapshot. Encryption is not equivalent to keeping the ciphertext private: the payload, metadata, size, and Git history are public. No decryption key was found in the inspected public snapshot. No live decryption or cryptographic authentication test was performed during the security audit.

## Required account-level controls (manual GitHub settings)

1. Enable two-factor authentication; prefer a passkey or hardware security key, with authenticator-based MFA as an alternative.
2. Store recovery codes offline in a secure location. Never place them in GitHub, the repository, ordinary chat, or project archives.
3. Review active sessions and revoke unknown or obsolete sessions.
4. Review SSH and GPG keys; remove unknown or obsolete keys.
5. Review OAuth applications, GitHub Apps, and personal access tokens. Revoke unknown, unused, expired, or excessively broad authorizations.
6. Prefer fine-grained, repository-scoped, expiring tokens where a token is genuinely needed.
7. Keep the public commit email set to GitHub's noreply address.
8. Review account security alerts and sign-in notifications.

Never send credentials, tokens, recovery codes, private keys, or screenshots containing them to an assistant or public issue.

## Required repository rulesets

Create a ruleset for the default branch of each public repository:

- Require pull requests before merging.
- Block force pushes and branch deletion.
- Require the relevant automated checks after stable CI checks exist.
- Require conversation resolution where practical.
- Restrict bypass actors to the smallest deliberately selected administrator set.
- Do not require an independent approving reviewer when none exists; instead retain PR-based review and require the owner to inspect the diff and checks before merging.

Apply equivalent protection to any release or publication branch that becomes authoritative.

## Commit authenticity

Configure SSH or GPG commit signing locally and verify that new commits display as verified in GitHub. Do not rewrite historical commits merely to make the signature statistics look better. Existing unsigned commits are not evidence of compromise.

## GitHub Actions and supply-chain controls

- Set workflow-level permissions to the minimum required; default to read-only.
- Pin third-party actions to reviewed full commit SHAs, with a comment naming the corresponding release.
- Pin Python dependencies and maintain a reviewed lock/constraints file for automated tests.
- Use Dependabot alerts and update PRs for GitHub Actions and supported package ecosystems.
- Never expose secrets to untrusted pull-request code.
- Do not run private PAMCS decryption in public CI.
- Use synthetic fixtures and test-only keys only.
- Review workflow changes as code.

## PAMCS encrypted payload decision

Do not assume that simply deleting the encrypted snapshot from the latest tree resolves exposure. Previously committed ciphertext remains in Git history, forks, caches, and third-party copies unless separately purged, and history rewriting can disrupt active branches and pull requests.

Before any migration:
1. Confirm the exact snapshot(s), branches, tags, and history references.
2. Confirm whether the current key is unique to that snapshot and whether any reason exists to rotate it.
3. Design a new private storage and retrieval location with owner-controlled access and independent backup.
4. Test retrieval, authenticated decryption, and reconciliation as separate stages using an approved secure key-transfer method.
5. Obtain explicit owner approval for migration and any history rewrite.
6. Keep ORCS public records independent; do not create an automatic data bridge to PAMCS.

Do not publish a plaintext replacement or a key. If ciphertext remains public temporarily, document that this is an intentional, time-bounded migration state rather than implying it is private.

## Access and integration review

Periodically inspect repository collaborators, outside collaborators, deploy keys, webhooks, GitHub Apps, Actions secrets, environments, and security-analysis settings. Remove only entries that the owner recognizes as unnecessary. The connected integration used for this audit does not expose all these settings.

## Verification record

Record each control as one of:
- **Verified enabled:** directly observed in GitHub settings or a successful test.
- **Implemented in repository:** committed and reviewed, but not yet enabled in GitHub settings.
- **Owner action required:** requires interactive account access.
- **Not verified:** insufficient evidence.

Do not label a control complete based solely on documentation.
