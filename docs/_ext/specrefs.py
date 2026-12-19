"""Sphinx extension: anchors for spec section IDs and auto-links for references.

* Every heading that defines an ID (``### CF3.4.3 …``) gets that ID as its
  HTML anchor: ``specs/columnFilters.html#CF3.4.3``.
* ``gridElement.md G7.8``, `` `gridElement.md` `` and bare ``CF3.4.3`` in text
  become links. Code blocks, headings and existing links are left alone.
* A reference to a missing spec or section is a build warning (so ``-W``
  fails), using exactly the parser of ``tools/check_refs.py``.
* Two sites, one index (repo split F2): ``specrefs_sibling`` in ``conf.py``
  names the other docs site (cyrodracs_docs <-> photracs_docs). Its specs are
  indexed from their Markdown sources, so references to them resolve with the
  same text and link to the sibling's HTML: its built folder
  (``docs/_build/html``, relative path) or, under ``build.sh serve``
  (``CYRODRACS_DOCS_SERVE=1``), its serve URL. Spec file names and prefixes
  are unique over both sites; a clash is a build warning. A configured sibling
  that is missing stops the build: neither site builds without the other.
"""
from __future__ import annotations

import os
import re
from dataclasses import dataclass
from pathlib import Path

from docutils import nodes
from sphinx.errors import ExtensionError
from sphinx.util import logging

import frontmatter
import specids

logger = logging.getLogger(__name__)

SPEC_DIR = "specs/"
SKIP_PARENTS = (nodes.literal_block, nodes.reference, nodes.title, nodes.raw,
                nodes.comment, nodes.target)
_LITERAL_FILE = re.compile(r"^([A-Za-z][A-Za-z0-9]*)\.md$")
_ID_AFTER_FILE = re.compile(rf"^([ \t]+(?:Task[ \t]+|§)?)({specids.ID_PATTERN})(?![\w])")


def _env_index(env) -> specids.SpecIndex:
    if not hasattr(env, "specrefs_index"):
        env.specrefs_index = specids.SpecIndex()
    return env.specrefs_index


# --- the sibling site -------------------------------------------------------------

@dataclass
class Sibling:
    name: str  # repo of the other site, e.g. photracs_docs
    title: str  # shown in the pointer line, e.g. "photracs docs"
    label: str  # what its specs are, e.g. "Application specs"
    spec_dir: Path
    base: str  # folder of its built HTML, or its serve URL
    is_url: bool
    index: str  # its spec index page, relative to its HTML root


def on_builder_inited(app):
    app.specrefs_sibling = None
    app.specrefs_sibling_index = specids.SpecIndex()
    app.specrefs_union = None
    cfg = app.config.specrefs_sibling
    if not cfg:
        return
    root = Path(cfg["root"])
    spec_dir = root / "docs" / "specs"
    if not spec_dir.is_dir():
        raise ExtensionError(f"specrefs: the sibling docs site {cfg['name']} is missing "
                             f"({spec_dir} not found); clone it next to this repo: "
                             "neither docs site builds without the other")
    serve = os.environ.get("CYRODRACS_DOCS_SERVE") == "1"
    base = cfg["serve_url"] if serve else str(root / "docs" / "_build" / "html")
    app.specrefs_sibling = Sibling(cfg["name"], cfg["title"], cfg["label"], spec_dir,
                                   base, serve, cfg.get("index", "index.html"))
    app.specrefs_sibling_index = specids.index_specs([specids.SpecSite(cfg["name"], spec_dir)])


def own_site(app) -> str:
    """Name of this site: its repo folder (the parent of docs/)."""
    return Path(app.confdir).resolve().parent.name


def on_consistency(app, env):
    """One index over both sites: this site's IDs (from the doctrees), then the
    sibling's (from its sources); a file name or prefix on both is a warning."""
    own, site = _env_index(env), own_site(app)
    union = specids.SpecIndex()
    for spec, ids in own.ids.items():
        union.add_spec(spec, site, spec)
        for sid, line in ids.items():
            union.add(spec, sid, spec, line)
    seen = len(union.problems)
    sib = app.specrefs_sibling
    if sib is not None:
        for spec, ids in app.specrefs_sibling_index.ids.items():
            if not union.add_spec(spec, sib.name, f"{sib.name}/{spec}.md"):
                continue
            for sid, line in ids.items():
                union.add(spec, sid, f"{sib.name}/{spec}.md:{line}", line)
    for problem in union.problems[seen:]:
        logger.warning(f"spec index over both sites: {problem}", type="specrefs", subtype="site")
    app.specrefs_union = union


