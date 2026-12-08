# ORCS Privacy and Governance Standard
**Version:** 0.1  
**Status:** Initial operating requirements

## 1. Purpose

This standard sets minimum privacy, security, rights, and approval requirements for ORCS research records and any future tools.

## 2. Data minimization

Collect and preserve only information necessary for the stated research purpose. Prefer source links, identifiers, concise excerpts, and evidence-location references over full copies.

Do not place the following in public ORCS records:
- Passwords, access tokens, API keys, private keys, recovery codes, or authentication material.
- Private email addresses or personal contact details unless publication is necessary and explicitly authorized.
- Private correspondence or private conversation exports.
- Personal information unrelated to the research.
- Confidential, restricted, or sensitive material without documented authority and appropriate safeguards.

Never use or request a retired PAMCS key or protected snapshot. PAMCS is retired.

## 3. Public and private separation

Public research records and private personal/continuity material must remain separate. A public research repository is not a secure private vault. ORCS must not create an automatic bridge between public records and private accounts, private conversations, or personal devices.

This initial implementation is document-based. It does not require access to the contributor's personal computer.

## 4. Source and copyright respect

Use lawful, authorized access. Respect copyright, licenses, platform terms, privacy rights, and access controls. Do not bypass technical restrictions, paywalls, authentication, or download limits. Do not reproduce or rehost complete copyrighted works by default. Record only the minimum excerpt needed for analysis, with source attribution and rights context.

## 5. Human approval and governance

The human project contributor retains approval authority over consequential project decisions, public releases, external integrations, and changes to governance requirements.

An AI collaborator may prepare drafts, identify issues, and recommend actions. It must not represent a draft as approved or publish/merge consequential material without the required authorization.

Approval records should state what was approved, by whom, when, and what was explicitly not approved.

## 6. Future connector/tool evaluation

Before adopting a connector or automated tool, assess:
- Official provider and authentication method.
- Exact permissions and scopes.
- Data collected, transmitted, retained, and shared.
- Whether private account access is required.
- Security controls and incident history where known.
- Reliability and source provenance.
- Copyright, licensing, and platform terms.
- Cost and rate limits.
- Ability to operate read-only.
- Manual fallback.
- Removal and revocation procedures.

A tool's availability does not itself authorize its use. No connector is approved by ORCS v0.1.

## 7. Incident and correction response

If a record exposes sensitive information:
1. Stop further distribution.
2. Identify the affected locations and copies that are within authorized control.
3. Remove or restrict the exposed material where authorized.
4. Rotate or revoke exposed credentials through the relevant provider, if applicable.
5. Record the incident without copying the secret into the incident report.
6. Assess public history, forks, caches, and external copies; do not claim global erasure unless verified.

## 8. Transparency

Document important limitations, missing sources, retrieval failures, tool use, and uncertainty. Do not claim privacy, security, or deletion guarantees that have not been tested.
