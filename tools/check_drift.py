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
  python3 tools/check_drift.py --moved [PAGE …]  # follow pure moves (below)
  python3 tools/check_drift.py --site DOCS_DIR [--strict | --verified PAGE]

--site (repo split F4): check the guide pages of another docs site on these
tools, e.g. ../photracs_docs/docs (its build.sh check / verified). Pages and
`verified` work as here; the MISSING explanations and the HINT list of
undocumented code belong to the framework site and are left out.

--moved (separation decision R5-Q3): for every covered file or folder that no
longer exists, git's rename detection between the page's verified commit and
HEAD of the same repo finds the new path (also in a sub-folder of the repo,
e.g. a move into a sub-folder), and covers: is rewritten to it. When every covered
file of that repo is unchanged since the verified commit or only moved
(content byte-identical apart from the `package` line of a Java file, no
uncommitted edits), the page's verified commit for that repo is set to HEAD.
Anything else (rename + edit, a deleted file, an added file in a moved folder,
another covered file changed) keeps the page STALE for a re-read by hand.

Moves to another repo (repo split phase E4) follow CROSS_MOVES: a covered
path below the old repo's prefix (cyrodracs:photracs/...) that git finds no
move for is looked up in the new repo without the prefix (photracs:...). The
entry moves to the new repo's covers: block (created if missing). Content
equal to the old repo's verified commit (same package rule, no uncommitted
edits) sets the new repo's verified to its HEAD; otherwise to its first
commit (the import), and the page needs a re-read by hand. Only block-style
covers: lists are rewritten for cross-repo moves.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "docs" / "_ext"))
import frontmatter  # noqa: E402
import codefacts  # noqa: E402

DOCS = ROOT / "docs"
OWN_SITE = True  # False under --site: another docs site on these tools
WORKSPACE = codefacts.find_workspace(ROOT)  # $CYRODRACS_WORKSPACE, else walk up to cyrodracs_db/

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


def page_name(page: Path) -> str:
    try:
        return page.relative_to(DOCS).as_posix()
    except ValueError:  # a page outside docs/ (tool tests)
        return str(page)


def check_page(page: Path) -> tuple[list[str], list[str]]:
    rel = page_name(page)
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
    data = yaml.safe_load((DOCS / "reference" / "descriptions.yaml").read_text(encoding="utf-8")) or {}
    out = []
    for name, expl in (data.get("enums") or {}).items():
        values = codefacts.java_enum_constants(codefacts.read(WORKSPACE, codefacts.enum_path(name)))
        out += [f"{name}.{v}" for v in values if v not in (expl or {})]
    return out


# Source folders per repo key, each with its file suffix (separation phase
# S4c0: a list, so one repo can hold several roots; since repo split phase E4
# the framework and the application photracs are separate repos).
SOURCES: dict[str, list[tuple[str, str]]] = {
    "cyrodracs": [("framework/src/main/java", ".java"),  # a Maven reactor since playground D2a
                  ("test-support/src/main/java", ".java"),  # module test-support since playground D2b
                  ("testkit/src/main/java", ".java")],  # the UI testkit, a module since playground D8a
    "photracs": [("src/main/java", ".java")],
    "cyrodracs_frontend": [("lib", ".dart")],
    # photracs_tests_ui/testkit is no root since D8a: the testkit moved to the
    # framework (cross-repo, so covers: were re-pointed by hand, review5 S5);
    # its old copy there was deleted in D8b (release 0.3.0).
}


def missing_sources() -> list[str]:
    """Source folders of SOURCES that do not exist in the workspace."""
    return [f"source folder {WORKSPACE / repo / folder} not found (wrong CYRODRACS_WORKSPACE?)"
            for repo, roots in SOURCES.items() for folder, _ in roots
            if not (WORKSPACE / repo / folder).is_dir()]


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
    for repo, folder, ext in ((r, fo, e) for r, roots in SOURCES.items() for fo, e in roots):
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


# --- pure moves (--moved, R5-Q3) --------------------------------------------

_PACKAGE_LINE = re.compile(rb"^package\s+[\w.]+\s*;[ \t]*\r?$", re.M)


def _blob(repo: str, rev: str, path: str) -> bytes | None:
    r = subprocess.run(["git", "-C", str(WORKSPACE / repo), "cat-file", "blob", f"{rev}:{path}"],
                       capture_output=True)
    return r.stdout if r.returncode == 0 else None


def _without_package(path: str, data: bytes) -> bytes:
    """Content with the (first) package line blanked; only Java files have one."""
    return _PACKAGE_LINE.sub(b"", data, count=1) if path.endswith(".java") else data


