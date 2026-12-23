"""Sphinx extension: ``{config-map}`` — a diagram of the real configuration.

Reads the configuration rows from the application database (read-only; on a
page with ``examples: demo`` in its front matter the demo's configuration,
see notation.page_db) and
draws which element refers to which: view nodes, entity providers, entity
renderers, data forms and expressions, with labelled arrows. Generated at
every build, so it always shows the current example configuration.

    ```{config-map}
    :focus: ViewNode:Nikon      # optional: start here (Kind:code, comma-separated)
    :depth: 1                   # optional: how many arrows to follow from the focus
    :caption: …
    :alt: …
    ```

Elements listed in the config value ``cyrodracs_leftover_config`` (the old test forms,
not part of the example application) are left out.
"""
from __future__ import annotations

import re
import sqlite3
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

from docutils import nodes
from docutils.parsers.rst import directives
from docutils.statemachine import StringList
from sphinx.util import logging

import codefacts
import notation
from sphinxcontrib.plantuml import UmlDirective

logger = logging.getLogger(__name__)

KINDS = {  # top-level type code -> (stereotype, heading word)
    "ViewNode": ("view", "View"),
    "EntityProvider": ("provider", "Provider"),
    "EntityRenderer": ("renderer", "Renderer"),
    "DataForm": ("form", "Form"),
    "Expression": ("expression", "Expression"),
}

# Reference field type -> (target kind, arrow label; {via} = the element/column it sits on)
REFS = {
    "ViewNodeProviderRef": ("EntityProvider", "shows rows of"),
    "ViewNodeDataFormRef": ("DataForm", "edit opens"),
    "TableColumnRendererRef": ("EntityRenderer", "column {via}\\nformatted by"),
    "GridTableColumnRendererRef": ("EntityRenderer", "grid column {via}\\nformatted by"),
    "EntityProviderRef": ("EntityProvider", "{via}:\\n{choices}"),
    "EntityRendererRef": ("EntityRenderer", "{via}:\\nformatted by"),
    "GridDataFormRef": ("DataForm", "{via}:\\nrows open in"),
    "VisibilityExpressionRef": ("Expression", "{via}:\\nvisible if"),
    "FilterInjectableRef": ("Expression", "filter computed by"),
    "FilterExpressionRef": ("Expression", "filter value from"),
}
ENTITY_TYPE_FIELDS = {"EntityProviderEntityType", "DataFormEntityType", "EntityRendererEntityType"}


@dataclass
class Row:
    id: int
    code: str
    value: str | None
    parent: int | None
    type: str
    children: list["Row"] = field(default_factory=list)

    @property
    def text(self) -> str:
        return self.value if self.value is not None else self.code

    def child(self, type_code: str) -> "Row | None":
        # Last row wins, like AppConfigTreeBuilder (duplicates can exist).
        found = [c for c in self.children if c.type == type_code]
        return found[-1] if found else None


@dataclass
class Element:
    kind: str
    code: str
    body: list[str]
    refs: list[tuple[str, str, str]]  # (target kind, target code, label)
    entity: str | None = None  # entity type, used to group the overview into areas

    @property
    def key(self) -> str:
        return f"{self.kind}:{self.code}"


def load(db: Path) -> list[Element]:
    con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    rows = {r[0]: Row(*r) for r in con.execute(
        "SELECT o.id, o.code, o.enum_value, o.parent_object_id, t.code "
        "FROM app_config_object o JOIN app_config_type t ON t.id = o.type_id ORDER BY o.id")}
    con.close()
    roots = []
    for r in rows.values():
        if r.parent is None:
            roots.append(r)
        elif r.parent in rows:
            rows[r.parent].children.append(r)
    elements = []

    def add(node: Row):
        elements.append(_element(node))
        # views inside a GROUP are elements of their own, like the views under the root
        for c in node.children:
            if node.type == "ViewNode" and c.type == "ViewNode":
                add(c)

    for root in roots:
        for top in root.children:
            if top.type in KINDS:
                add(top)
    return elements


def _filter_text(node: Row) -> str:
    kind = (node.child("FilterNodeType") or Row(0, "", "COMPARISON", None, "")).text
    if kind in ("AND_GROUP", "OR_GROUP"):
        parts = [_filter_text(c) for c in node.children if c.type == "FilterNode"]
        return f" {kind.split('_')[0]} ".join(parts)
    fld = node.child("FilterField")
    op = node.child("FilterOperator")
    val = node.child("FilterValue")
    if node.child("FilterExpressionRef") is not None and val is None:
        return f"{fld.text if fld else '?'} {op.text if op else '?'} (expression)"
    return f"{fld.text if fld else '?'} {op.text if op else '?'} {val.text if val else ''}".strip()


