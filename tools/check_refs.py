#!/usr/bin/env python3
"""Check spec references in the specs themselves and in the code repos.

Uses docs/_ext/specids.py, the same parser as the Sphinx extension, so the
check and the rendered links can never disagree.

Exit code 1 if any reference points to a missing spec file or section, the
specs define duplicate / conflicting IDs, or a code folder of CODE_DIRS is
missing (a wrong workspace must not pass silently).
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "docs" / "_ext"))
import specids  # noqa: E402
import codefacts  # noqa: E402

SPEC_DIR = ROOT / "docs" / "specs"
WORKSPACE = codefacts.find_workspace(ROOT)  # $CYRODRACS_WORKSPACE, else walk up to cyrodracs_db/

# Code locations that cite specs (relative to the workspace).
CODE_DIRS = [
    "cyrodracs/src",
    "cyrodracs/tools",
    "photracs/src",  # the application, its own repo since repo split phase E4
    "photracs/tools",
    "cyrodracs_frontend/lib",
    "cyrodracs_frontend/test",
    "photracs_frontend/lib",  # the application's web app, since repo split phase E5a
    "photracs_tests_ui/testkit/src",
    "photracs_tests_ui/suite/src",
]
# Never scanned (relative to the workspace): data and pinned sources that may
# never change, so a reference in them could not be fixed (plan-ef I4): the
# importer's export YAMLs and the lens sources read by the A migrations.
CODE_EXCLUDE = [
    "photracs/tools/importer/exports",
    "photracs/tools/migrations",
]
CODE_SUFFIXES = {".java", ".dart", ".kt", ".properties", ".sql", ".yaml", ".yml", ".graphqls"}

# Markdown files that are not specs; mentioning them is fine.
NOT_SPECS = {"README", "CLAUDE", "SPECS", "HELP", "CHANGELOG", "LICENSE", "MEMORY"}


def check_text(text: str, where: str, index: specids.SpecIndex, skip_fences: bool) -> list[str]:
    errors = []
    fences = specids.FenceTracker()
    for no, line in enumerate(text.splitlines(), 1):
        if skip_fences and fences.is_code(line):
            continue
        for ref in specids.find_refs(line):
            if ref.spec in NOT_SPECS:
                continue
            _, _, err = specids.resolve(ref, index)
            if err:
                errors.append(f"{where}:{no}: {line[ref.start:ref.end].strip()!r}: {err}")
    return errors


def excluded(path: Path) -> bool:
    rel = path.relative_to(WORKSPACE).as_posix()
    return any(rel == e or rel.startswith(e + "/") for e in CODE_EXCLUDE)


def main() -> int:
    index = specids.index_specs(SPEC_DIR)
    errors = list(index.problems)

    for path in sorted(SPEC_DIR.glob("*.md")):
        errors += check_text(path.read_text(encoding="utf-8"),
                             f"docs/specs/{path.name}", index, skip_fences=True)

    scanned = 0
    for rel in CODE_DIRS:
        base = WORKSPACE / rel
        if not base.is_dir():
            errors.append(f"code folder {base} not found (wrong CYRODRACS_WORKSPACE?)")
            continue
        for path in sorted(base.rglob("*")):
            if path.suffix in CODE_SUFFIXES and path.is_file() and not excluded(path):
                scanned += 1
                errors += check_text(path.read_text(encoding="utf-8", errors="replace"),
                                     str(path.relative_to(WORKSPACE)), index, skip_fences=False)

    n_ids = sum(len(v) for v in index.ids.values())
    print(f"check: {len(index.specs)} specs, {n_ids} section IDs, {scanned} code files scanned")
    for e in errors:
        print(f"  {e}")
    print(f"check: {'FAILED' if errors else 'OK'} ({len(errors)} problem(s))")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
