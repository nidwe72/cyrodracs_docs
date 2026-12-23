"""Sphinx configuration for the cyrodracs documentation."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent / "_ext"))

project = "cyrodracs"
author = "cyrodracs"
language = "en"

extensions = [
    "myst_parser",
    "sphinxcontrib.plantuml",
    "specstatus",  # local: status front matter, generated index (docs/_ext/)
    "specrefs",  # local: spec ID anchors + auto-links (docs/_ext/)
    "guidemeta",  # local: covers/verified front matter of guide pages
    "reference",  # local: reference tables generated from the code
    "configmap",  # local: diagram of the real configuration (reads appConfig.db)
    "notation", "knownissue",  # local: typed names {cls} {cfg} {rec} {ui}
]

source_suffix = {".md": "markdown"}
root_doc = "index"
exclude_patterns = ["_build", "_ext", "diagrams/*.iuml"]

# --- MyST -------------------------------------------------------------------
myst_enable_extensions = [
    "colon_fence",
    "deflist",
    "attrs_inline",
]
# Slug anchors for h1–h4 so plain headings are linkable. ID anchors (CF3.4.3, G7.8)
# come from the local extension in P3.
myst_heading_anchors = 4

# --- Code highlighting -------------------------------------------------------
# Fences without a language render as plain text.
highlight_language = "text"

suppress_warnings = [
    # Some graphql/json fences hold sketches ("...", an HTTP line before JSON).
    # Pygments falls back to relaxed highlighting; the output is fine.
    "misc.highlighting_failure",
]

# --- PlantUML ----------------------------------------------------------------
plantuml = f"java -Djava.awt.headless=true -jar {ROOT / 'tools' / 'plantuml.jar'}"
plantuml_output_format = "svg_img"

# --- HTML / Furo -------------------------------------------------------------
html_theme = "furo"
html_title = "cyrodracs docs"
html_static_path = ["_static"]
html_js_files = ["diagram-zoom.js"]  # click a diagram to open it full size
html_css_files = ["diagram-zoom.css"]


def setup(app):
    # dataBinding.md uses ```mustache fences; Mustache is a subset of Handlebars.
    from pygments.lexers.templates import HandlebarsLexer
    app.add_lexer("mustache", HandlebarsLexer)
import codefacts  # noqa: E402  (docs/_ext, on the path above)

# Folder holding all repos: $CYRODRACS_WORKSPACE, else the first folder above
# this one holding cyrodracs_db/ (dev/howtos.md, "Find the workspace from a script or test").
cyrodracs_workspace = str(codefacts.find_workspace(Path(__file__).parent))
cyrodracs_config_db = str(Path(cyrodracs_workspace) / "cyrodracs_db" / "appConfig.db")  # read-only
# The demo's configuration, for guide pages with `examples: demo` in their front
# matter (QB = A, Work phase DF4b): notation.py builds it from the versioned dump
# into the doctree folder at each build (docs/_ext/notation.py, demo_config_db).
cyrodracs_demo_dump = str(Path(cyrodracs_workspace) / "cyrodracs_demo" / "db" / "demo.sql")
# Old test forms (testForm, testForm2) in the configuration that are not part of the camera
# application; called cyrodracs_demo_config before playground phase D10 (review5 N1: not the demo app).
cyrodracs_leftover_config = ["DataForm:testForm", "DataForm:testForm2"]

# The other docs site (repo split F2): the application's specs live in the
# sibling repo photracs_docs. References to them resolve with the same text and
# link to its built HTML (or to its serve URL under ./build.sh serve); the
# spec index ends with a pointer line to its specs. A missing sibling stops
# the build (docs/_ext/specrefs.py).
specrefs_sibling = {
    "name": "photracs_docs",
    "title": "photracs docs",
    "label": "Application specs",
    "root": str(Path(cyrodracs_workspace) / "photracs_docs"),
    "serve_url": "http://127.0.0.1:8001",  # photracs_docs/build.sh serve
    "index": "index.html",
}
