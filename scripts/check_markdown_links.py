#!/usr/bin/env python3
"""Validate relative Markdown links without making network requests."""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
MARKDOWN_DIRS = ("docs", "projects")
ROOT_MARKDOWN = ("README.md", "README.pt-BR.md", "README.en.md")
LINK_PATTERN = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
FENCE_PATTERN = re.compile(r"`{3,}.*?`{3,}|~{3,}.*?~{3,}", re.DOTALL)
INLINE_CODE_PATTERN = re.compile(r"`[^`]*`")


def markdown_files() -> list[Path]:
    files = [ROOT / name for name in ROOT_MARKDOWN if (ROOT / name).is_file()]
    for directory in MARKDOWN_DIRS:
        folder = ROOT / directory
        if folder.exists():
            files.extend(folder.rglob("*.md"))
    return sorted(set(files))


def extract_target(raw: str) -> str:
    target = raw.strip().split(maxsplit=1)[0].strip("<>")
    return target


def validate_file(source: Path) -> list[str]:
    content = source.read_text(encoding="utf-8")
    content = FENCE_PATTERN.sub("", content)
    content = INLINE_CODE_PATTERN.sub("", content)
    errors: list[str] = []

    for match in LINK_PATTERN.finditer(content):
        raw_target = extract_target(match.group(1))
        parsed = urlsplit(raw_target)

        if not parsed.scheme and not parsed.netloc and parsed.path:
            target_path = unquote(parsed.path)
            candidate = (source.parent / target_path).resolve()
            try:
                candidate.relative_to(ROOT)
            except ValueError:
                errors.append(f"{source.relative_to(ROOT)}: link escapes repository: {raw_target}")
                continue

            if not candidate.exists():
                line = content.count("\n", 0, match.start()) + 1
                errors.append(
                    f"{source.relative_to(ROOT)}:{line}: missing local target: {raw_target}"
                )

    return errors


def main() -> int:
    files = markdown_files()
    errors = [error for path in files for error in validate_file(path)]

    if errors:
        print("Broken local Markdown links:")
        print("\n".join(f"- {error}" for error in errors))
        return 1

    print(f"Validated local Markdown links in {len(files)} files.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
