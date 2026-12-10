"""Sphinx extension: anchors for spec section IDs and auto-links for references.

* Every heading that defines an ID (``### CF3.4.3 …``) gets that ID as its
  HTML anchor: ``specs/columnFilters.html#CF3.4.3``.
* ``gridElement.md G7.8``, `` `gridElement.md` `` and bare ``CF3.4.3`` in text
  become links. Code blocks, headings and existing links are left alone.
* A reference to a missing spec or section is a build warning (so ``-W``
  fails), using exactly the parser of ``tools/check_refs.py``.
"""
from __future__ import annotations

import re

from docutils import nodes
from sphinx.util import logging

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
    uri = app.builder.get_relative_uri(fromdoc, SPEC_DIR + spec)
    if sid:
        uri += "#" + sid
    ref = nodes.reference("", "", internal=True, refuri=uri, classes=["specref"])
    ref += nodes.literal(text, text) if inline_literal else nodes.Text(text)
    return ref


def _warn(node, text, err):
    logger.warning(f"spec reference {text!r}: {err}", location=node,
                   type="specrefs", subtype="ref")


def _inside_skipped(node) -> bool:
    return any(isinstance(a, SKIP_PARENTS) for a in _ancestors(node))


def _warn_guide(node, token):
    logger.warning(f"spec ID {token!r} in a guide page: guides describe the current "
                   f"behaviour themselves; link the spec file only (`file.md`)",
                   location=node, type="specrefs", subtype="guide")


def on_doctree_resolved(app, doctree, docname):
    index = _env_index(app.env)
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
            if mi and not in_specs:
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
            if not in_specs and ref.spec_id is not None and (spec or err):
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
    app.connect("doctree-read", on_doctree_read)
    app.connect("env-purge-doc", on_env_purge_doc)
    app.connect("env-merge-info", on_env_merge_info)
    app.connect("doctree-resolved", on_doctree_resolved)
    return {"version": "1.0", "parallel_read_safe": True, "parallel_write_safe": True,
            "env_version": 1}