def _renames(repo: str, sha: str) -> dict[str, str]:
    """old path -> new path for every move between sha and HEAD.

    git's rename detection pairs most moves (low threshold on purpose: the
    content is compared exactly afterwards). A very small Java file whose
    package line changed can fall below any threshold; such a deleted file is
    paired with the one added file of the same name whose content equals it
    apart from the package line."""
    out = git(repo, "-c", "diff.renameLimit=0", "diff", "-M30%", "--name-status", "-z",
              sha, "HEAD").stdout.split("\0")
    renames, deleted, added, i = {}, [], [], 0
    while i < len(out) - 1:
        status = out[i]
        if status.startswith(("R", "C")):
            if status.startswith("R"):
                renames[out[i + 1]] = out[i + 2]
            i += 3
            continue
        if status == "D":
            deleted.append(out[i + 1])
        elif status == "A":
            added.append(out[i + 1])
        i += 2
    for old in deleted:
        name = Path(old).name
        a = _blob(repo, sha, old)
        same = [n for n in added if Path(n).name == name
                and _without_package(n, _blob(repo, "HEAD", n) or b"") == _without_package(old, a or b"")]
        if a is not None and len(same) == 1:
            renames[old] = same[0]
    return renames


def _tree_files(repo: str, rev: str, folder: str) -> list[str]:
    return git(repo, "ls-tree", "-r", "--name-only", rev, "--", folder.rstrip("/") + "/").stdout.split()


def _pure_move(repo: str, sha: str, old: str, new: str) -> bool:
    """new at HEAD (and in the work tree) equals old at sha apart from the package line."""
    if git(repo, "diff", "--quiet", "HEAD", "--", new).returncode != 0:
        return False  # uncommitted edits
    a, b = _blob(repo, sha, old), _blob(repo, "HEAD", new)
    return a is not None and b is not None and _without_package(old, a) == _without_package(new, b)


def _follow(repo: str, sha: str, path: str, renames: dict[str, str]) -> tuple[str | None, bool]:
    """(new path or None, pure) for a covered file or folder missing in the work tree."""
    if git(repo, "cat-file", "-e", f"{sha}:{path}").returncode != 0:
        return None, False
    files = _tree_files(repo, sha, path)
    if not files:  # a file
        new = renames.get(path)
        return (new, _pure_move(repo, sha, path, new)) if new else (None, False)
    prefix = path.rstrip("/") + "/"
    targets, folders = {}, set()
    for f in files:
        new = renames.get(f)
        rel = f[len(prefix):]
        if not new or not new.endswith("/" + rel):
            return None, False  # deleted, or not moved along with the folder
        targets[f] = new
        folders.add(new[:-len(rel) - 1])
    if len(folders) != 1:
        return None, False
    folder = folders.pop()
    pure = (sorted(_tree_files(repo, "HEAD", folder)) == sorted(targets.values())
            and all(_pure_move(repo, sha, f, n) for f, n in targets.items()))
    return folder, pure


def _replace_cover(text: str, repo: str, old: str, new: str) -> str:
    """Rewrite one covers entry of repo in the front matter (block or flow style)."""
    end = text.find("\n---", 4)
    head, rest = text[:end], text[end:]
    m = re.search(r"^covers:.*\n((?:[ \t]+.*\n?)*)", head, re.M)
    sec = re.search(rf"^  {re.escape(repo)}:.*\n?(?:    .*\n?)*", m.group(1), re.M)
    block = re.sub(rf"(?<=[\s\[,]){re.escape(old)}(?=\s*(?:,|\]|$))", new.replace("\\", "\\\\"),
                   sec.group(0), count=1, flags=re.M)
    start = m.start(1) + sec.start()
    head = head[:start] + block + head[start + len(sec.group(0)):]
    return head + rest


def _set_verified_text(text: str, repo: str, head: str) -> str:
    return re.sub(rf"(^verified:\n(?:  .*\n)*?  {re.escape(repo)}: )\S+",
                  rf"\g<1>{head}", text, count=1, flags=re.M)


# Moves to another repo (repo split phase E4): (old repo, path prefix in it,
# new repo, prefix in the new repo).
CROSS_MOVES: list[tuple[str, str, str, str]] = [
    ("cyrodracs", "photracs/", "photracs", ""),
]


def _cross_target(repo: str, path: str) -> tuple[str, str] | None:
    for old_repo, old_prefix, new_repo, new_prefix in CROSS_MOVES:
        if repo == old_repo and path.startswith(old_prefix):
            return new_repo, new_prefix + path[len(old_prefix):]
    return None


