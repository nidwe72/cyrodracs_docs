"""Sphinx extension: typed names, so a reader sees what kind of thing a name is.

Roles (MyST: {cls}`EntityProvider`):

{cls}`EntityProvider`                 class or type in the code. Blue if framework,
                                      orange if application (by source root, BACKEND).
                                      Must exist in the backend or frontend sources.
{cfg}`nikonCameras <EntityProvider>`  configuration element (a stored row with a code)
                                      and its type. Must exist in appConfig.db, or, on a
                                      page with ``examples: demo`` in its front matter,
                                      in the demo's configuration (its dump demo.sql).
{attribute}`producer.name <Camera>`        an attribute (path) of a class: the class's colour,
                                      no background. The class must exist and its
                                      source must mention the first part of the path.
{val}`Nikon`                          a free value typed in by the administrator: 'Nikon'.
{rec}`Nikon <CameraProducer>`         a data record: one row of an entity class
                                      (plain text, dotted underline).
{ui}`Producer`                        text as it appears on the screen.
{codeval}`10 <cyrodracs_frontend/lib/app/app_view.dart _pageSize>`
                                      a value stated in the text that the code also
                                      sets: shown as written, a build warning if the
                                      code says something else (check, don't sync).

Every role renders a tooltip (title) naming the kind. Unknown classes or
configuration elements are build warnings, so names cannot silently go stale.
See docs/concepts/notation.md for the reader's side.
"""
from __future__ import annotations

import re
import sqlite3
from pathlib import Path

from docutils import nodes
from sphinx.util import logging

import codefacts

logger = logging.getLogger(__name__)

# Backend source roots (relative to the workspace) and the owner of their
# classes: "framework", "application", or "by package" = application below
# APP_PACKAGE, framework elsewhere (separation phase S4c0; the list lives in
# codefacts.BACKEND_SOURCES, shared with the reference pages). APP_PACKAGE is
# the application's namespace since S4b2: its boot class and its model package.
BACKEND = codefacts.BACKEND_SOURCES
APP_PACKAGE = "photracs/"
FRONTEND = "cyrodracs_frontend/lib"
# The framework's demo app (QB = A, Work phase DF4b): the framework guides take
# their examples from it. Its classes are application classes like photracs'
# (no class name occurs in both); its configuration is read from its dump.
# A guide page says which application its {cfg} names come from in its front
# matter: ``examples: demo``; without it, photracs' appConfig.db (concept pages).
DEMO_JAVA = "cyrodracs_demo/src/main/java"
EXAMPLES = ("demo",)
_TARGET = re.compile(r"^(.*?)\s*<([^<>]+)>$", re.S)


class typed(nodes.Inline, nodes.TextElement):
    """A typed name: rendered as <span class=… title=…>."""


def visit_typed_html(self, node):
    self.body.append(self.starttag(node, "span", "", CLASS=" ".join(node["kinds"] + ["cy-has-tip"]),
                                   **{"aria-label": node["tooltip"]}))
    if node.get("code"):
        self.body.append('<code class="docutils literal notranslate">')


def depart_typed_html(self, node):
    if node.get("code"):
        self.body.append("</code>")
    if node.get("suffix"):
        self.body.append('<span class="cy-type-sep"> : </span>')
        if node.get("suffix_tip"):
            owner = node["suffix_owner"]
            self.body.append(f'<span class="cy-cls cy-{owner} cy-type cy-has-tip" aria-label="Class in the code ({owner})">'
                             f'<code class="docutils literal notranslate">{self.encode(node["suffix"])}</code>'
                             f'<span class="cy-tip" hidden>{node["suffix_tip"]}</span></span>')
        else:
            self.body.append(f'<span class="cy-type">{self.encode(node["suffix"])}</span>')
    self.body.append(f'<span class="cy-tip" hidden>{node["tip"]}</span>')
    self.body.append("</span>")


def visit_typed_text(self, node):
    pass


def depart_typed_text(self, node):
    pass


_cache: dict = {}


