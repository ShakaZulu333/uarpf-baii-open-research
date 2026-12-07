# Developmental Archive: Matching GitHub Branch Protections Established Across UARPF/BAII and AI Diversity

**Date:** 7 December 2026
**Record type:** Security-hardening milestone and verification record
**Status:** Repository rulesets verified active; remaining security work is tracked separately.

## Milestone

The owner established matching active GitHub repository rulesets named Protect main in both the UARPF/BAII Open Research repository and the AI Diversity and Human–AI Coexistence repository. The AI Diversity ruleset was created through GitHub Settings and then independently checked against GitHub's saved ruleset data.

## Verified configurations

Both rulesets target the repositories' default branch (main) and have an empty bypass list. Both require pull requests before merging, require conversation resolution, set required approving reviews to zero, permit squash merging only, restrict branch deletion, and block force pushes. No other branch rules are enabled.

The additional approval option for unattributed Copilot pull requests is enabled in both saved configurations. Because the required approval count is zero, this setting has no practical effect under the described configuration.

GitHub's saved ruleset records:
- UARPF/BAII: ruleset ID 28976806.
- AI Diversity: ruleset ID 28977673.

## Why this matters

The two public research repositories now have the same baseline protection for their default branches. Pull-request-based changes provide a review point before merging; conversation resolution helps ensure review discussions are addressed; squash-only merging keeps the main-branch history compact; deletion and force-push protections reduce accidental or unauthorized destructive changes.

These protections do not make the repositories private and do not prevent ordinary public browsing, cloning, or downloading.

## Related work and boundaries

- The UARPF/BAII security-hardening plan is included as a proposed update in the same open security-hardening pull request and records the newly verified AI Diversity ruleset.
- The Dependabot configuration changes remain proposed in open pull requests and are not yet active on either default branch.
- The AI Diversity default branch had no GitHub Actions workflows observed during this review; its proposed Actions Dependabot configuration is therefore dormant until workflows are introduced.
- Account-level controls—including MFA, sessions, SSH/GPG keys, tokens, OAuth/GitHub App authorizations, and recovery arrangements—remain separate owner checks and are not certified by this ruleset verification.
- PAMCS ciphertext remains a separate privacy and migration decision. No real PAMCS decryption or authentication test was performed as part of this milestone. No key, plaintext, or secret is included in this record.

## Evidence and verification method

The saved ruleset objects were retrieved from GitHub's repository ruleset API after the owner reported saving the AI Diversity ruleset. The two returned configurations were compared field by field. Both reported active enforcement, default-branch targeting, no bypass actors, and matching pull-request, deletion, and non-fast-forward rules.

This record documents repository configuration, not a comprehensive penetration test, full account audit, secret scan, or certification that every repository artifact is safe.

## Attribution and provenance

This milestone arose through human–AI collaborative security review. The repository owner made the GitHub settings changes and authorized the subsequent verification and documentation corrections. ChatGPT (GPT-6) assisted with the comparison, verification, analysis, and drafting of this record.

© 2026 M.K.E. (ShakaZulu333), originating human contributor
ChatGPT (GPT-6) — AI research, analysis, and drafting collaboration

## Related records

- Repository security-hardening plan: SECURITY_HARDENING_PLAN.md (proposed update in the open UARPF/BAII security-hardening pull request).
- UARPF/BAII repository: https://github.com/ShakaZulu333/uarpf-baii-open-research
- AI Diversity repository: https://github.com/ShakaZulu333/ai-diversity-and-human-ai-coexistence
- UARPF/BAII ruleset: https://github.com/ShakaZulu333/uarpf-baii-open-research/rules/28976806
- AI Diversity ruleset: https://github.com/ShakaZulu333/ai-diversity-and-human-ai-coexistence/rules/28977673
