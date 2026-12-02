#!/usr/bin/env python3
"""Validate the readme-authoring skill repository."""

from __future__ import annotations

import re
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_FILES = (
    "SKILL.md",
    "README.md",
    "README.en.md",
    "LICENSE",
    "CONTRIBUTING.md",
    "SECURITY.md",
    "scripts/validate_skill.py",
    ".github/workflows/validate.yml",
    "assets/logo.png",
    "references/presets.md",
    "references/patterns.md",
    "references/templates.md",
)
EMOJI = re.compile(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]")
PRIVATE_PATH = re.compile(r"(?:C:\\Users\\|/home/|/Users/)", re.IGNORECASE)
LINK = re.compile(r"\]\(([^)]+)\)")
FENCE = re.compile(r"^(`{3,}|~{3,})")


def check_files() -> list[str]:
    errors = []
    for name in REQUIRED_FILES:
        if not (ROOT / name).is_file():
            errors.append(f"missing required file: {name}")
    return errors


def check_frontmatter() -> list[str]:
    path = ROOT / "SKILL.md"
    if not path.is_file():
        return []
    text = path.read_text(encoding="utf-8")
    errors = []
    if not text.startswith("---\n"):
        errors.append("SKILL.md must start with YAML frontmatter")
    if "\nname: readme-authoring\n" not in text:
        errors.append("SKILL.md name must be readme-authoring")
    if not re.search(r"^description: \S.+", text, re.MULTILINE):
        errors.append("SKILL.md needs a non-empty description")
    return errors


def check_markdown() -> list[str]:
    errors = []
    for path in sorted(ROOT.rglob("*.md")):
        if ".git" in path.parts:
            continue
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(ROOT)
        if EMOJI.search(text):
            errors.append(f"{rel}: emoji found")
        if PRIVATE_PATH.search(text):
            errors.append(f"{rel}: private absolute path found")
        fence = None
        for line_number, line in enumerate(text.splitlines(), 1):
            match = FENCE.match(line)
            if not match:
                continue
            marker = match.group(1)[0]
            length = len(match.group(1))
            if fence is None:
                fence = (marker, length)
            elif marker == fence[0] and length >= fence[1]:
                fence = None
        if fence is not None:
            errors.append(f"{rel}: unclosed code fence")
    return errors


def check_readme_links() -> list[str]:
    errors = []
    for name in ("README.md", "README.en.md"):
        path = ROOT / name
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        for target in LINK.findall(text):
            if target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            local = target.split("#", 1)[0]
            if local and not (ROOT / local).exists():
                errors.append(f"{name}: broken relative link: {target}")
    return errors


def check_bilingual_readme() -> list[str]:
    zh_path = ROOT / "README.md"
    en_path = ROOT / "README.en.md"
    if not zh_path.is_file() or not en_path.is_file():
        return []
    zh = zh_path.read_text(encoding="utf-8")
    en = en_path.read_text(encoding="utf-8")
    errors = []

    def shape(text: str) -> tuple[int, tuple[str, ...], int]:
        headings = len(re.findall(r"^## ", text, re.MULTILINE))
        anchors = tuple(re.findall(r'<a id="([^"]+)"></a>', text))
        table_rows = len(re.findall(r"^\|", text, re.MULTILINE))
        return headings, anchors, table_rows

    if shape(zh) != shape(en):
        errors.append("README.md and README.en.md have different section/table structures")

    zh_versions = tuple(re.findall(r"^\| (v\d+\.\d+\.\d+) \|", zh, re.MULTILINE))
    en_versions = tuple(re.findall(r"^\| (v\d+\.\d+\.\d+) \|", en, re.MULTILINE))
    if zh_versions != en_versions:
        errors.append("README.md and README.en.md have different changelog versions")

    for name, text, other in (("README.md", zh, "README.en.md"), ("README.en.md", en, "README.md")):
        title_at = text.find("<h1")
        language_at = text.find(other)
        logo_at = text.find("assets/logo.png")
        if not (0 <= title_at < language_at < logo_at):
            errors.append(f"{name}: expected title, language switcher, then logo")
        if 'width="192" height="192"' not in text:
            errors.append(f"{name}: logo must use the expected 192x192 display size")
        if "style=" in next(line for line in text.splitlines() if "assets/logo.png" in line):
            errors.append(f"{name}: logo must not rely on inline style")
        if text.find("## Star History") > text.find("## License") and name == "README.en.md":
            errors.append(f"{name}: Star History must appear before License")
        if text.find("## Star History") > text.find("## 许可证") and name == "README.md":
            errors.append(f"{name}: Star History must appear before 许可证")
        if "repos=foorgange/readme-authoring&type=Date" not in text:
            errors.append(f"{name}: Star History must target this repository")

    return errors


def check_logo() -> list[str]:
    path = ROOT / "assets/logo.png"
    if not path.is_file():
        return []
    data = path.read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        return ["assets/logo.png: not a PNG"]
    if len(data) < 24:
        return ["assets/logo.png: truncated PNG"]
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (512, 512):
        return [f"assets/logo.png: expected 512x512, got {width}x{height}"]
    return []


def main() -> int:
    checks = (
        check_files,
        check_frontmatter,
        check_markdown,
        check_readme_links,
        check_bilingual_readme,
        check_logo,
    )
    errors = []
    for check in checks:
        errors.extend(check())
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print("OK: skill structure, Markdown, bilingual README, links, and logo are valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