def _cross_follow(repo: str, sha: str, path: str) -> tuple[str, str, bool] | None:
    """(new repo, new path, pure) for a covered path moved to another repo, or None.

    pure: the new repo's HEAD (and work tree) holds the same files with the same
    content as the old repo at sha (Java package line aside)."""
    target = _cross_target(repo, path)
    if target is None or git(repo, "cat-file", "-e", f"{sha}:{path}").returncode != 0:
        return None
    new_repo, new = target
    if not (WORKSPACE / new_repo / new).exists():
        return None
    old_files = _tree_files(repo, sha, path)
    if old_files:  # a folder
        prefix_old, prefix_new = path.rstrip("/") + "/", new.rstrip("/") + "/"
        pairs = [(f, prefix_new + f[len(prefix_old):]) for f in old_files]
        same_set = sorted(_tree_files(new_repo, "HEAD", new)) == sorted(n for _, n in pairs)
    else:
        pairs, same_set = [(path, new)], True
    clean = git(new_repo, "diff", "--quiet", "HEAD", "--", new).returncode == 0
    pure = same_set and clean and all(
        (a := _blob(repo, sha, o)) is not None and (b := _blob(new_repo, "HEAD", n)) is not None
        and _without_package(o, a) == _without_package(n, b) for o, n in pairs)
    return new_repo, new, pure


def _covers_block(text: str) -> tuple[int, int]:
    """Start and end offsets of the covers: block's body in the front matter."""
    end = text.find("\n---", 4)
    m = re.search(r"^covers:.*\n((?:[ \t]+.*\n?)*)", text[:end + 1], re.M)
    return m.start(1), m.end(1)


def _move_cover_across(text: str, repo: str, old: str, new_repo: str, new: str) -> str | None:
    """Move one block-style covers entry to another repo's list; None if not block style."""
    s, e = _covers_block(text)
    body = text[s:e]
    line = re.search(rf"^    - {re.escape(old)}[ \t]*\n", body, re.M)
    if not line:
        return None
    body = body[:line.start()] + body[line.end():]
    sec = re.search(rf"^  {re.escape(repo)}:[ \t]*\n(?=  \S|\Z)", body, re.M)
    if sec:  # the old repo's list is empty now
        body = body[:sec.start()] + body[sec.end():]
    target = re.search(rf"^  {re.escape(new_repo)}:(.*)\n((?:    .*\n)*)", body, re.M)
    if target and target.group(1).strip():
        return None  # flow style
    if target:
        body = body[:target.end()] + f"    - {new}\n" + body[target.end():]
    else:
        body = body + f"  {new_repo}:\n    - {new}\n"
    return text[:s] + body + text[e:]


def _set_verified_any(text: str, repo: str, sha: str) -> str:
    """Set (or add) verified.<repo>; drop verified entries of repos no longer covered."""
    if re.search(rf"^verified:\n(?:  .*\n)*?  {re.escape(repo)}: ", text, re.M):
        return _set_verified_text(text, repo, sha)
    m = re.search(r"^verified:\n((?:  .*\n)*)", text, re.M)
    return text[:m.end()] + f"  {repo}: {sha}\n" + text[m.end():]


def _drop_verified(text: str, repo: str) -> str:
    m = re.search(r"^verified:\n((?:  .*\n)*)", text, re.M)
    body = re.sub(rf"^  {re.escape(repo)}: .*\n", "", m.group(1), count=1, flags=re.M)
    return text[:m.start(1)] + body + text[m.end(1):]


