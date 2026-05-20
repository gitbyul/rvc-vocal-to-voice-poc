#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "AGENTS.md",
    "docs/index.md",
    "planning/index.md",
    "planning/phase-1-requirements_ko.md",
    "planning/mvp-roadmap_ko.md",
    "planning/ia-roadmap_ko.md",
    "docs/engineering/architecture.md",
    "docs/engineering/artifact-tracking.md",
    "docs/engineering/commit-automation.md",
    "docs/engineering/interface-contracts.md",
    "docs/engineering/pr-automation.md",
    "docs/engineering/test-and-merge-automation.md",
    "docs/engineering/data-model.md",
    "docs/decisions/README.md",
    "docs/operations/privacy-consent-rights.md",
    "docs/operations/security.md",
    "docs/quality/product-quality.md",
    "docs/exec-plans/README.md",
    "docs/gardening/debt-register.md",
]

PHASE_REQUIREMENTS = {
    "planning/phase-1-requirements_ko.md": [
        ("기능 요구사항",),
        ("인수 기준",),
        ("RVC", "보컬 변환", "Voice Conversion"),
        ("학습", "모델"),
        ("오디오", "음원", "보컬"),
    ],
}


def read(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


def check_required_files(errors: list[str]) -> None:
    for relative in REQUIRED_FILES:
        if not (ROOT / relative).is_file():
            errors.append(f"missing required file: {relative}")


def check_agent_guide(errors: list[str]) -> None:
    path = ROOT / "AGENTS.md"
    if not path.is_file():
        return
    lines = path.read_text(encoding="utf-8").splitlines()
    if len(lines) > 120:
        errors.append("AGENTS.md should remain a concise map, not a full manual")
    required_links = [
        "docs/index.md",
        "planning/index.md",
        "docs/engineering/architecture.md",
        "docs/operations/privacy-consent-rights.md",
        "docs/exec-plans/active/",
    ]
    body = "\n".join(lines)
    for link in required_links:
        if link not in body:
            errors.append(f"AGENTS.md must point to {link}")


def check_phase_docs(errors: list[str]) -> None:
    for relative, required_terms in PHASE_REQUIREMENTS.items():
        path = ROOT / relative
        if not path.is_file():
            errors.append(f"missing phase requirements document: {relative}")
            continue
        body = path.read_text(encoding="utf-8")
        lowered = body.lower()
        for term_group in required_terms:
            if isinstance(term_group, str):
                options = (term_group,)
            else:
                options = term_group
            if not any(option.lower() in lowered for option in options):
                errors.append(
                    f"{relative} is missing required term/section: {' or '.join(options)}"
                )


def check_index_links(errors: list[str]) -> None:
    index_path = ROOT / "docs/index.md"
    if not index_path.is_file():
        return
    body = index_path.read_text(encoding="utf-8")
    for relative in REQUIRED_FILES:
        if relative.startswith("docs/") and relative != "docs/index.md":
            local = relative.removeprefix("docs/")
            if local not in body and relative not in body:
                errors.append(f"docs/index.md does not reference {relative}")
        if relative.startswith("planning/"):
            local = relative.removeprefix("planning/")
            if local not in body and relative not in body and f"../{relative}" not in body:
                errors.append(f"docs/index.md does not reference {relative}")


def main() -> int:
    errors: list[str] = []
    check_required_files(errors)
    check_agent_guide(errors)
    check_phase_docs(errors)
    check_index_links(errors)

    if errors:
        print("documentation validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print("documentation validation passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
