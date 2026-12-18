#!/usr/bin/env python3
"""Drift check for the guide pages (everything outside docs/specs/).

Each guide page names the code it describes (`covers`, per repo) and the
commit per repo it was last checked against (`verified`). This script:

* fails if a covered file no longer exists or a verified commit is unknown;
* fails if a class/method name used in one of the page's PlantUML diagrams
  does not occur in the page's covered files (renamed or invented names);
* reports (without failing) pages whose covered files changed since their
  verified commit, including uncommitted changes;
* lists (as a hint, without failing) source files that no page covers and whose
  class no page names with {cls}: new code that may need documentation;
* fails if a source folder of SOURCES is missing (a wrong workspace must not
  pass silently).

  python3 tools/check_drift.py                 # check all pages
  python3 tools/check_drift.py --strict        # also fail on STALE pages
  python3 tools/check_drift.py --verified PAGE  # set PAGE's verified to HEAD
"""
from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "docs" / "_ext"))
import frontmatter  # noqa: E402

DOCS = ROOT / "docs"
WORKSPACE = Path(os.environ.get("CYRODRACS_WORKSPACE", ROOT.parent))

# Diagram words that are not code names.
NOT_CODE = {"User", "SQLite", "query", "new"}


def git(repo: str, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(WORKSPACE / repo), *args],
                          capture_output=True, text=True)


def guide_pages() -> list[Path]:
    return sorted(p for p in DOCS.rglob("*.md")
                  if "_build" not in p.parts and p.parent != DOCS / "specs"
                  and p != DOCS / "index.md")


def diagram_names(puml: str) -> set[str]:
    """Class and method names a sequence/class diagram claims exist."""
    text = puml.replace("\\n", " ")
    names = set()
    for m in re.finditer(r'^\s*(?:participant|class|entity|enum)\s+"([^"]+)"', text, re.M):
        names.add(m.group(1).replace(" ", ""))
    for m in re.finditer(r"^\s*(?:participant|class|enum)\s+([A-Za-z_]\w*)\s*(?:\{|$)", text, re.M):
        names.add(m.group(1))
    body = "\n".join(l.split(":", 1)[1] for l in text.splitlines()
                     if ":" in l and re.match(r"^\s*\w+\s*-+>", l))
    names |= set(re.findall(r"([A-Za-z_]\w*)\(", body))        # calls: getDataPaged(
    names |= set(re.findall(r"\.([a-zA-Z_]\w*)", body))        # .toFilterNode
    return {n for n in names if n not in NOT_CODE and len(n) > 2}


def diagrams_of(page: Path) -> list[Path]:
    text = page.read_text(encoding="utf-8")
    return [(page.parent / m).resolve()
            for m in re.findall(r"^```\{uml\}\s+(\S+\.puml)", text, re.M)]


def check_page(page: Path) -> tuple[list[str], list[str]]:
    rel = page.relative_to(DOCS)
    meta = frontmatter.read(page)
    covers, verified = meta.get("covers") or {}, meta.get("verified") or {}
    errors, stale = [], []
    sources = []
    for repo, files in covers.items():
        sha = str(verified.get(repo, ""))
        if git(repo, "cat-file", "-e", f"{sha}^{{commit}}").returncode != 0:
            errors.append(f"{rel}: verified.{repo} {sha!r} is not a commit in {repo}")
            continue
        for f in files:
            path = WORKSPACE / repo / f
            if not path.exists():
                errors.append(f"{rel}: covered file {repo}/{f} does not exist")
            elif path.is_file():  # a covered folder counts for changes, not for diagram names
                sources.append(path.read_text(encoding="utf-8", errors="replace"))
        existing = [f for f in files if (WORKSPACE / repo / f).exists()]
        if existing:
            diff = git(repo, "diff", "--name-only", sha, "--", *existing).stdout.split()
            if diff:
                n = git(repo, "rev-list", "--count", f"{sha}..HEAD", "--", *existing).stdout.strip()
                stale.append(f"{rel}: {repo} changed since {sha} ({n} commit(s)"
                             f"{', plus uncommitted edits' if git(repo, 'diff', '--quiet', 'HEAD', '--', *existing).returncode else ''}): "
                             + ", ".join(Path(d).name for d in diff))
    if covers and sources:
        code = "\n".join(sources)
        for puml in diagrams_of(page):
            text = puml.read_text(encoding="utf-8")
            # Only sequence diagrams name methods of the page's code; shared model
            # diagrams (storage-model, …) are checked by hand when their model changes.
            if not re.search(r"^\s*(participant|actor)\b", text, re.M):
                continue
            for name in sorted(diagram_names(text)):
                if not re.search(rf"\b{re.escape(name)}\b", code):
                    errors.append(f"{rel}: diagram {puml.name} names {name!r}, "
                                  f"not found in the page's covered files")
    return errors, stale