def _element(top: Row) -> Element:
    body, refs = [], []
    if top.type == "ViewNode":
        for t, label in (("ViewNodeType", "type"), ("ViewNodeLabel", "label")):
            c = top.child(t)
            if c:
                body.append(f"{label} = {c.text}")
        cols = [c.code for c in top.children if c.type == "TableColumn"]
        if cols:
            body.append("tableColumns = {" + ", ".join(cols) + "}")
        kids = [c.code for c in top.children if c.type == "ViewNode"]
        if kids:
            body.append("children = {" + ", ".join(kids) + "}")
    for t in ENTITY_TYPE_FIELDS:
        c = top.child(t)
        if c:  # the Java field: DataForm.entity, EntityProvider/EntityRenderer.entityType
            body.insert(0, f"{'entity' if top.type == 'DataForm' else 'entityType'} = {c.text}")
    if top.type == "EntityProvider":
        f = top.child("FilterNode")
        if f:
            body.append("filter = " + _filter_text(f))
    if top.type == "EntityRenderer":
        tpl = top.child("EntityRendererTemplate")
        if tpl:
            text = tpl.text if len(tpl.text) <= 28 else tpl.text[:26] + "…"
            body.append("template = " + text)
    if top.type == "DataForm":
        for el in (c for c in top.children if c.type == "DataFormElement"):
            et = el.child("DataFormElementType")
            body.append(f"{el.code} : {et.text if et else '?'}")
    if top.type == "Expression":
        for t, label in (("ExpressionType", "type"), ("InjectableBaseClass", "baseClass")):
            c = top.child(t)
            if c:
                body.append(f"{label} = {c.text}")

    def walk(node: Row, via: str, el_type: str):
        for c in node.children:
            if c.type == "ViewNode":  # a child view is its own element (GROUP)
                continue
            v, et = via, el_type
            if c.type in ("DataFormElement", "TableColumn", "GridTableColumn"):
                hdr = c.child("TableColumnHeader") or c.child("GridTableColumnHeader")
                v = hdr.text if hdr and c.type != "DataFormElement" else c.code
                t = c.child("DataFormElementType")
                et = t.text if t else et
            if c.type in REFS:
                kind, label = REFS[c.type]
                choices = "rows from" if el_type == "GRID" else "choices from"
                refs.append((kind, c.text, label.format(via=v, choices=choices)))
            walk(c, v, et)

    walk(top, top.code, "")
    ent = next((top.child(t).text for t in ENTITY_TYPE_FIELDS if top.child(t)), None)
    return Element(top.type, top.code, body, refs, ent)


def select(elements: list[Element], focus: list[str], depth: int, exclude: set[str]) -> list[Element]:
    by_key = {e.key: e for e in elements if e.key not in exclude}
    if not focus:
        return list(by_key.values())
    keep = set(k for k in focus if k in by_key)
    frontier = set(keep)
    for _ in range(depth):
        nxt = set()
        for k in frontier:
            nxt |= {f"{kind}:{code}" for kind, code, _ in by_key[k].refs}
        nxt &= set(by_key)
        frontier = nxt - keep
        keep |= nxt
    return [e for e in by_key.values() if e.key in keep]


CFG, FRAMEWORK, APPLICATION = "#1A7F37", "#0550AE", "#B35900"
LITERAL_BACK = "#DDE2E7"   # fixed values (enum constants), as in the text
UI_FIELDS = ("label",)            # values shown as screen text
SET_FIELDS = ("tableColumns", "children")  # a set of sub-elements, written {code, code}
FREE_FIELDS = ("template",)       # free text typed by the administrator
_CONDITION = re.compile(r"(\S+) ([A-Z_]+) (.*?)(?= (?:AND|OR) |$)")


def filter_parts(text: str) -> list[tuple[str, str]]:
    """'producer.name EQUALS Nikon' -> [('attr', 'producer.name'), ('code', 'EQUALS'), ('val', 'Nikon')];
    groups joined by AND/OR keep the joining word as a fixed value."""
    parts, pos = [], 0
    for m in _CONDITION.finditer(text):
        between = text[pos:m.start()].strip()
        if between:
            parts.append(("code", between))
        parts += [("attr", m.group(1)), ("code", m.group(2))]
        if m.group(3):
            parts.append(("val", m.group(3)))
        pos = m.end()
    return parts or [("val", text)]