def _class_index(ws: Path) -> dict[str, tuple[str, str]]:
    """Class name -> (owner 'framework' | 'application', where: Java package or Dart file)."""
    if "classes" not in _cache:
        found = {}
        for root, root_owner in [*BACKEND, (DEMO_JAVA, "application")]:
            if not (ws / root).is_dir():
                logger.warning(f"backend source root {ws / root} not found (wrong CYRODRACS_WORKSPACE?)",
                               type="notation")
                continue
            for f in sorted((ws / root).rglob("*.java")):
                rel = f.relative_to(ws / root).as_posix()
                owner = _owner(root_owner, rel)
                if f.stem in found and root == DEMO_JAVA:
                    logger.warning(f"class {f.stem} of the demo also exists in {found[f.stem][1]}: "
                                   "{cls} cannot tell them apart", type="notation")
                found[f.stem] = (owner, "Java · " + rel.rsplit("/", 1)[0].replace("/", "."))
                if root == DEMO_JAVA:
                    _cache.setdefault("demo_classes", set()).add(f.stem)
                _cache.setdefault("files", {})[f.stem] = f
        for f in (ws / FRONTEND).rglob("*.dart"):
            for m in re.finditer(r"^(?:(?:abstract|sealed|final|base|interface) )*(?:class|enum|mixin) ([A-Za-z_]\w*)",
                                 f.read_text(encoding="utf-8"), re.M):
                found.setdefault(m.group(1), ("framework", "Flutter · lib/" + f.relative_to(ws / FRONTEND).as_posix()))
                _cache.setdefault("files", {}).setdefault(m.group(1), f)
        _cache["classes"] = found
    return _cache["classes"]


def _owner(root_owner: str, rel: str) -> str:
    """'framework' | 'application' of a Java file at ``rel`` below a source root."""
    if root_owner == "by package":
        return "application" if rel.startswith(APP_PACKAGE) else "framework"
    if root_owner not in ("framework", "application"):
        raise ValueError(f"unknown owner {root_owner!r} in BACKEND")
    return root_owner


def _classes(ws: Path) -> dict[str, str]:
    return {k: v[0] for k, v in _class_index(ws).items()}


def _elements(db: Path) -> dict[str, list[str]]:
    """'Kind:code' -> detail lines of the top-level configuration elements."""
    key = ("elements", str(db))
    if key not in _cache:
        import configmap
        _cache[key] = {e.key: e.body for e in configmap.load(db)}
    return _cache[key]


def _config(db: Path) -> set[tuple[str, str]]:
    key = ("config", str(db))
    if key not in _cache:
        con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
        _cache[key] = set(con.execute(
            "SELECT o.code, t.code FROM app_config_object o JOIN app_config_type t ON t.id = o.type_id"))
        con.close()
    return _cache[key]


def demo_config_db(dump: Path, folder: Path) -> Path:
    """The demo's configuration as a SQLite file in ``folder``, made from its
    dump (cyrodracs_demo/db/demo.sql, the source of every demo database) and
    made again when the dump changed. Read-only afterwards."""
    import hashlib
    text = dump.read_text(encoding="utf-8")
    db = folder / "demo-config.db"
    stamp = folder / "demo-config.sha"
    sha = hashlib.sha256(text.encode("utf-8")).hexdigest()
    if not (db.is_file() and stamp.is_file() and stamp.read_text() == sha):
        folder.mkdir(parents=True, exist_ok=True)
        tmp = folder / "demo-config.db.tmp"
        tmp.unlink(missing_ok=True)
        con = sqlite3.connect(tmp)
        con.executescript(text)
        con.commit()
        con.close()
        tmp.replace(db)
        stamp.write_text(sha)
    return db


def page_examples(env) -> str | None:
    """The application a page takes its examples from: its front matter's
    ``examples`` (see EXAMPLES), or None for photracs."""
    import frontmatter
    key = ("examples", env.docname)
    if key not in _cache:
        examples = frontmatter.read(env.doc2path(env.docname)).get("examples")
        if examples is not None and examples not in EXAMPLES:
            logger.warning(f"front matter: examples: {examples!r} is unknown (allowed: {', '.join(EXAMPLES)})",
                           location=(env.docname, 1), type="notation")
        _cache[key] = examples
    return _cache[key]


def page_db(env, lineno) -> Path:
    """The configuration a page's {cfg} names and {config-map} pictures come
    from (see EXAMPLES)."""
    if page_examples(env) == "demo":
        if not env.config.cyrodracs_demo_config_db:
            logger.warning("examples: demo, but this site's conf.py names no cyrodracs_demo_dump",
                           location=(env.docname, lineno), type="notation")
        return Path(env.config.cyrodracs_demo_config_db)
    return Path(env.config.cyrodracs_config_db)


def _split(text: str) -> tuple[str, str | None]:
    m = _TARGET.match(text)
    return (m.group(1).strip(), m.group(2).strip()) if m else (text.strip(), None)


VALUE_KINDS = {"cfg", "framework", "application", "code", "ui", "rec", "text", "attr", "val", "parts", "field"}


