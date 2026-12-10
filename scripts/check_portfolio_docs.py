#!/usr/bin/env python3
"""Check the portfolio's minimum documentation contract without network access."""

from __future__ import annotations

import sys
from pathlib import Path

REQUIRED_FILES = (
    "README.md",
    "README.pt-BR.md",
    "README.en.md",
    "docs/README.md",
    "docs/README.en.md",
    "docs/CASE_STUDIES.md",
    "docs/PROJECT_STATUS.md",
    "docs/PORTFOLIO_EVIDENCE_STANDARD.md",
    "docs/PORTFOLIO_REVIEW_MATRIX.md",
    "SECURITY.md",
)

REQUIRED_README_TERMS = {
    "README.md": ("Vibecoding", "CASE_STUDIES.md", "PROJECT_STATUS.md"),
    "README.pt-BR.md": ("Vibecoding", "CASE_STUDIES.md", "PROJECT_STATUS.md"),
    "README.en.md": ("Vibecoding", "CASE_STUDIES.md", "PROJECT_STATUS.md"),
}

CASE_STUDY_HEADINGS = (
    "KOVI AI",
    "KOVIAN Fitness",
    "KOVIAN Finance",
    "J.A.R.V.I.S.",
    "Rotina Mágica",
    "Achados em 1 Min",
    "Treinador Ruan Business",
)


def validate_required_files(root: Path) -> list[str]:
    errors: list[str] = []
    for relative in REQUIRED_FILES:
        path = root / relative
        if not path.is_file():
            errors.append(f"missing required file: {relative}")
        elif not path.read_text(encoding="utf-8").strip():
            errors.append(f"empty required file: {relative}")
    return errors


def validate_readmes(root: Path) -> list[str]:
    errors: list[str] = []
    for relative, terms in REQUIRED_README_TERMS.items():
        path = root / relative
        if not path.is_file():
            continue
        content = path.read_text(encoding="utf-8")
        for term in terms:
            if term.casefold() not in content.casefold():
                errors.append(f"{relative}: missing required reference: {term}")
    return errors


def validate_case_studies(root: Path) -> list[str]:
    path = root / "docs/CASE_STUDIES.md"
    if not path.is_file():
        return []
    content = path.read_text(encoding="utf-8").casefold()
    return [
        f"docs/CASE_STUDIES.md: missing project coverage: {heading}"
        for heading in CASE_STUDY_HEADINGS
        if heading.casefold() not in content
    ]


def validate(root: Path) -> list[str]:
    return (
        validate_required_files(root)
        + validate_readmes(root)
        + validate_case_studies(root)
    )


def main() -> int:
    errors = validate(Path(__file__).resolve().parents[1])
    if errors:
        print("Portfolio documentation contract failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print("Portfolio documentation contract passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