def value_parts(key: str, value: str, element: bool = False) -> list[tuple[str, str]]:
    """How a detail value is written, as (kind, text) parts. Kinds: attr (an attribute of an
    entity class), code (fixed value), val (free value, in quotes), ui (screen text).
    Shared by the diagrams here and the tooltips in notation.py."""
    if element:          # a form element: 'name : INPUT_STRING', the element type is fixed
        return [("code", value)]
    if key == "filter":
        return filter_parts(value)
    if key in UI_FIELDS:
        return [("ui", value)]
    if key in SET_FIELDS:
        codes = [c.strip() for c in value.strip("{}").split(",")]
        parts = [("text", "{")]
        for i, c in enumerate(codes):
            parts += ([("text", ", ")] if i else []) + [("cfg", c)]
        return parts + [("text", "}")]
    if key in FREE_FIELDS:
        return [("val", value)]
    return [("code", value)]


def join_parts(parts: list[tuple[str, str]], render) -> str:
    """Render (kind, text) parts; a space between two styled parts, none next to 'text'
    parts (which carry their own spacing, like ', ')."""
    out = ""
    for i, (k, t) in enumerate(parts):
        if i and k != "text" and parts[i - 1][0] != "text":
            out += " "
        out += render(k, t)
    return out


def unknown_fields(elements: list[Element], workspace: Path) -> list[str]:
    """Keys shown in the boxes that are not fields of the element's class in
    the framework's appconfig package (codefacts.APPCONFIG_PKG; form element codes excepted)."""
    out = []
    base = workspace / codefacts.APPCONFIG_PKG
    for e in elements:
        src = base / f"{e.kind}.java"
        fields = set(re.findall(r"private\s+[\w<>, ]+?\s+(\w+)\s*[;=]", src.read_text(encoding="utf-8"))) if src.exists() else set()
        for line in e.body:
            if " = " in line:
                key = line.split(" = ", 1)[0]
                if key not in fields:
                    out.append(f"{e.kind}.{key}")
    return sorted(set(out))


def _puml(kind: str, text: str) -> str:
    text = text.replace("_", "~_")  # '_' gets lost on a background
    if kind == "attr":
        return f"<color:{APPLICATION}><font:monospaced>{text}</font></color>"
    if kind == "code":
        return f"<back:{LITERAL_BACK}><font:monospaced>{text}</font></back>"
    if kind == "val":
        return f"<font:monospaced>'{text}'</font>"
    if kind == "cfg":
        return f"<color:{CFG}><font:monospaced>{text}</font></color>"
    if kind == "field":
        return f"<color:{FRAMEWORK}><font:monospaced>{text}</font></color>"
    if kind == "text":
        return text
    return f"<font:monospaced>{text}</font>"  # ui


def _styled(line: str) -> str:
    """A body line, styled like the text (docs/concepts/notation.md)."""
    for sep in (" = ", " : "):
        if sep in line:
            key, value = line.split(sep, 1)
            element = sep == " : "  # a form element: its code (green), then its element type
            shown = _puml("cfg" if element else "field", key)  # else: a field of the class (blue)
            return f"{shown}{sep}" + join_parts(value_parts(key, value, element), _puml)
    return line


AREAS = {  # entity type -> area title in the overview
    "CAMERA": "Cameras",
    "CAMERA_PRODUCER": "Producers",
    "CAMERA_LENS_MOUNT": "Lens mounts",
    "CAMERA_LENS_MOUNT_2_CAMERA_PRODUCER": "Lens mount assignments",
}


def _areas(elements: list[Element]) -> dict[str, str]:
    """Element key -> area. Views take their provider's entity type, expressions
    the area of the first element that refers to them."""
    by_key = {e.key: e for e in elements}
    area = {}
    for e in elements:
        ent = e.entity
        if e.kind == "ViewNode":
            prov = next((f"{k}:{c}" for k, c, l in e.refs if l == "shows rows of"), None)
            ent = by_key[prov].entity if prov in by_key else None
        if ent:
            area[e.key] = AREAS.get(ent, ent)
    for e in elements:
        for kind, code, _ in e.refs:
            t = f"{kind}:{code}"
            if t in by_key and t not in area and e.key in area:
                area[t] = area[e.key]
    return area


