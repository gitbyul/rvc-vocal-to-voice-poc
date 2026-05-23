#!/usr/bin/env python3
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEVELOPMENT_INDEX = ROOT / "planning/development/index.md"
STEP_DIR = ROOT / "planning/development/steps"

REQUIRED_DEVELOPMENT_FILES = [
    "planning/development/index.md",
    "planning/development/vocal-to-voice-system-guide_ko.md",
    "planning/development/vocal-to-voice-backend-development-plan_ko.md",
]

REQUIRED_INDEX_LINKS = [
    "planning/development/index.md",
    "planning/development/vocal-to-voice-system-guide_ko.md",
    "planning/development/vocal-to-voice-backend-development-plan_ko.md",
    "planning/development/steps/",
]

STEP_FILES = [
    "00-requirements-scope_ko.md",
    "01-api-job-orchestration_ko.md",
    "02-consent-policy-gates_ko.md",
    "03-voice-model-training_ko.md",
    "04-vocal-preparation_ko.md",
    "05-rvc-voice-conversion_ko.md",
    "06-mix-export_ko.md",
    "07-celery-gpu-worker_ko.md",
    "08-cancel-retry-timeout_ko.md",
    "09-quality-qc_ko.md",
    "10-security-privacy-audit_ko.md",
    "11-deploy-runbook_ko.md",
    "12-verification-automation_ko.md",
]

REQUIRED_STEP_SECTIONS = [
    ("목표",),
    ("작업 범위", "필수 API", "Separation QC", "테스트 범위", "권장 POC 구성"),
    ("완료 조건",),
    ("검증",),
]

REQUIRED_DEVELOPMENT_TERMS = [
    "RVC",
    "Vocal To Voice",
    "MockModelRuntime",
    "Job",
    "Artifact",
    "동의",
    "감사",
]

STEP_LINE_RE = re.compile(r"^\d+\.\s+`steps/([^`]+)`:", re.MULTILINE)


def has_section(body: str, options: tuple[str, ...]) -> bool:
    return any(f"## {option}" in body or f"### {option}" in body for option in options)


def check_required_files(errors: list[str]) -> None:
    for relative in REQUIRED_DEVELOPMENT_FILES:
        if not (ROOT / relative).is_file():
            errors.append(f"missing development document: {relative}")

    if not STEP_DIR.is_dir():
        errors.append("missing development steps directory: planning/development/steps")
        return

    for filename in STEP_FILES:
        path = STEP_DIR / filename
        if not path.is_file():
            errors.append(f"missing development step document: planning/development/steps/{filename}")


def check_indexes(errors: list[str]) -> None:
    for index_file in ("planning/index.md", "docs/index.md"):
        path = ROOT / index_file
        if not path.is_file():
            errors.append(f"missing index document: {index_file}")
            continue

        body = path.read_text(encoding="utf-8")
        for link in REQUIRED_INDEX_LINKS:
            short_link = link.removeprefix("planning/")
            if link not in body and short_link not in body and f"../{link}" not in body:
                errors.append(f"{index_file} does not reference {link}")


def check_development_index(errors: list[str]) -> None:
    if not DEVELOPMENT_INDEX.is_file():
        return

    body = DEVELOPMENT_INDEX.read_text(encoding="utf-8")
    for term in REQUIRED_DEVELOPMENT_TERMS:
        if term.lower() not in body.lower():
            errors.append(f"planning/development/index.md is missing required term: {term}")

    listed_steps = STEP_LINE_RE.findall(body)
    if listed_steps != STEP_FILES:
        errors.append("planning/development/index.md must list G0-G12 step files in order")


def check_step_documents(errors: list[str]) -> None:
    if not STEP_DIR.is_dir():
        return

    for filename in STEP_FILES:
        path = STEP_DIR / filename
        if not path.is_file():
            continue

        body = path.read_text(encoding="utf-8")
        for section_options in REQUIRED_STEP_SECTIONS:
            if not has_section(body, section_options):
                errors.append(
                    f"planning/development/steps/{filename} missing section: "
                    + " or ".join(section_options)
                )
        if "```bash" not in body:
            errors.append(f"planning/development/steps/{filename} should include bash validation commands")


def main() -> int:
    errors: list[str] = []
    check_required_files(errors)
    check_indexes(errors)
    check_development_index(errors)
    check_step_documents(errors)

    if errors:
        print("development documentation validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print("development documentation validation passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
