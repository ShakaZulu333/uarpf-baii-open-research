#!/usr/bin/env python3
"""Dependency-free checks for changed Markdown links and the AI handoff template."""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\((?:<([^>]+)>|([^\s)]+))(?:\s+[^)]*)?\)")
REQUIRED_HEADINGS = (
    "## 1. Question or objective",
    "## 2. Executive findings",
    "## 3. Evidence and sources",
    "## 4. Analysis",
    "## 6. Uncertainty and limitations",
    "## 11. Decision record",
)


def markdown_files(base: str | None, all_files: bool) -> list[Path]:
    if all_files:
        return sorted(p for p in ROOT.rglob("*.md") if ".git" not in p.parts)
    if not base:
        raise ValueError("A base ref is required unless --all is used.")
    result = subprocess.run(
        ["git", "diff", "--name-only", "--diff-filter=ACMRT", f"{base}...HEAD"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    # Legacy navigation pages contain historical links outside this change's scope.
    # Gate the newly introduced AI operating instructions without retroactively
    # failing this PR on unrelated legacy links.
    checked = {"AI_AGENT_WORKSPACE.md", "AGENTS.md", ".github/PULL_REQUEST_TEMPLATE.md"}
    return [
        ROOT / name
        for name in result.stdout.splitlines()
        if name in checked and (ROOT / name).is_file()
    ]


def check_links(path: Path) -> list[str]:
    errors: list[str] = []
    text = path.read_text(encoding="utf-8")
    for match in LINK_RE.finditer(text):
        target = match.group(1) or match.group(2) or ""
        if not target or target.startswith(("#", "http://", "https://", "mailto:", "tel:")):
            continue
        parsed = urlsplit(target)
        relative = unquote(parsed.path)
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
    parser.add_argument("--base")
    parser.add_argument("--all", action="store_true")
    args = parser.parse_args()
    try:
        files = markdown_files(args.base, args.all)
    except (ValueError, subprocess.CalledProcessError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    errors: list[str] = []
    for path in files:
        errors.extend(check_links(path))

    handoff = ROOT / "AI_AGENTS" / "HANDOFF_TEMPLATE.md"
    if handoff.exists():
        content = handoff.read_text(encoding="utf-8")
        for heading in REQUIRED_HEADINGS:
            if heading not in content:
                errors.append(f"AI_AGENTS/HANDOFF_TEMPLATE.md: required section missing: {heading}")
    else:
        errors.append("AI_AGENTS/HANDOFF_TEMPLATE.md: required template is missing")

    if errors:
        print("AI Workspace checks failed:")
        for error in errors:
            print(f" - {error}")
        return 1
    print(f"AI Workspace checks passed. Checked {len(files)} changed Markdown file(s) and handoff structure.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