def plantuml(elements: list[Element], style: Path, direction: str = "", overview: bool = False) -> list[str]:
    alias = {e.key: f"{KINDS[e.kind][0]}_{e.code}".replace("-", "_") for e in elements}
    out = ["@startuml", f"!include {style}", "set separator none", "hide circle",
           # Neutral boxes; the colours are in the names, as in the text
           # (docs/_static/notation.css): code green, type (a framework class) blue.
           "skinparam ObjectBorderColor #8C959F",
           "skinparam ObjectBackgroundColor #F6F8FA",
           "skinparam PackageBorderColor #8C959F",
           "skinparam PackageFontStyle plain",
           "hide stereotype"] + ([direction] if direction else [])
    if overview:
        out.append("hide empty members")

    def box(e: Element) -> list[str]:
        stereo, _ = KINDS[e.kind]
        # UML instance notation, underlined: code (green) : Type (blue)
        title = f"__<color:{CFG}>{e.code}</color><color:#6E7781> : </color><color:{FRAMEWORK}>{e.kind}</color>__"
        lines = [f'object "{title}" as {alias[e.key]} <<{stereo}>>' + (" {" if not overview else "")]
        if not overview:
            lines += [f"  {_styled(line)}" for line in e.body] + ["}"]
        return lines

    if overview:
        area = _areas(elements)
        for name in list(AREAS.values()) + sorted(set(area.values()) - set(AREAS.values())):
            members = [e for e in elements if area.get(e.key) == name]
            if members:
                out.append(f'package "{name}" {{')
                for e in members:
                    out += ["  " + l for l in box(e)]
                out.append("}")
        for e in elements:
            if e.key not in area:
                out += box(e)
    else:
        for e in elements:
            out += box(e)
    seen = set()
    for e in elements:
        for kind, code, label in e.refs:
            target = f"{kind}:{code}"
            sig = (e.key, target) if overview else (e.key, target, label)
            if target in alias and sig not in seen:
                seen.add(sig)
                text = "" if overview else f' : "{label}"'
                out.append(f"{alias[e.key]} --> {alias[target]}{text}")
    out.append("@enduml")
    return out


class ConfigMap(UmlDirective):
    has_content = False
    optional_arguments = 0
    option_spec = dict(UmlDirective.option_spec, focus=directives.unchanged,
                       depth=directives.nonnegative_int, overview=directives.flag,
                       **{"per-view": directives.flag})

    def run(self):
        env = self.state.document.settings.env
        db = notation.page_db(env, self.lineno)
        env.note_dependency(str(db))
        focus = [f.strip() for f in self.options.pop("focus", "").split(",") if f.strip()]
        depth = self.options.pop("depth", 1)
        overview = "overview" in self.options
        per_view = "per-view" in self.options
        self.options.pop("overview", None)
        self.options.pop("per-view", None)
        elements = load(db)
        for f in unknown_fields(elements, Path(env.config.cyrodracs_workspace)):
            logger.warning(f"config-map: {f} is not a field of the class", location=(env.docname, self.lineno))
        known = {e.key for e in elements}
        for f in focus:
            if f not in known:
                logger.warning(f"config-map: no element {f!r} in {db.name}", location=(env.docname, self.lineno))
        exclude = set(env.config.cyrodracs_leftover_config)
        style = Path(env.srcdir) / "diagrams" / "style.iuml"
        self.arguments = []
        if per_view:
            out = []
            views = [e for e in elements if e.kind == "ViewNode" and e.key not in exclude
                     and "type = GROUP" not in e.body]  # a group is no list
            for v in views:
                label = next((b.split(" = ", 1)[1] for b in v.body if b.startswith("label = ")), v.code)
                self.options.pop("caption", None)
                self.options["alt"] = f"Configuration behind the list {label}"
                chosen = select(elements, [v.key], 1, exclude)
                self.content = StringList(plantuml(chosen, style))
                out.append(nodes.rubric(text=f"List “{label}”"))
                out += super().run()
            return out
        chosen = select(elements, focus, depth, exclude)
        direction = "left to right direction" if len(chosen) > 8 else ""
        self.content = StringList(plantuml(chosen, style, direction, overview))
        return super().run()


def setup(app):
    app.add_config_value("cyrodracs_config_db", "", "env")
    app.add_config_value("cyrodracs_leftover_config", [], "env")
    app.add_directive("config-map", ConfigMap)
    return {"version": "1.0", "parallel_read_safe": True, "parallel_write_safe": True}
