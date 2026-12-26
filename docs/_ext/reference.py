"""Sphinx extension: reference tables generated from the cyrodracs sources.

Directives:

``{enum-table} FilterOperator``   values of a Java enum + explanations
``{entity-type-table}``           the application's entity types (@Entity classes of the model package)
``{config-tree}``                 config types and fields from AppConfigTypeSeeder
``{graphql-schema}``              the GraphQL API from the committed SDL snapshot

Values always come from the code (codefacts.py). Explanations come from
docs/reference/descriptions.yaml; an explanation for a value that no longer
exists is a build warning (fails with -W). Missing explanations show as "—"
and are counted by `build.sh check`.
"""
from __future__ import annotations

from pathlib import Path

import yaml
from docutils import nodes
from sphinx.util import logging
from sphinx.util.docutils import SphinxDirective

import codefacts
import notation

logger = logging.getLogger(__name__)
DESCRIPTIONS = "reference/descriptions.yaml"


def _workspace(env) -> Path:
    return Path(env.config.cyrodracs_workspace)


def _descriptions(env) -> dict:
    path = Path(env.srcdir) / DESCRIPTIONS
    env.note_dependency(str(path))
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}


def _rich(text: str) -> list[nodes.Node]:
    """Text with `code` spans as inline literals."""
    import re
    parts = re.split(r"`([^`]+)`", text or "—")
    return [nodes.literal(p, p) if i % 2 else nodes.Text(p) for i, p in enumerate(parts) if p]


def _table(header: list[str], rows: list[list], widths: list[int]) -> nodes.table:
    table = nodes.table(classes=["reference-table"])
    tgroup = nodes.tgroup(cols=len(header))
    table += tgroup
    for w in widths:
        tgroup += nodes.colspec(colwidth=w)
    thead = nodes.thead()
    tgroup += thead
    row = nodes.row()
    for h in header:
        row += nodes.entry("", nodes.paragraph(text=h))
    thead += row
    tbody = nodes.tbody()
    tgroup += tbody
    for cells in rows:
        row = nodes.row()
        for cell in cells:
            para = nodes.paragraph()
            para.extend(cell if isinstance(cell, list) else [cell])
            row += nodes.entry("", para)
        tbody += row
    return table


def _code(text: str) -> nodes.literal:
    return nodes.literal(text, text)


class EnumTable(SphinxDirective):
    required_arguments = 1

    def run(self):
        name = self.arguments[0]
        rel = codefacts.enum_path(name)
        self.env.note_dependency(str(_workspace(self.env) / rel))
        values = codefacts.java_enum_constants(codefacts.read(_workspace(self.env), rel))
        expl = (_descriptions(self.env).get("enums") or {}).get(name) or {}
        for stale in sorted(set(expl) - set(values)):
            logger.warning(f"{DESCRIPTIONS}: enums.{name}.{stale} — no such value in {name}",
                           location=self.get_location(), type="reference")
        source = nodes.paragraph()
        source += nodes.Text("Values from ")
        source += _code(f"{name}.java")
        source += nodes.Text(f" ({len(values)}).")
        if name == "DataFormElementType":
            widgets = codefacts.dart_element_widgets("\n".join(
                codefacts.read(_workspace(self.env), f) for f in codefacts.FRONTEND_ELEMENT_WIDGET_SOURCES))
            rows = [[_code(v), _rich(expl.get(v)),
                     _code(widgets[codefacts.to_camel(v)]) if codefacts.to_camel(v) in widgets
                     else nodes.strong(text="not rendered")] for v in values]
            return [source, _table(["Value", "Meaning", "Flutter widget"], rows, [30, 50, 20])]
        rows = [[_code(v), _rich(expl.get(v))] for v in values]
        return [source, _table(["Value", "Meaning"], rows, [35, 65])]