def set_verified(page_arg: str) -> int:
    page = (DOCS / page_arg).with_suffix(".md") if not page_arg.endswith(".md") else DOCS / page_arg
    if not page.is_file():
        page = Path(page_arg).resolve()
    meta = frontmatter.read(page)
    text = page.read_text(encoding="utf-8")
    for repo in (meta.get("covers") or {}):
        head = git(repo, "rev-parse", "--short", "HEAD").stdout.strip()
        text, n = re.subn(rf"(^verified:\n(?:  .*\n)*?  {re.escape(repo)}: )\S+",
                          rf"\g<1>{head}", text, count=1, flags=re.M)
        if n == 0:
            print(f"{page}: no verified entry for {repo}", file=sys.stderr)
            return 1
        print(f"{page.relative_to(DOCS)}: verified.{repo} = {head}")
    page.write_text(text, encoding="utf-8")
    return 0


def missing_descriptions() -> list[str]:
    """Enum values without an explanation in docs/reference/descriptions.yaml."""
    import yaml
    import codefacts
    data = yaml.safe_load((DOCS / "reference" / "descriptions.yaml").read_text(encoding="utf-8")) or {}
    out = []
    for name, expl in (data.get("enums") or {}).items():
        values = codefacts.java_enum_constants(codefacts.read(WORKSPACE, codefacts.enum_path(name)))
        out += [f"{name}.{v}" for v in values if v not in (expl or {})]
    return out


SOURCES = {
    "cyrodracs": ("src/main/java", ".java"),
    "cyrodracs_frontend": ("lib", ".dart"),
    "photracs_tests_ui": ("testkit/src/main/java", ".java"),
}


def missing_sources() -> list[str]:
    """Source folders of SOURCES that do not exist in the workspace."""
    return [f"source folder {WORKSPACE / repo / folder} not found (wrong CYRODRACS_WORKSPACE?)"
            for repo, (folder, _) in SOURCES.items() if not (WORKSPACE / repo / folder).is_dir()]


def undocumented() -> list[str]:
    """Source files neither covered by a guide page nor named by a {cls} role.
    Missing folders are reported by missing_sources()."""
    covered: dict[str, list[str]] = {}
    named: set[str] = set()
    for page in guide_pages():
        for repo, files in (frontmatter.read(page).get("covers") or {}).items():
            covered.setdefault(repo, []).extend(files)
        named |= set(re.findall(r"\{cls\}`([A-Za-z_]\w*)`", page.read_text(encoding="utf-8")))
    out = []
    for repo, (folder, ext) in SOURCES.items():
        base = WORKSPACE / repo
        for f in sorted((base / folder).rglob(f"*{ext}")):
            rel = f.relative_to(base).as_posix()
            if any(rel == c or rel.startswith(c.rstrip("/") + "/") for c in covered.get(repo, [])):
                continue
            classes = {f.stem} if ext == ".java" else set(re.findall(
                r"^(?:abstract |sealed )?(?:class|enum|mixin) ([A-Za-z_]\w*)", f.read_text(encoding="utf-8"), re.M))
            if classes & named:
                continue
            out.append(f"{repo}/{rel}")
    return out


def main() -> int:
    if len(sys.argv) == 3 and sys.argv[1] == "--verified":
        return set_verified(sys.argv[2])
    strict = sys.argv[1:] == ["--strict"]
    if sys.argv[1:] and not strict:
        print("usage: check_drift.py [--strict | --verified PAGE]", file=sys.stderr)
        return 2
    errors, stale, n = missing_sources(), [], 0
    for page in guide_pages():
        e, s = check_page(page)
        errors += e
        stale += s
        n += 1
    print(f"drift: {n} guide pages checked")
    missing = missing_descriptions()
    if missing:
        print(f"  MISSING explanation in reference/descriptions.yaml: {', '.join(missing)}")
    for s in stale:
        print(f"  STALE {s}")
    for page in guide_pages():
        for i, line in enumerate(page.read_text(encoding="utf-8").splitlines(), 1):
            if line.strip().startswith("```{known-issue}"):
                print(f"  KNOWN-ISSUE {page.relative_to(DOCS)}:{i} (delete when the bug is fixed)")
    hints = undocumented()
    if hints:
        print(f"  HINT {len(hints)} source file(s) no guide page covers or names "
              f"(new code to document?):")
        for h in hints:
            print(f"    {h}")
    for e in errors:
        print(f"  {e}")
    failed = bool(errors) or (strict and bool(stale))
    print(f"drift: {'FAILED' if failed else 'OK'} ({len(errors)} problem(s), "
          f"{len(stale)} stale page(s) to re-check"
          f"{'; --strict: stale pages fail' if strict and stale else ''})")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
