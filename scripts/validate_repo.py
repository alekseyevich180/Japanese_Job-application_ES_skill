#!/usr/bin/env python3
"""Validate repository Skills, Agents, relative reference links, and hygiene rules."""

from __future__ import annotations

import re
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]

SKILL_FILES = [
    REPO_ROOT / "skills" / "japanese-es-writing" / "SKILL.md",
    REPO_ROOT / "skills" / "company" / "SKILL.md",
    REPO_ROOT / "skills" / "nature-writing" / "SKILL.md",
    REPO_ROOT / "skills" / "nature-polishing" / "SKILL.md",
]

AGENT_FILES = [
    REPO_ROOT / ".claude" / "agents" / "es-researcher.md",
    REPO_ROOT / ".claude" / "agents" / "es-writer.md",
    REPO_ROOT / ".claude" / "agents" / "es-reviewer.md",
]

READ_ONLY_AGENTS = {"es-researcher", "es-reviewer"}

PRIVACY_PATTERNS = [
    re.compile(r"C:\\Users\\", re.IGNORECASE),
    re.compile(r"intership_es", re.IGNORECASE),
    re.compile(r"Know-Do Graph", re.IGNORECASE),
    re.compile(r"Graph RAG / Skill Library", re.IGNORECASE),
    re.compile(r"你的ZnO|以我的背景来说|结合你的背景"),
]

LINK_PATTERN = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
REF_PATH_PATTERN = re.compile(r"`((?:references|scripts|vendor|skills|\.claude)/[A-Za-z0-9_./-]+\.(?:md|py|json|yaml))`")


def parse_frontmatter(path: Path) -> tuple[dict[str, str], str]:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.DOTALL)
    if not match:
        raise ValueError(f"{path}: missing YAML frontmatter")
    fields: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" in line and not line.startswith((" ", "\t")):
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip().strip('"')
    return fields, text


def validate_frontmatter(errors: list[str]) -> None:
    for path in SKILL_FILES:
        try:
            fm, _ = parse_frontmatter(path)
        except ValueError as exc:
            errors.append(str(exc))
            continue
        name = fm.get("name", "")
        desc = fm.get("description", "")
        if not re.match(r"^[a-z0-9-]+$", name) or len(name) > 64:
            errors.append(f"{path}: invalid skill name {name!r}")
        if not desc or len(desc) > 1024:
            errors.append(f"{path}: description missing or exceeds 1024 chars ({len(desc)})")
        if "argument-hint" not in fm:
            errors.append(f"{path}: missing argument-hint")
        if "license" not in fm:
            errors.append(f"{path}: missing license")

    for path in AGENT_FILES:
        try:
            fm, _ = parse_frontmatter(path)
        except ValueError as exc:
            errors.append(str(exc))
            continue
        name = fm.get("name", "")
        desc = fm.get("description", "")
        tools = fm.get("tools", "")
        disallowed = fm.get("disallowedTools", "")
        if not re.match(r"^[a-z0-9-]+$", name) or len(name) > 64:
            errors.append(f"{path}: invalid agent name {name!r}")
        if not desc or len(desc) > 1024:
            errors.append(f"{path}: description missing or exceeds 1024 chars ({len(desc)})")
        if not tools:
            errors.append(f"{path}: missing tools field")
        if name in READ_ONLY_AGENTS:
            if "Edit" not in disallowed or "Write" not in disallowed:
                errors.append(f"{path}: read-only agent must disallow Edit and Write")


def validate_links(errors: list[str]) -> None:
    for path in SKILL_FILES + AGENT_FILES:
        text = path.read_text(encoding="utf-8")
        base_dir = path.parent
        for raw_target in LINK_PATTERN.findall(text):
            if raw_target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target_path = (base_dir / raw_target.split("#", 1)[0]).resolve()
            if not target_path.exists():
                errors.append(f"{path}: broken markdown link -> {raw_target}")

        for ref in REF_PATH_PATTERN.findall(text):
            candidate_local = base_dir / ref
            candidate_root = REPO_ROOT / ref
            candidate_es = REPO_ROOT / "skills" / "japanese-es-writing" / ref
            if not (candidate_local.exists() or candidate_root.exists() or candidate_es.exists()):
                errors.append(f"{path}: referenced path not found -> {ref}")


EMOJI_PATTERN = re.compile(r"[\U0001F300-\U0001FAFF]")


def validate_hygiene(errors: list[str]) -> None:
    scan_roots = [
        REPO_ROOT / "skills" / "japanese-es-writing",
        REPO_ROOT / "skills" / "company",
        REPO_ROOT / ".claude" / "agents",
    ]
    for root in scan_roots:
        for file in root.rglob("*.md"):
            if "vendor" in file.parts:
                continue
            text = file.read_text(encoding="utf-8")
            for pattern in PRIVACY_PATTERNS:
                if pattern.search(text):
                    errors.append(f"{file}: matched privacy pattern {pattern.pattern!r}")

    for path in SKILL_FILES + AGENT_FILES:
        text = path.read_text(encoding="utf-8")
        if EMOJI_PATTERN.search(text):
            errors.append(f"{path}: decorative emoji found in skill/agent definition")
        if "—" in text:
            errors.append(f"{path}: em dash (—) found in skill/agent definition")


def main() -> int:
    errors: list[str] = []
    validate_frontmatter(errors)
    validate_links(errors)
    validate_hygiene(errors)

    if errors:
        print(f"Validation FAILED ({len(errors)} issues):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(
        f"Validation OK: {len(SKILL_FILES)} skills, {len(AGENT_FILES)} agents, "
        "all frontmatter, links, and hygiene checks passed."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