def _value(v, kind: str) -> str:
    """One tooltip value, styled like the same kind of name in the text
    (kept in step with fmtValue() in _static/notation.js). Kind 'parts': v is a list
    of (kind, text) from configmap.value_parts()."""
    from html import escape
    if kind == "parts":
        import configmap
        return configmap.join_parts(v, lambda k, t: _value(t, k))
    if kind == "field":
        return f'<code class="cy-v-field">{escape(v)}</code>'
    if kind == "text":
        return escape(v)
    if kind == "cfg":
        code, _, typ = v.partition(" : ")
        out = f'<code class="cy-v-cfg">{escape(code)}</code>'
        if typ:
            out += f'<span class="cy-type-sep"> : </span><code class="cy-v-framework">{escape(typ)}</code>'
        return out
    if kind == "attr":   # attributes of entity classes: application colour
        return f'<code class="cy-v-attr">{escape(v)}</code>'
    if kind == "val":
        return f'<code class="cy-v-val">\'{escape(v)}\'</code>'
    if kind in ("framework", "application", "code"):
        return f'<code class="cy-v-{kind}">{escape(v)}</code>'
    if kind == "ui":
        return f'<code class="cy-v-ui">{escape(v)}</code>'
    return f'<span class="cy-v-{kind}">{escape(v)}</span>'  # rec, text


def _tip(kind_class: str, header: str, rows: list[tuple], note: str = "") -> str:
    """HTML of a formatted tooltip: coloured header, rows (key, value, kind), a note."""
    from html import escape
    parts = [f'<span class="cy-tip-head {kind_class}">{escape(header)}</span>']
    for k, v, kind in rows:
        assert kind in VALUE_KINDS, kind
        key = _value(k[1], k[0]) if isinstance(k, tuple) else escape(k)  # (kind, text): a styled key
        parts.append(f'<span class="cy-tip-row"><span class="cy-tip-key">{key}</span>'
                     f'<span class="cy-tip-val">{_value(v, kind)}</span></span>')
    if note:
        parts.append(f'<span class="cy-tip-note">{escape(note)}</span>')
    return "".join(parts)


def _detail_row(line: str) -> tuple:
    """A detail line of a configuration element ('entity = CAMERA', 'name : INPUT_STRING')."""
    import configmap
    if " = " in line:
        k, v = line.split(" = ", 1)
        return (("field", k), configmap.value_parts(k, v), "parts")
    if " : " in line:   # a form element: its code, then its element type
        k, v = line.split(" : ", 1)
        return (("cfg", k), configmap.value_parts(k, v, element=True), "parts")
    return ("element", line, "text")


def _env(inliner):
    return inliner.document.settings.env


def cls_role(name, rawtext, text, lineno, inliner, options=None, content=None):
    env = _env(inliner)
    index = _class_index(Path(env.config.cyrodracs_workspace))
    owner, where = index.get(text, (None, ""))
    if owner is None:
        logger.warning(f"{{cls}}`{text}`: no such class in the backend or frontend sources",
                       location=(env.docname, lineno), type="notation")
        owner = "framework"
    tooltip = f"Class in the code ({owner})"
    tip = _tip(f"cy-{owner}", f"Class · {owner}", [("name", text, owner), ("in", where, "text")],
               "Part of the framework, the same for every application." if owner == "framework"
               else "Part of the demo application." if text in _cache.get("demo_classes", ())
               else "Part of the camera application.")
    node = typed(rawtext, text, kinds=["cy-cls", f"cy-{owner}"], tooltip=tooltip, tip=tip, code=True)
    return [node], []


def cfg_role(name, rawtext, text, lineno, inliner, options=None, content=None):
    env = _env(inliner)
    code, type_code = _split(text)
    if type_code is None:
        logger.warning(f"{{cfg}}`{text}`: write it as `code <Type>`", location=(env.docname, lineno),
                       type="notation")
    db = page_db(env, lineno)
    if type_code is not None and (code, type_code) not in _config(db):
        logger.warning(f"{{cfg}}`{text}`: no {type_code} with code {code!r} in the configuration ({db.name})",
                       location=(env.docname, lineno), type="notation")
    tooltip = f"Configuration element of type {type_code}"
    details = _elements(db).get(f"{type_code}:{code}", [])
    rows = [("code", code, "cfg"), ("class", type_code or "?", "framework")]
    rows += [_detail_row(line) for line in details]
    tip = _tip("cy-config", "Configuration element", rows,
               "Stored in the database, changed in the config editor.")
    node = typed(rawtext, code, kinds=["cy-cfg"], tooltip=tooltip, tip=tip, code=True, suffix=type_code)
    owner, where = _class_index(Path(env.config.cyrodracs_workspace)).get(type_code or "", (None, ""))
    if owner:  # the type is a class: show it in the class style, with its own tooltip
        node["suffix_owner"] = owner
        node["suffix_tip"] = _tip(f"cy-{owner}", f"Class · {owner}", [("name", type_code, owner), ("in", where, "text")],
                                  "The type of the configuration element.")
    return [node], []