def _index(app) -> specids.SpecIndex:
    """The union index once reading is done, else this site's own."""
    return getattr(app, "specrefs_union", None) or _env_index(app.env)


def sibling_uri(app, fromdoc: str, path: str) -> str:
    """Link from ``fromdoc`` to ``path`` (relative to the sibling's HTML root)."""
    sib = app.specrefs_sibling
    if sib.is_url:
        return sib.base.rstrip("/") + "/" + path
    up = "../" * app.builder.get_target_uri(fromdoc).count("/")
    return up + Path(os.path.relpath(sib.base, app.outdir)).as_posix() + "/" + path


def sibling_specs(app, area: str | None = None) -> list[str]:
    """Spec files of the sibling site (sorted), optionally only of one area."""
    sib = app.specrefs_sibling
    if sib is None:
        return []
    names = []
    for path in sorted(sib.spec_dir.glob("*.md"), key=lambda p: p.stem.lower()):
        if path.stem == "specifications":
            continue
        if area is None or frontmatter.read(path).get("area") == area:
            names.append(path.stem)
    return names


# --- reading: collect IDs, add anchors ------------------------------------------

def on_doctree_read(app, doctree):
    docname = app.env.docname
    if not docname.startswith(SPEC_DIR):
        return
    spec = docname[len(SPEC_DIR):]
    index = _env_index(app.env)
    index.ids.setdefault(spec, {})
    for section in doctree.findall(nodes.section):
        title = section.next_node(nodes.title)
        if title is None:
            continue
        enclosing = {
            specids.heading_id(anc.next_node(nodes.title).astext())
            for anc in _ancestors(section) if isinstance(anc, nodes.section)
        }
        sid = specids.defining_id(title.astext(), enclosing)
        if not sid:
            continue
        if index.add(spec, sid, f"{docname}", title.line or 0):
            section["ids"].insert(0, sid)
        else:
            logger.warning(index.problems[-1], location=title, type="specrefs", subtype="id")


def _ancestors(node):
    node = node.parent
    while node is not None:
        yield node
        node = node.parent


def on_env_purge_doc(app, env, docname):
    if not docname.startswith(SPEC_DIR) or not hasattr(env, "specrefs_index"):
        return
    spec = docname[len(SPEC_DIR):]
    index = env.specrefs_index
    for sid in index.ids.pop(spec, {}):
        prefix = specids.prefix_of(sid)
        if index.prefixes.get(prefix) == spec:
            del index.prefixes[prefix]


def on_env_merge_info(app, env, docnames, other):
    index = _env_index(env)
    for spec, ids in getattr(other, "specrefs_index", specids.SpecIndex()).ids.items():
        index.ids.setdefault(spec, {})
        for sid, line in ids.items():
            index.add(spec, sid, spec, line)


# --- resolving: turn references into links ---------------------------------------

def _link(app, fromdoc, spec, sid, text, inline_literal=False):
    sib = app.specrefs_sibling
    external = sib is not None and _index(app).site_of.get(spec) == sib.name
    if external:
        uri = sibling_uri(app, fromdoc, f"specs/{spec}.html")
    else:
        uri = app.builder.get_relative_uri(fromdoc, SPEC_DIR + spec)
    if sid:
        uri += "#" + sid
    ref = nodes.reference("", "", internal=not external, refuri=uri,
                          classes=["specref"] + (["specref-site"] if external else []))
    ref += nodes.literal(text, text) if inline_literal else nodes.Text(text)
    return ref


def _warn(node, text, err):
    logger.warning(f"spec reference {text!r}: {err}", location=node,
                   type="specrefs", subtype="ref")


def _inside_skipped(node) -> bool:
    return any(isinstance(a, SKIP_PARENTS) for a in _ancestors(node))


# Generated by specstatus from the specs' front matter: spec text, even on a guide
# page (photracs_docs has its spec index on the start page, repo split F3).
SPEC_TEXT_CLASSES = ("spec-index", "spec-shipped")


