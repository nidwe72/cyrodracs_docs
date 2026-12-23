#!/usr/bin/env python3
"""Check spec references in the specs of both docs sites, in the pages of the
application docs sites and in the code repos.

Uses docs/_ext/specids.py, the same parser as the Sphinx extension, so the
check and the rendered links can never disagree. One index over both spec
sites (repo split F2): the framework's specs here and the application's in the
sibling repo photracs_docs; spec file names and prefixes are unique over both.
The guide pages of the application docs sites (PAGE_SITES: photracs_docs and
the demo's cyrodracs_demo_docs, which has no specs, playground phase DF2) are
read too, so a spec file they name must exist.

Exit code 1 if any reference points to a missing spec file or section, the
specs define duplicate / conflicting IDs (also across the sites), a spec
folder of a site, a docs folder of PAGE_SITES or a code folder of CODE_DIRS is
missing (a wrong workspace or a missing sibling must not pass silently).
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

# The docs sites (repo, spec folder relative to the workspace): framework first.
SITES = [
    ("cyrodracs_docs", "cyrodracs_docs/docs/specs"),
    ("photracs_docs", "photracs_docs/docs/specs"),  # the application's docs, since repo split F1
]

# The application docs sites on these tools (repo, docs folder relative to the
# workspace): their guide pages (every .md outside specs/ and _build/) are
# checked like the specs. The demo's docs have no specs (playground DF2).
PAGE_SITES = [
    ("photracs_docs", "photracs_docs/docs"),
    ("cyrodracs_demo_docs", "cyrodracs_demo_docs/docs"),  # the demo's docs, since playground DF2
]

# Code locations that cite specs (relative to the workspace): folders or single files.
CODE_DIRS = [
    "cyrodracs/framework/src",  # the framework module of the reactor (playground D2a)
    "cyrodracs/test-support/src",  # the test support module for apps (playground D2b)
    "cyrodracs/testkit/src",  # the UI testkit module for apps (playground D8a)
    "cyrodracs/tools",
    "photracs/src",  # the application, its own repo since repo split phase E4
    "photracs/tools",
    "photracs/dev-app.sh",
    "cyrodracs_frontend/lib",
    "cyrodracs_frontend/test",
    "photracs_frontend/lib",  # the application's web app, since repo split phase E5a
    "photracs_frontend/test",
    "photracs_frontend/tools",
    "photracs_frontend/start-frontend.sh",
    "photracs_tests_ui/suite/src",
    "photracs_tests_ui/run.sh",
    "cyrodracs_demo/src",  # the demo, the framework's own application (playground phase D1e)
    "cyrodracs_demo/tools",
    "cyrodracs_demo/dev-app.sh",
    "cyrodracs_demo/ui-tests/src",  # the demo's browser tests (playground phase D9a)
    "cyrodracs_demo/ui-tests/run.sh",
    "cyrodracs_demo_frontend/lib",  # the demo's web app
    "cyrodracs_demo_frontend/test",
    "cyrodracs_demo_frontend/tools",
    "cyrodracs_demo_frontend/start-frontend.sh",
]
# Never scanned (relative to the workspace): data and pinned sources that may
# never change, so a reference in them could not be fixed (plan-ef I4): the
# importer's export YAMLs and the lens sources read by the A migrations;
# the demo's database folder (the dump db/demo.sql is data, written back by
# db/demo-db.sh dump; a guard in case a CODE_DIRS entry ever covers it).
CODE_EXCLUDE = [
    "photracs/tools/importer/exports",
    "photracs/tools/migrations",
    "cyrodracs_demo/db",
]
# Never scanned either: the migration folders (V and A scripts are never edited,
# ledger sha256; plan-ef I2), in any repo and any module of it:
# <repo>/[<module>/]src/main/resources/db/migrations*/ (the framework's V
# scripts live in cyrodracs/framework/ since playground D2a).
MIGRATIONS = "src/main/resources/db/"
CODE_SUFFIXES = {".java", ".dart", ".kt", ".properties", ".sql", ".yaml", ".yml", ".graphqls",
                 ".py", ".sh"}
# Generated or cached folders inside the code folders.
SKIP_PARTS = {"__pycache__", ".dart_tool", "build", "target", ".cache"}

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


def excluded(path: Path, workspace: Path | None = None) -> bool:
    rel = path.relative_to(workspace or WORKSPACE).as_posix()
    if any(rel == e or rel.startswith(e + "/") for e in CODE_EXCLUDE):
        return True
    repo_rel = rel.partition("/")[2]
    parts = repo_rel.split("/")
    for i in (0, 1):  # the repo root or one module folder below it
        rest = "/".join(parts[i:])
        if rest.startswith(MIGRATIONS + "migrations") and "/" in rest[len(MIGRATIONS):]:
            return True
    return False


def spec_sites(workspace: Path) -> list[specids.SpecSite]:
    return [specids.SpecSite(name, workspace / rel) for name, rel in SITES]


def site_pages(workspace: Path, errors: list[str]):
    """The guide pages of PAGE_SITES; a missing docs folder is an error."""
    for _, rel in PAGE_SITES:
        docs = workspace / rel
        if not docs.is_dir():
            errors.append(f"docs folder {docs} not found (wrong CYRODRACS_WORKSPACE?)")
            continue
        yield from sorted(p for p in docs.rglob("*.md")
                          if not {"_build", "specs"}.intersection(p.relative_to(docs).parts))


def code_files(workspace: Path, errors: list[str]):
    """The code files to scan; a missing folder or file is an error."""
    for rel in CODE_DIRS:
        base = workspace / rel
        if base.is_file():
            paths = [base]
        elif base.is_dir():
            paths = sorted(base.rglob("*"))
        else:
            errors.append(f"code folder {base} not found (wrong CYRODRACS_WORKSPACE?)")
            continue
        for path in paths:
            if (path.suffix in CODE_SUFFIXES and path.is_file()
                    and not SKIP_PARTS.intersection(path.relative_to(workspace).parts)
                    and not excluded(path, workspace)):
                yield path


def check(workspace: Path) -> tuple[specids.SpecIndex, list[str], int]:
    """Index both sites, check their specs, the app sites' pages and the code.
    Returns (index, errors, code files)."""
    sites = spec_sites(workspace)
    index = specids.index_specs(sites)
    errors = list(index.problems)

    for site in sites:
        for path in sorted(Path(site.spec_dir).glob("*.md")):
            errors += check_text(path.read_text(encoding="utf-8"),
                                 f"{site.name}/docs/specs/{path.name}", index, skip_fences=True)

    for path in site_pages(workspace, errors):
        errors += check_text(path.read_text(encoding="utf-8"),
                             str(path.relative_to(workspace)), index, skip_fences=True)

    scanned = 0
    for path in code_files(workspace, errors):
        scanned += 1
        errors += check_text(path.read_text(encoding="utf-8", errors="replace"),
                             str(path.relative_to(workspace)), index, skip_fences=False)
    return index, errors, scanned


def main() -> int:
    index, errors, scanned = check(WORKSPACE)
    n_ids = sum(len(v) for v in index.ids.values())
    per_site = ", ".join(f"{name} {sum(1 for s in index.site_of.values() if s == name)}"
                         for name, _ in SITES)
    pages = len(list(site_pages(WORKSPACE, [])))
    print(f"check: {len(index.specs)} specs ({per_site}), {n_ids} section IDs, "
          f"{pages} pages of the app sites, {scanned} code files scanned")
    for e in errors:
        print(f"  {e}")
    print(f"check: {'FAILED' if errors else 'OK'} ({len(errors)} problem(s))")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
