# Security Policy

## Scope

This repository is a public research archive. Its contents include research documents, source references, and supporting materials; scripts, workflows, or verification tools may be added as the project develops. This policy covers repository content, any scripts or workflows, downloadable files, and the contribution process.

## Reporting a security concern

Do not publish credentials, exploit instructions, private information, decrypted continuity data, or sensitive proof-of-concept details in a public issue or discussion.

Preferred method: use GitHub's private vulnerability reporting feature on the repository's Security page if enabled.

If private reporting is unavailable, open a brief public issue requesting a private reporting channel. Do not include technical vulnerability details in that issue. Wait for a private channel before sharing them.

Security page: https://github.com/ShakaZulu333/uarpf-baii-open-research/security

## What to include in a private report

Where safe and appropriate, provide:
- A concise description of the suspected issue.
- The affected file, path, commit, workflow, or release.
- Potential impact.
- Reproduction details that do not expose private data or create additional risk.
- Suggested mitigation, if known.

Do not access, alter, retrieve, decrypt, or disclose another person's private information while investigating.

## PAMCS and ORCS separation

PAMCS is private continuity infrastructure. ORCS is the public research continuity workflow. The public repository must not contain PAMCS decryption keys, passwords, recovery codes, decrypted private snapshots, private conversation exports, or personal account data.

Public reviewers must never be asked to supply private credentials. Synthetic test data and test-only keys are the only acceptable materials for public automated tests.

The presence of an encrypted payload does not make it harmless: ciphertext, metadata, version history, and file size are public when committed. Any decision to publish, retain, migrate, or remove encrypted PAMCS payloads must be documented and approved separately. Removing a file in a later commit does not erase prior Git history or copies made by others.

## Review and disclosure

Reports will be assessed in good faith. Maintainers may investigate, prepare a correction, and coordinate responsible disclosure. No fixed response or remediation timeline is promised. Avoid public disclosure of unpatched vulnerabilities or sensitive proof-of-concept details while a report is assessed.

## Download safety

GitHub hosting does not certify every file or executable artifact. Verify published checksums where available, inspect scripts before running them, and use normal device security protections. Do not execute untrusted files with elevated privileges.

## Privacy

Do not include passwords, authentication codes, recovery codes, API keys, private email addresses, account identifiers, private conversation links, decrypted PAMCS contents, or unrelated personal information in public reports or commits.
