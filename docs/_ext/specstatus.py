"""Sphinx extension: spec status front matter, generated index and shipped list.

Every spec (except specifications.md) starts with front matter::

    ---
    status: partial            # required, one of STATUSES
    topic: Column filters …    # required, one line for the index table
    status_note: "v1 done …"   # optional, free text (IDs in it become links)
    shipped: 2026-05-03        # optional, YYYY-MM-DD of the latest shipped part
    ---

Directives (used in specifications.md):

``{spec-index}``             table of all specs in toctree order (``:area:``: one area),
                             then one pointer line to the other docs site's specs
``{spec-recently-shipped}``  specs with ``shipped``, newest first (``:limit:``)

Each docs site (cyrodracs_docs, photracs_docs) indexes its own specs; the
pointer line names the sibling's (``specrefs_sibling`` in ``conf.py``, repo
split F2) and links to them.

Generated cells contain plain `file.md` literals and IDs, so ``specrefs``
(which runs later) links them like any other text.
"""
from __future__ import annotations

import datetime as dt
import re

from docutils import nodes
from docutils.parsers.rst import directives
from sphinx.util import logging
from sphinx.util.docutils import SphinxDirective

logger = logging.getLogger(__name__)

SPEC_DIR = "specs/"
INDEX_SPEC = "specs/specifications"

# The enumeration. Order = sort order nowhere; meaning in README.md.
STATUSES = {
    "planned": "Planned",
    "in-progress": "In progress",
    "partial": "Partial",
    "done": "Done",
    "future": "Future",
}
# Areas of the specs sidebar tree: slug -> title. Each area has a page
# specs/areas/<slug>.md whose toctree lists exactly the specs of that area.
AREAS = {
    "configuration-model": "Configuration model",
    "forms": "Forms",
    "lists": "Lists, tables and filters",
    "expressions": "Expressions",
    "frontend": "Frontend and UI",
    "infrastructure": "Infrastructure and migration",
}
AREA_DIR = "specs/areas/"
REQUIRED = ("status", "topic", "area")
OPTIONAL = ("status_note", "shipped")
# Keys Sphinx/MyST put into the same metadata dict themselves.
INTERNAL = {"myst_slugs", "wordcount", "tocdepth", "orphan", "nocomments", "nosearch"}
_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


class spec_index(nodes.General, nodes.Element):
    pass


class spec_shipped(nodes.General, nodes.Element):
    pass


class SpecIndexDirective(SphinxDirective):
    option_spec = {"area": directives.unchanged}

    def run(self):
        return [spec_index(area=self.options.get("area"))]


class SpecShippedDirective(SphinxDirective):
    option_spec = {"limit": directives.positive_int}

    def run(self):
        return [spec_shipped(limit=self.options.get("limit", 10))]


def _is_spec(docname: str) -> bool:
    return (docname.startswith(SPEC_DIR) and docname != INDEX_SPEC
            and not docname.startswith(AREA_DIR))


def _meta(env, docname) -> dict:
    """Front matter of a spec, normalised (dates as strings)."""
    meta = dict(env.metadata.get(docname, {}))
    if isinstance(meta.get("shipped"), (dt.date, dt.datetime)):
        meta["shipped"] = meta["shipped"].isoformat()[:10]
    return meta


def on_doctree_read(app, doctree):
    docname = app.env.docname
    if not _is_spec(docname):
        return
    meta = _meta(app.env, docname)
    where = (docname, 1)

    def warn(msg):
        logger.warning(f"front matter: {msg}", location=where, type="specstatus")

    for key in REQUIRED:
        if not str(meta.get(key, "")).strip():
            warn(f"missing required field {key!r}")
    status = meta.get("status")
    if status is not None and status not in STATUSES:
        warn(f"status {status!r} is not one of {', '.join(STATUSES)}")
    for key in meta:
        if key not in REQUIRED + OPTIONAL and key not in INTERNAL:
            warn(f"unknown field {key!r}")
    area = meta.get("area")
    if area is not None and area not in AREAS:
        warn(f"area {area!r} is not one of {', '.join(AREAS)}")
    shipped = meta.get("shipped")
    if shipped is not None and not _DATE.match(str(shipped)):
        warn(f"shipped {shipped!r} must be YYYY-MM-DD")


def _spec_docs(env, area: str | None = None) -> list[str]:
    """Specs in sidebar order (root toctree, then the area pages), then any others."""
    ordered, seen = [], set()

    def walk(doc):
        for d in env.toctree_includes.get(doc, []):
            if d in seen:
                continue
            seen.add(d)
            if _is_spec(d):
                ordered.append(d)
            walk(d)
    walk(env.config.root_doc)
    rest = sorted(d for d in env.found_docs if _is_spec(d) and d not in ordered)
    docs = ordered + rest
    return [d for d in docs if area is None or _meta(env, d).get("area") == area]