class EntityTypeTable(SphinxDirective):
    def run(self):
        ws = _workspace(self.env)
        examples = notation.page_examples(self.env)
        self.env.note_dependency(str(ws / (codefacts.DEMO_PROPERTIES if examples == "demo"
                                           else codefacts.APP_PROPERTIES)))
        package, types = codefacts.entity_types(ws, examples)
        source = nodes.paragraph()
        source += nodes.Text("The ")
        source += _code("@Entity")
        source += nodes.Text(" classes in ")
        source += _code(package)
        source += nodes.Text(" (setting ")
        source += _code("cyrodracs.app.model-package")
        source += nodes.Text(f"), {len(types)}, with the name the configuration stores.")
        rows = [[_code(name), _code(cls)] for name, cls in types]
        return [source, _table(["Entity type", "Class"], rows, [45, 55])]


class ConfigTree(SphinxDirective):
    def run(self):
        ws = _workspace(self.env)
        self.env.note_dependency(str(ws / codefacts.SEEDER))
        types = codefacts.seeder_types(codefacts.read(ws, codefacts.SEEDER))
        expl = _descriptions(self.env).get("config") or {}
        children: dict[str, list[codefacts.ConfigType]] = {}
        for t in types:
            if t.parent:
                children.setdefault(t.parent, []).append(t)
        known = {f"{t.parent}.{t.field}" for t in types if t.parent}
        for stale in sorted(set(expl) - known):
            logger.warning(f"{DESCRIPTIONS}: config.{stale} — no such field in the seeder",
                           location=self.get_location(), type="reference")
        out = []
        for t in types:  # seeder order = tree order
            if t.code not in children:
                continue
            out.append(nodes.rubric(text=t.code, ids=[f"config-{t.code}"]))
            intro = nodes.paragraph()
            if t.parent:
                parent = next(p for p in types if p.code == t.parent)
                intro += nodes.Text("Child of ")
                intro += nodes.reference("", parent.code, refid=f"config-{parent.code}")
                intro += nodes.Text(" (field ")
                intro += _code(t.field)
                intro += nodes.Text(", a list)." if t.collection else ").")
            else:
                intro += nodes.Text("Root of the configuration tree.")
            out.append(intro)
            rows = []
            for c in children[t.code]:
                if c.code in children:
                    kind = [nodes.Text("list of " if c.collection else ""),
                            nodes.reference("", c.code, refid=f"config-{c.code}")]
                elif c.is_enum and c.java_type == "java.lang.String":
                    kind = [nodes.Text("an "), nodes.reference("", "entity type", refid="entity-types")]
                elif c.is_enum:
                    enum = c.java_type.rsplit(".", 1)[-1]
                    kind = [nodes.Text("one of "), _code(enum)]
                else:
                    kind = [nodes.Text("list of text" if c.collection else
                                       c.java_type.rsplit(".", 1)[-1].replace("String", "text"))]
                rows.append([_code(c.field), kind, _rich(expl.get(f"{t.code}.{c.field}"))])
            out.append(_table(["Field", "Kind", "Meaning"], rows, [25, 25, 50]))
        return out


class GraphqlSchema(SphinxDirective):
    def run(self):
        path = _workspace(self.env) / codefacts.SCHEMA_SNAPSHOT
        self.env.note_dependency(str(path))
        if not path.is_file():
            logger.warning(f"GraphQL snapshot {path} missing; run `build.sh schema`",
                           location=self.get_location(), type="reference")
            return []
        blocks = codefacts.sdl_blocks(path.read_text(encoding="utf-8"))
        order = {"Query": 0, "Mutation": 1}
        blocks.sort(key=lambda b: (order.get(b[1], 2), {"type": 0, "input": 1, "enum": 2}.get(b[0], 3), b[1]))
        out = []
        for kind, name, text in blocks:
            out.append(nodes.rubric(text=f"{kind} {name}", ids=[f"gql-{name}"]))
            block = nodes.literal_block(text, text)
            block["language"] = "graphql"
            out.append(block)
        return out


def setup(app):
    app.add_config_value("cyrodracs_workspace", "", "env")
    app.add_directive("enum-table", EnumTable)
    app.add_directive("entity-type-table", EntityTypeTable)
    app.add_directive("config-tree", ConfigTree)
    app.add_directive("graphql-schema", GraphqlSchema)
    return {"version": "1.0", "parallel_read_safe": True, "parallel_write_safe": True}