def follow_moves(page: Path) -> list[str]:
    """Apply --moved to one page; returns report lines (page file rewritten if needed)."""
    name = page_name(page)
    meta = frontmatter.read(page)
    covers, verified = meta.get("covers") or {}, meta.get("verified") or {}
    text, report = page.read_text(encoding="utf-8"), []
    across: dict[str, list[bool]] = {}  # new repo -> purity of each entry moved there
    for repo, files in covers.items():
        sha = str(verified.get(repo, ""))
        if git(repo, "cat-file", "-e", f"{sha}^{{commit}}").returncode != 0:
            continue
        renames, moved, clean = None, False, True
        for f in files:
            path = WORKSPACE / repo / f
            if path.is_file() or (path.is_dir() and any(p.is_file() for p in path.rglob("*"))):
                if git(repo, "diff", "--quiet", sha, "--", f).returncode != 0:
                    clean = False
                continue
            if renames is None:
                renames = _renames(repo, sha)
            new, pure = _follow(repo, sha, f, renames)
            if new is None:
                cross = _cross_follow(repo, sha, f)
                if cross is not None:
                    new_repo, new_path, pure = cross
                    changed = _move_cover_across(text, repo, f, new_repo, new_path)
                    if changed is None:
                        clean = False
                        report.append(f"{name}: {repo}/{f} moved to {new_repo}/{new_path}, "
                                      "but covers: is not in block style: edit by hand")
                        continue
                    text = changed
                    across.setdefault(new_repo, []).append(pure)
                    report.append(f"{name}: covers {repo}/{f} -> {new_repo}/{new_path}"
                                  f"{'' if pure else ' (content changed: re-read the page)'}")
                    continue
                clean = False
                report.append(f"{name}: {repo}/{f} gone, no move found (stays an error)")
                continue
            text = _replace_cover(text, repo, f, new)
            moved = True
            clean = clean and pure
            report.append(f"{name}: covers {repo}/{f} -> {new}"
                          f"{'' if pure else ' (content changed: page stays STALE)'}")
        if moved and clean:
            head = git(repo, "rev-parse", "--short", "HEAD").stdout.strip()
            text = _set_verified_text(text, repo, head)
            report.append(f"{name}: only pure moves in {repo}, verified.{repo} = {head}")
        elif moved:
            report.append(f"{name}: {repo} has other changes since {sha}, verified unchanged (STALE)")
    for new_repo, purity in across.items():
        old_sha = str(verified.get(new_repo, ""))
        if all(purity) and (not old_sha or git(new_repo, "diff", "--quiet", old_sha, "--",
                                               *(covers.get(new_repo) or ["."])).returncode == 0):
            sha = git(new_repo, "rev-parse", "--short", "HEAD").stdout.strip()
            report.append(f"{name}: only pure moves into {new_repo}, verified.{new_repo} = {sha}")
        elif old_sha:
            sha = old_sha
            report.append(f"{name}: {new_repo} has changed content, verified.{new_repo} unchanged (STALE)")
        else:
            sha = git(new_repo, "rev-list", "--max-parents=0", "--abbrev-commit", "HEAD").stdout.split()[-1]
            report.append(f"{name}: {new_repo} content changed since the move, "
                          f"verified.{new_repo} = {sha} (its first commit): re-read the page by hand")
        text = _set_verified_any(text, new_repo, sha)
    for repo in covers:
        if across and not re.search(rf"^  {re.escape(repo)}:", text[slice(*_covers_block(text))], re.M):
            text = _drop_verified(text, repo)
            report.append(f"{name}: no covers left in {repo}, verified.{repo} removed")
    if report:
        page.write_text(text, encoding="utf-8")
    return report


def moved_main(args: list[str]) -> int:
    pages = guide_pages() if not args else [
        (DOCS / a).with_suffix(".md") if not a.endswith(".md") else DOCS / a for a in args]
    for page in pages:
        if not page.is_file():
            print(f"no such page: {page}", file=sys.stderr)
            return 2
    lines = [l for page in pages for l in follow_moves(page)]
    for l in lines:
        print(f"  {l}")
    print(f"moved: {len(pages)} guide page(s) checked, {len(lines)} note(s)")
    return 0


def main() -> int:
    global DOCS, OWN_SITE
    if sys.argv[1:2] == ["--site"]:
        if len(sys.argv) < 3 or not (Path(sys.argv[2]) / "conf.py").is_file():
            print("check_drift.py: --site needs a docs folder with conf.py", file=sys.stderr)
            return 2
        DOCS, OWN_SITE = Path(sys.argv[2]).resolve(), False
        del sys.argv[1:3]
    if len(sys.argv) == 3 and sys.argv[1] == "--verified":
        return set_verified(sys.argv[2])
    if sys.argv[1:2] == ["--moved"]:
        return moved_main(sys.argv[2:])
    strict = sys.argv[1:] == ["--strict"]
    if sys.argv[1:] and not strict:
        print("usage: check_drift.py [--site DOCS_DIR] [--strict | --verified PAGE | --moved [PAGE ...]]", file=sys.stderr)
        return 2
    errors, stale, n = missing_sources(), [], 0
    for page in guide_pages():
        e, s = check_page(page)
        errors += e
        stale += s
        n += 1
    print(f"drift: {n} guide pages checked{'' if OWN_SITE else f' ({DOCS.parent.name})'}")
    missing = missing_descriptions() if OWN_SITE else []
    if missing:
        print(f"  MISSING explanation in reference/descriptions.yaml: {', '.join(missing)}")
    for s in stale:
        print(f"  STALE {s}")
    for page in guide_pages():
        for i, line in enumerate(page.read_text(encoding="utf-8").splitlines(), 1):
            if line.strip().startswith("```{known-issue}"):
                print(f"  KNOWN-ISSUE {page.relative_to(DOCS)}:{i} (delete when the bug is fixed)")
    hints = undocumented() if OWN_SITE else []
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