def on_consistency(app, env):
    """Each spec sits in the toctree of exactly its own area page."""
    for d in sorted(x for x in env.found_docs if _is_spec(x)):
        area = _meta(env, d).get("area")
        parents = [p for p, inc in env.toctree_includes.items() if d in inc and p.startswith(AREA_DIR)]
        if area in AREAS and parents != [AREA_DIR + area]:
            logger.warning(f"front matter: area {area!r}, but the spec is listed under "
                           f"{parents or 'no area page'}; add it to {AREA_DIR}{area}.md only",
                           location=(d, 1), type="specstatus")


def _inline(text: str) -> list[nodes.Node]:
    """Plain text with `backtick` spans rendered as inline code."""
    parts = re.split(r"`([^`]+)`", text)
    return [nodes.literal(p, p) if i % 2 else nodes.Text(p) for i, p in enumerate(parts) if p]


def _para(*children) -> nodes.paragraph:
    p = nodes.paragraph()
    for c in children:
        if isinstance(c, nodes.Node):
            p += c
        else:
            p.extend(_inline(c))
    return p


def _file_literal(docname: str) -> nodes.literal:
    name = docname[len(SPEC_DIR):] + ".md"
    return nodes.literal(name, name)


def _status_text(meta: dict) -> str:
    label = STATUSES.get(meta.get("status"), str(meta.get("status", "?")))
    note = meta.get("status_note")
    return f"{label} — {note}" if note else label


def _table(header, rows, widths) -> nodes.table:
    table = nodes.table(classes=["spec-index"])
    tgroup = nodes.tgroup(cols=len(header))
    table += tgroup
    for w in widths:
        tgroup += nodes.colspec(colwidth=w)
    thead = nodes.thead()
    tgroup += thead
    hrow = nodes.row()
    for h in header:
        hrow += nodes.entry("", _para(h))
    thead += hrow
    tbody = nodes.tbody()
    tgroup += tbody
    for cells in rows:
        row = nodes.row()
        for cell in cells:
            row += nodes.entry("", _para(*cell) if isinstance(cell, tuple) else _para(cell))
        tbody += row
    return table


def _sibling_pointer(app, docname, area):
    """One line naming the other site's specs (of this area): "Application specs
    (photracs docs): `lenses.md`, …". specrefs links the file names across."""
    sib = getattr(app, "specrefs_sibling", None)
    if sib is None:
        return None
    import specrefs  # the sibling site is configured there
    names = specrefs.sibling_specs(app, area)
    link = nodes.reference("", sib.title, internal=False,
                           refuri=specrefs.sibling_uri(app, docname, sib.index))
    p = nodes.paragraph(classes=["spec-index-sibling"])
    p += nodes.strong(sib.label, sib.label)
    p += nodes.Text(" (")
    p += link
    p += nodes.Text(")" + (" in this area: " if area else ": "))
    if not names:
        p += nodes.Text("none yet.")
    for i, name in enumerate(names):
        p += nodes.Text(", " if i else "")
        p += nodes.literal(name + ".md", name + ".md")
    if names:
        p += nodes.Text(".")
    return p


def on_doctree_resolved(app, doctree, docname):
    env = app.env
    for node in list(doctree.findall(spec_index)):
        rows = []
        area = node.get("area")
        for d in _spec_docs(env, area):
            m = _meta(env, d)
            row = ((_file_literal(d),), str(m.get("topic", "")), _status_text(m))
            rows.append(row if area else (AREAS.get(m.get("area"), "?"),) + row)
        if area:
            table = _table(["Document", "Topic", "Status"], rows, [22, 45, 33])
        else:
            table = _table(["Area", "Document", "Topic", "Status"], rows, [16, 20, 38, 26])
        pointer = _sibling_pointer(app, docname, area)
        node.replace_self([table, pointer] if pointer is not None else table)

    for node in list(doctree.findall(spec_shipped)):
        shipped = [(m["shipped"], d, m) for d in _spec_docs(env)
                   if (m := _meta(env, d)).get("shipped")]
        shipped.sort(key=lambda t: t[0], reverse=True)
        items = nodes.bullet_list(classes=["spec-shipped"])
        for date, d, m in shipped[: node["limit"]]:
            item = nodes.list_item()
            item += _para(nodes.strong(date, date), " ", _file_literal(d), " — ", _status_text(m))
            items += item
        node.replace_self(items if shipped else _para("Nothing shipped yet."))


def setup(app):
    app.add_node(spec_index)
    app.add_node(spec_shipped)
    app.add_directive("spec-index", SpecIndexDirective)
    app.add_directive("spec-recently-shipped", SpecShippedDirective)
    app.connect("doctree-read", on_doctree_read)
    app.connect("env-check-consistency", on_consistency)
    # Before specrefs (priority 500), so generated cells get linked too.
    app.connect("doctree-resolved", on_doctree_resolved, priority=400)
    return {"version": "1.0", "parallel_read_safe": True, "parallel_write_safe": True}
