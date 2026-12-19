"""Spec section IDs and references — the one parser shared by the Sphinx
extension (``specrefs``) and ``tools/check_refs.py``.

Conventions (see README "Spec IDs"):

* A heading defines an ID when its text starts with one, optionally after
  ``Task``: ``### CF3.4.3 Picker …``, ``## Task G5 — EditorStack``.
  A range like ``Task G5–G8 Dependency Order`` defines nothing.
* Each prefix (CF, G, E, …) belongs to exactly one spec file, so a bare
  reference like ``G7.8`` can be resolved without naming the file.
* Two docs sites, one index (repo split F2): the framework's specs in
  ``cyrodracs_docs/docs/specs`` and the application's in
  ``photracs_docs/docs/specs``. ``index_specs`` takes the sites; spec file
  names and prefixes are unique over all of them, so reference text never
  says which site a spec is on.
* References: ``gridElement.md G7.8``, ``domainEntities.md Task D4`` or a
  bare ``CF3.4.3``. A trailing sentence dot is not part of the ID.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

# One or two capitals + number, then dotted numbers: G7, G7.8, CF3.4.3.
ID_PATTERN = r"[A-Z]{1,2}\d+(?:\.\d+)*"

# Heading text -> defining ID. Not followed by a word char or by a range "–G8".
_HEADING_ID = re.compile(
    rf"^(?:Task\s+)?({ID_PATTERN})(?![\w.]|\s*[–-]\s*[A-Z]{{1,2}}\d)"
)

_MD_HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
_FENCE_OPEN = re.compile(r"^ {0,3}(`{3,}|~{3,})")


class FenceTracker:
    """CommonMark-style code fence state: a fence closes only with a bare
    fence of the same character and at least the same length."""

    def __init__(self):
        self.open: str | None = None

    def is_code(self, line: str) -> bool:
        """Feed one line; True if it is a fence line or inside a code block."""
        if self.open is None:
            m = _FENCE_OPEN.match(line)
            if m:
                self.open = m.group(1)
                return True
            return False
        stripped = line.strip()
        if (stripped and set(stripped) == {self.open[0]}
                and len(stripped) >= len(self.open) and len(line) - len(line.lstrip(" ")) <= 3):
            self.open = None
        return True


def heading_id(title: str) -> str | None:
    """Return the ID a heading defines, or None."""
    m = _HEADING_ID.match(title.strip())
    return m.group(1) if m else None


def prefix_of(spec_id: str) -> str:
    return re.match(r"[A-Z]+", spec_id).group(0)


@dataclass
class SpecSite:
    """One docs site: its name (the repo), its spec folder and where its HTML
    is (a folder of the built site or a URL; only the Sphinx links use it)."""

    name: str
    spec_dir: Path
    base: str | None = None


@dataclass
class SpecIndex:
    """IDs per spec file, the prefix -> spec ownership and the site of each spec."""

    ids: dict[str, dict[str, int]] = field(default_factory=dict)  # spec -> {ID: line}
    prefixes: dict[str, str] = field(default_factory=dict)  # prefix -> spec
    problems: list[str] = field(default_factory=list)
    site_of: dict[str, str] = field(default_factory=dict)  # spec -> site name

    def add_spec(self, spec: str, site: str, where: str) -> bool:
        """Register a spec file of a site; a file name on two sites is rejected."""
        other = self.site_of.setdefault(spec, site)
        if other != site:
            self.problems.append(f"{where}: spec {spec}.md exists on both sites "
                                 f"({other} and {site}); spec file names are unique")
            return False
        self.ids.setdefault(spec, {})
        return True

    def add(self, spec: str, spec_id: str, where: str, line: int = 0) -> bool:
        """Register an ID; return False (and record why) if it is rejected."""
        ids = self.ids.setdefault(spec, {})
        if spec_id in ids:
            self.problems.append(f"{where}: duplicate ID {spec_id} (first one wins)")
            return False
        owner = self.prefixes.setdefault(prefix_of(spec_id), spec)
        if owner != spec:
            site = self.site_of.get(owner)
            self.problems.append(
                f"{where}: prefix {prefix_of(spec_id)} of {spec_id} already belongs to {owner}.md"
                + (f" ({site})" if site and site != self.site_of.get(spec) else "")
            )
            return False
        ids[spec_id] = line
        return True

    def owner(self, spec_id: str) -> str | None:
        """Spec that defines this ID (via its prefix), if the ID exists."""
        spec = self.prefixes.get(prefix_of(spec_id))
        return spec if spec and spec_id in self.ids.get(spec, {}) else None

    @property
    def specs(self) -> set[str]:
        return set(self.ids)


def iter_headings(text: str):
    """Yield (line_no, level, heading_text) for Markdown headings outside code fences."""
    fences = FenceTracker()
    for no, line in enumerate(text.splitlines(), 1):
        if fences.is_code(line):
            continue
        m = _MD_HEADING.match(line)
        if m:
            yield no, len(m.group(1)), m.group(2)


def defining_id(title: str, enclosing_ids) -> str | None:
    """ID a heading defines, given the IDs of the headings it is nested in.

    A heading that repeats an enclosing heading's ID (``### E8 Implementation
    Status`` under ``## Task E8``) is a sub-heading, not a second definition.
    """
    sid = heading_id(title)
    return None if sid in enclosing_ids else sid


def index_specs(sites, index: SpecIndex | None = None) -> SpecIndex:
    """Build the ID index from the Markdown sources of one or more sites (used
    by the check, and by the Sphinx build for the sibling site).

    ``sites`` is a spec folder or a list of :class:`SpecSite`. A missing spec
    folder is a problem, never skipped: a site without its sibling must not
    pass silently.
    """
    index = index if index is not None else SpecIndex()
    if isinstance(sites, (str, Path)):
        sites = [SpecSite("specs", Path(sites))]
    for site in sites:
        spec_dir = Path(site.spec_dir)
        if not spec_dir.is_dir():
            index.problems.append(f"spec folder {spec_dir} of {site.name} not found "
                                  "(clone the sibling docs repo next to this one)")
            continue
        _index_dir(index, site.name, spec_dir)
    return index


def _index_dir(index: SpecIndex, site: str, spec_dir: Path) -> None:
    for path in sorted(spec_dir.glob("*.md")):
        spec = path.stem
        if not index.add_spec(spec, site, f"{site}/{path.name}"):
            continue
        stack: list[tuple[int, str | None]] = []  # (level, id) of enclosing headings
        for no, level, title in iter_headings(path.read_text(encoding="utf-8")):
            while stack and stack[-1][0] >= level:
                stack.pop()
            sid = defining_id(title, {i for _, i in stack})
            if sid:
                index.add(spec, sid, f"{site}/{path.name}:{no}", no)
            stack.append((level, heading_id(title)))


# --- references ---------------------------------------------------------------

# "gridElement.md G7.8", "`components.md` C1.10", "domainEntities.md Task D4".
FILE_REF = re.compile(
    rf"(?<![\w/.-])([A-Za-z][A-Za-z0-9]*)\.md`?(?:[ \t]+(?:Task[ \t]+|§)?({ID_PATTERN}))?(?![\w])"
)
# Bare "CF3.4.3" / "G7.8": needs a dot so that "C1" or "E2E" alone don't count.
BARE_REF = re.compile(rf"(?<![\w./-])([A-Z]{{1,2}}\d+(?:\.\d+)+)(?![\w]|\.\d)")


@dataclass
class Ref:
    start: int
    end: int
    spec: str | None  # file named in the ref, or None for a bare ID
    spec_id: str | None


def find_refs(text: str) -> list[Ref]:
    """All spec references in a piece of text, in order, non-overlapping."""
    refs: list[Ref] = []
    taken: list[tuple[int, int]] = []
    for m in FILE_REF.finditer(text):
        refs.append(Ref(m.start(), m.end(), m.group(1), m.group(2)))
        taken.append((m.start(), m.end()))
    for m in BARE_REF.finditer(text):
        if any(a <= m.start() < b for a, b in taken):
            continue
        refs.append(Ref(m.start(), m.end(), None, m.group(1)))
    return sorted(refs, key=lambda r: r.start)


def resolve(ref: Ref, index: SpecIndex, known_prefix_only: bool = True):
    """Return (spec, spec_id, error). spec_id may be None for a plain file ref.

    For bare IDs whose prefix no spec owns, returns (None, None, None): such
    tokens (version numbers etc.) are not spec references at all.
    """
    if ref.spec is not None:
        if ref.spec not in index.specs:
            return None, None, f"unknown spec file {ref.spec}.md"
        if ref.spec_id is None:
            return ref.spec, None, None
        if ref.spec_id not in index.ids[ref.spec]:
            return ref.spec, None, f"{ref.spec}.md has no section {ref.spec_id}"
        return ref.spec, ref.spec_id, None
    owner_spec = index.prefixes.get(prefix_of(ref.spec_id))
    if owner_spec is None:
        return None, None, None if known_prefix_only else f"unknown prefix in {ref.spec_id}"
    if ref.spec_id not in index.ids[owner_spec]:
        return owner_spec, None, f"no section {ref.spec_id} in {owner_spec}.md"
    return owner_spec, ref.spec_id, None
