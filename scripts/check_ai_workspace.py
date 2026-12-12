#!/usr/bin/env python3
"""Lightweight repository consistency, archive-metadata, and secret-pattern checks."""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\((?:<([^>]+)>|([^\s)]+))(?:\s+[^)]*)?\)")
REQUIRED_HANDOFF = (
    "## 1. Question or objective", "## 2. Executive findings",
    "## 3. Evidence and sources", "## 4. Analysis",
    "## 6. Uncertainty and limitations", "## 11. Decision record",
)
REQUIRED_ARCHIVE = (
    "## Record details", "## Purpose and context", "## Contribution",
    "## Evidence and sources", "## Review and limitations",
    "## Decision and lifecycle status", "## Attribution, rights, and release",
)
SECRET_PATTERNS = (
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"),
    re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}\b"),
    re.compile(r"\bgithub_pat_[A-Za-z0-9_]{30,}\b"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b"),
    re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{20,}\b"),
)


def changed_paths(base: str) -> tuple[list[str], list[str]]:
    result = subprocess.run(
        ["git", "diff", "--name-status", "--diff-filter=ACMRT", f"{base}...HEAD"],
        cwd=ROOT, check=True, capture_output=True, text=True,
    )
    added, changed = [], []
    for line in result.stdout.splitlines():
        parts = line.split("\t")
        if len(parts) >= 2:
            changed.append(parts[-1])
            if parts[0] == "A":
                added.append(parts[-1])
    return added, changed


def check_markdown_links(path: Path) -> list[str]:
    errors = []
    for match in LINK_RE.finditer(path.read_text(encoding="utf-8")):
        target = match.group(1) or match.group(2) or ""
        if not target or target.startswith(("#", "http://", "https://", "mailto:", "tel:")):
            continue
        relative = unquote(urlsplit(target).path)
        if not relative:
            continue
        candidate = (path.parent / relative).resolve()
        try:
            candidate.relative_to(ROOT)
        except ValueError:
            errors.append(f"{path.relative_to(ROOT)}: link escapes repository: {target}")
            continue
        if not candidate.exists():
            errors.append(f"{path.relative_to(ROOT)}: missing relative target: {target}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", required=True)
    args = parser.parse_args()
    try:
        added, changed = changed_paths(args.base)
    except subprocess.CalledProcessError as exc:
        print(f"ERROR: unable to compare with base ref: {exc}", file=sys.stderr)
        return 2

    errors = []
    required_files = (
        "AI_AGENT_WORKSPACE.md", "AGENTS.md", "AI_AGENTS/HANDOFF_TEMPLATE.md",
        ".github/PULL_REQUEST_TEMPLATE.md", ".github/ISSUE_TEMPLATE/ai-research-task.yml",
    )
    for name in required_files:
        if not (ROOT / name).is_file():
            errors.append(f"required workspace file is missing: {name}")

    link_targets = {"AI_AGENT_WORKSPACE.md", "AGENTS.md"}
    link_targets.update(
        name for name in added
        if name.startswith("AI_AGENTS/") and name.lower().endswith(".md")
    )
    for name in sorted(link_targets):
        path = ROOT / name
        if path.is_file():
            errors.extend(check_markdown_links(path))

    handoff = ROOT / "AI_AGENTS/HANDOFF_TEMPLATE.md"
    if handoff.is_file():
        content = handoff.read_text(encoding="utf-8")
        for heading in REQUIRED_HANDOFF:
            if heading not in content:
                errors.append(f"handoff template missing required section: {heading}")

    for name in added:
        if name.startswith("developmental-archive/") and name.lower().endswith(".md"):
            if name.endswith("AI_CONTRIBUTION_ARCHIVE_TEMPLATE.md"):
                continue
            path = ROOT / name
            if path.is_file():
                content = path.read_text(encoding="utf-8")
                if "<!-- AI-CONTRIBUTION-RECORD -->" in content:
                    for heading in REQUIRED_ARCHIVE:
                        if heading not in content:
                            errors.append(f"{name}: AI archive record missing required section: {heading}")

    for name in changed:
        path = ROOT / name
        if not path.is_file() or path.stat().st_size > 2_000_000:
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for pattern in SECRET_PATTERNS:
            if pattern.search(content):
                errors.append(f"{name}: possible credential pattern detected; remove it and rotate any exposed secret")

    if errors:
        print("AI workspace validation failed:")
        for error in errors:
            print(f" - {error}")
        return 1
    print(
        f"AI workspace validation passed: {len(changed)} changed file(s), "
        f"{len(added)} added file(s), required files, links, handoff structure, "
        "archive metadata, and common-secret patterns checked."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