def rec_role(name, rawtext, text, lineno, inliner, options=None, content=None):
    label, entity = _split(text)
    tooltip = f"Data record of the entity class {entity}" if entity else "Data record"
    tip = _tip("cy-application", "Data record", [("record", label, "rec")] + ([("class", entity, "application")] if entity else []),
               "One row of application data, not configuration.")
    node = typed(rawtext, label, kinds=["cy-rec"], tooltip=tooltip, tip=tip)
    return [node], []


def attr_role(name, rawtext, text, lineno, inliner, options=None, content=None):
    env = _env(inliner)
    path, cls = _split(text)
    ws = Path(env.config.cyrodracs_workspace)
    owner, where = _class_index(ws).get(cls or "", (None, ""))
    if cls is None or owner is None:
        logger.warning(f"{{attribute}}`{text}`: write it as `path <Class>` with an existing class",
                       location=(env.docname, lineno), type="notation")
        owner = "framework"
    else:
        src = _cache["files"][cls].read_text(encoding="utf-8")
        first = path.split(".")[0]
        if not re.search(rf"\b{re.escape(first)}\b", src):
            logger.warning(f"{{attribute}}`{text}`: {first!r} does not occur in {cls}",
                           location=(env.docname, lineno), type="notation")
    tooltip = f"Attribute of the class {cls} ({owner})"
    tip = _tip(f"cy-{owner}", f"Attribute · {owner}", [("attribute", path, "attr" if owner == "application" else "framework"),
                                                       ("of class", cls or "?", owner)],
               "A field of the class; the dot follows a reference to the next class." if "." in path
               else "A field of the class.")
    node = typed(rawtext, path, kinds=["cy-attr", f"cy-{owner}"], tooltip=tooltip, tip=tip, code=True)
    return [node], []


def val_role(name, rawtext, text, lineno, inliner, options=None, content=None):
    tip = _tip("cy-ui-kind", "Free value", [("value", text, "val")], "Typed in by the administrator.")
    # The quotes come from CSS: as text, smartquotes would curl them.
    node = typed(rawtext, text, kinds=["cy-val"], tooltip="Free value typed in by the administrator",
                 tip=tip, code=True)
    return [node], []


def ui_role(name, rawtext, text, lineno, inliner, options=None, content=None):
    tip = _tip("cy-ui-kind", "Screen text", [], "Exactly as it appears in the application.")
    node = typed(rawtext, text, kinds=["cy-ui"], tooltip="Text as it appears on the screen", tip=tip)
    return [node], []


def codeval_role(name, rawtext, text, lineno, inliner, options=None, content=None):
    """The text states the value; the build only compares it with `NAME = value` in the file."""
    env = _env(inliner)
    value, target = _split(text)
    file, _, var = (target or "").partition(" ")
    path = Path(env.config.cyrodracs_workspace) / file
    found = None
    if path.is_file():
        m = re.search(rf"\b{re.escape(var)}\s*=\s*([^;\n]+?)\s*;", path.read_text(encoding="utf-8"))
        found = m.group(1).strip().strip("'\"") if m else None
    if found is None:
        logger.warning(f"{{codeval}}`{text}`: no `{var} = …` in {file}", location=(env.docname, lineno),
                       type="notation")
    elif found != value:
        logger.warning(f"{{codeval}}`{text}`: the text says {value!r}, the code says {found!r} "
                       f"({file}): docs out of date, or a bug?", location=(env.docname, lineno), type="notation")
    return [nodes.Text(value)], []


def _make_demo_db(app):
    """Only on a site whose conf.py names the dump (this one; photracs_docs does not)."""
    if app.config.cyrodracs_demo_dump:
        app.config.cyrodracs_demo_config_db = str(demo_config_db(Path(app.config.cyrodracs_demo_dump),
                                                                  Path(app.doctreedir)))


def setup(app):
    app.add_config_value("cyrodracs_demo_dump", "", "env")
    app.add_config_value("cyrodracs_demo_config_db", "", "env")
    app.connect("builder-inited", _make_demo_db)
    app.add_node(typed, html=(visit_typed_html, depart_typed_html),
                 latex=(visit_typed_text, depart_typed_text), text=(visit_typed_text, depart_typed_text))
    app.add_role("cls", cls_role)
    app.add_role("cfg", cfg_role)
    app.add_role("rec", rec_role)
    app.add_role("ui", ui_role)
    app.add_role("attribute", attr_role)  # not "attr": the Python domain owns that name
    app.add_role("val", val_role)
    app.add_role("codeval", codeval_role)
    app.add_css_file("notation.css")
    app.add_js_file("notation.js")
    return {"version": "1.0", "parallel_read_safe": True, "parallel_write_safe": True}