def _in_spec_text(node) -> bool:
    return any(c in SPEC_TEXT_CLASSES for a in _ancestors(node)
               if isinstance(a, nodes.Element) for c in a.get("classes", []))


def _warn_guide(node, token):
    logger.warning(f"spec ID {token!r} in a guide page: guides describe the current "
                   f"behaviour themselves; link the spec file only (`file.md`)",
                   location=node, type="specrefs", subtype="guide")


def on_doctree_resolved(app, doctree, docname):
    index = _index(app)
    if not index.specs:
        return
    # Outside the specs (guides, reference) spec files may be linked, but spec IDs
    # are task records and must not appear: they are reported, never linked.
    in_specs = docname.startswith(SPEC_DIR)

    # 1) Inline literals `foo.md`, optionally followed by " G7.8" in the next text node.
    for lit in list(doctree.findall(nodes.literal)):
        if _inside_skipped(lit):
            continue
        m = _LITERAL_FILE.match(lit.astext())
        if not m or m.group(1) not in index.specs:
            continue
        spec = m.group(1)
        sid = None
        nxt = lit.next_node(descend=False, siblings=True)
        if isinstance(nxt, nodes.Text):
            mi = _ID_AFTER_FILE.match(str(nxt))
            if mi and not (in_specs or _in_spec_text(lit)):
                _warn_guide(lit, f"{spec}.md {mi.group(2)}")
                missing = nodes.inline("", mi.group(2), classes=["specref-missing"])
                nxt.parent.replace(nxt, [nodes.Text(mi.group(1)), missing,
                                         nodes.Text(str(nxt)[mi.end():])])
            elif mi:
                if mi.group(2) in index.ids[spec]:
                    sid = mi.group(2)
                    rest = str(nxt)[mi.end():]
                    nxt.parent.replace(nxt, [nodes.Text(mi.group(1)),
                                             _link(app, docname, spec, sid, sid),
                                             nodes.Text(rest)])
                else:
                    _warn(lit, f"{spec}.md {mi.group(2)}", f"{spec}.md has no section {mi.group(2)}")
                    # Mark it so pass 2 doesn't report the same ID again as a bare ref.
                    missing = nodes.inline("", mi.group(2), classes=["specref-missing"])
                    nxt.parent.replace(nxt, [nodes.Text(mi.group(1)), missing,
                                             nodes.Text(str(nxt)[mi.end():])])
        lit.parent.replace(lit, _link(app, docname, spec, sid, lit.astext(), inline_literal=True))

    # 2) Plain text: "gridElement.md G7.8" and bare "CF3.4.3".
    for text in list(doctree.findall(nodes.Text)):
        if (_inside_skipped(text) or isinstance(text.parent, nodes.literal)
                or "specref-missing" in text.parent.get("classes", [])):
            continue
        s = str(text)
        refs = specids.find_refs(s)
        if not refs:
            continue
        new, pos = [], 0
        for ref in refs:
            if ref.spec is not None and ref.spec not in index.specs:
                continue  # README.md and other non-spec files
            spec, sid, err = specids.resolve(ref, index)
            token = s[ref.start:ref.end]
            if (not in_specs and ref.spec_id is not None and (spec or err)
                    and not _in_spec_text(text)):
                _warn_guide(text.parent, token)
                continue
            if err:
                _warn(text.parent, token, err)
                continue
            if spec is None:
                continue  # bare token whose prefix no spec owns (not a spec ref)
            new.append(nodes.Text(s[pos:ref.start]))
            new.append(_link(app, docname, spec, sid, token))
            pos = ref.end
        if new:
            new.append(nodes.Text(s[pos:]))
            text.parent.replace(text, new)


def setup(app):
    # {"name", "title", "label", "root", "serve_url", "index"} of the other docs site, or None
    app.add_config_value("specrefs_sibling", None, "env")
    app.connect("builder-inited", on_builder_inited)
    app.connect("env-check-consistency", on_consistency)
    app.connect("doctree-read", on_doctree_read)
    app.connect("env-purge-doc", on_env_purge_doc)
    app.connect("env-merge-info", on_env_merge_info)
    app.connect("doctree-resolved", on_doctree_resolved)
    return {"version": "1.0", "parallel_read_safe": True, "parallel_write_safe": True,
            "env_version": 1}
