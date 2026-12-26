"""Read facts straight from the cyrodracs sources (no JVM, no running backend).

Used by the ``reference`` Sphinx extension and by tools/check_drift.py, so the
reference pages and the checks read the code the same way.
"""
from __future__ import annotations

import os
import re
from dataclasses import dataclass
from pathlib import Path

BACKEND_JAVA = "cyrodracs/framework/src/main/java"  # the framework's source root (module framework/ of the reactor, playground D2a)
APP_JAVA = "photracs/src/main/java"  # the application: the photracs repo (repo split phase E4)
# All backend source roots with the owner of their classes (separation phase
# S4c0): "framework", "application", or "by package" (application below
# notation.APP_PACKAGE, framework elsewhere; used while one root held both,
# until S4c1). Since S4c1 the framework and photracs have a root each; since
# E4 each in its own repo.
BACKEND_SOURCES: list[tuple[str, str]] = [(BACKEND_JAVA, "framework"), (APP_JAVA, "application")]
APPCONFIG_PKG = BACKEND_JAVA + "/sciens/cyrodracs/appconfig"
SEEDER = APPCONFIG_PKG + "/service/AppConfigTypeSeeder.java"
FRONTEND_ELEMENT_RENDERER = "cyrodracs_frontend/lib/basic/form_renderer_view.dart"
# The widget registry's built-ins (the display widgets, widgetLibrary.md
# WG12.2, phase WB8): their `DataFormElementType.x => Widget(` arms are here
FRONTEND_WIDGET_REGISTRY = "cyrodracs_frontend/lib/widgets/widget_registry.dart"
FRONTEND_ELEMENT_WIDGET_SOURCES = [FRONTEND_ELEMENT_RENDERER, FRONTEND_WIDGET_REGISTRY]
SCHEMA_SNAPSHOT = "cyrodracs_docs/docs/reference/_generated/schema.graphqls"
APP_PROPERTIES = "photracs/src/main/resources/application.properties"
# The framework's demo app (QB = A, Work phases DF4b/DF4c): pages with
# ``examples: demo`` in their front matter take their entity types from it.
DEMO_JAVA = "cyrodracs_demo/src/main/java"
DEMO_PROPERTIES = "cyrodracs_demo/src/main/resources/application.properties"


def find_workspace(start: Path) -> Path:
    """The workspace folder holding the repos side by side (docs/dev/howtos.md,
    "Find the workspace from a script or test"): $CYRODRACS_WORKSPACE if set,
    else the first folder at or above ``start`` that holds cyrodracs_db/."""
    env = os.environ.get("CYRODRACS_WORKSPACE")
    if env:
        return Path(env).resolve()
    start = start.resolve()
    for d in (start, *start.parents):
        if (d / "cyrodracs_db").is_dir():
            return d
    raise FileNotFoundError(f"workspace not found: no cyrodracs_db/ at or above {start} "
                            "(set CYRODRACS_WORKSPACE)")


def enum_path(name: str) -> str:
    return f"{APPCONFIG_PKG}/{name}.java"


def java_enum_constants(source: str) -> list[str]:
    """Constant names of the (single) enum in a Java source file, in order."""
    m = re.search(r"\benum\s+\w+\s*\{(.*?)(;|\}\s*$)", source, re.S)
    if not m:
        raise ValueError("no enum found")
    body = re.sub(r"//[^\n]*|/\*.*?\*/", "", m.group(1), flags=re.S)
    body = re.sub(r"\([^)]*\)", "", body)  # constructor args: FOO("x")
    return [c.strip() for c in body.split(",") if c.strip()]


def to_camel(screaming: str) -> str:
    """DATE_PICKER__YEAR_MONTH -> datePickerYearMonth (same rule as the frontend)."""
    parts = [p for p in screaming.lower().split("_") if p]
    return parts[0] + "".join(p.capitalize() for p in parts[1:])


def dart_element_widgets(source: str) -> dict[str, str]:
    """Flutter widget per DataFormElementType value: `DataFormElementType.x => Widget(`."""
    return dict(re.findall(r"DataFormElementType\.(\w+)\s*=>\s*([A-Z_]\w*)[<(]", source))


@dataclass
class ConfigType:
    code: str
    parent: str | None
    field: str | None
    collection: bool
    is_enum: bool
    java_type: str


_ENSURE = re.compile(
    r'(?:AppConfigTypeEntity\s+(\w+)\s*=\s*)?ensureType\(\s*"(\w+)"\s*,\s*(\w+)\s*,\s*'
    r'(?:"(\w+)"|null)\s*,\s*(true|false)\s*,\s*(true|false)\s*,\s*"([\w.$]+)"\s*\)'
)


def seeder_types(source: str) -> list[ConfigType]:
    """The config type tree as declared by AppConfigTypeSeeder.seedTypes()."""
    body = source[source.index("void seedTypes()"):]
    body = body[: body.index("private AppConfigTypeEntity ensureType")]
    var_to_code: dict[str, str] = {}
    types = []
    for var, code, parent_var, field, coll, enum, jtype in _ENSURE.findall(body):
        parent = None if parent_var == "null" else var_to_code.get(parent_var)
        if parent_var != "null" and parent is None:
            raise ValueError(f"seeder: unknown parent variable {parent_var} for {code}")
        if var:
            var_to_code[var] = code
        types.append(ConfigType(code, parent, field or None, coll == "true", enum == "true", jtype))
    calls = len(re.findall(r"\bensureType\(", body))
    if calls != len(types):
        raise ValueError(f"seeder: {calls} ensureType calls but {len(types)} parsed")
    return types


def sdl_blocks(sdl: str) -> list[tuple[str, str, str]]:
    """(kind, name, text) for every top-level definition in a GraphQL SDL file."""
    blocks = []
    for m in re.finditer(r"^(type|input|enum|scalar|extend type|interface|union)\s+(\w+)[^\n]*?(\{.*?^\}|$)",
                         sdl, re.M | re.S):
        blocks.append((m.group(1), m.group(2), m.group(0).strip()))
    return blocks


def model_package(properties: str) -> str:
    """The setting cyrodracs.app.model-package of an application.properties text."""
    m = re.search(r"^\s*cyrodracs\.app\.model-package\s*=\s*(\S+)", properties, re.M)
    if not m:
        raise ValueError("no cyrodracs.app.model-package setting")
    return m.group(1)


def entity_type_name(simple_class_name: str) -> str:
    """Same rule as EntityTypeRegistry.nameFor: CameraLensMount2CameraProducer ->
    CAMERA_LENS_MOUNT_2_CAMERA_PRODUCER."""
    out = []
    for i, c in enumerate(simple_class_name):
        if i > 0:
            p = simple_class_name[i - 1]
            if (c.isupper() and (p.islower() or p.isdigit())) or (c.isdigit() and p.isalpha()):
                out.append("_")
        out.append(c.upper())
    return "".join(out)


def entity_types(workspace: Path, examples: str | None = None) -> tuple[str, list[tuple[str, str]]]:
    """(model package, [(entity type name, class name)]) sorted by name: the
    @Entity classes in the model package and its sub-packages, as
    EntityTypeRegistry finds them at runtime in the JPA metamodel. With
    ``examples="demo"`` those of the demo app, else those of photracs."""
    demo = examples == "demo"
    package = model_package(read(workspace, DEMO_PROPERTIES if demo else APP_PROPERTIES))
    roots = [workspace / DEMO_JAVA] if demo else [workspace / root for root, _ in BACKEND_SOURCES]
    folders = [(r, r / package.replace(".", "/")) for r in roots if (r / package.replace(".", "/")).is_dir()]
    if not folders:
        raise ValueError(f"model package {package} not found in {', '.join(map(str, roots))}")
    found = []
    for root, folder in folders:
        for f in sorted(folder.rglob("*.java")):
            if re.search(r"^@Entity\b", f.read_text(encoding="utf-8"), re.M):
                rel = f.relative_to(root).with_suffix("")
                found.append((entity_type_name(f.stem), ".".join(rel.parts)))
    return package, sorted(found)


def read(workspace: Path, rel: str) -> str:
    return (workspace / rel).read_text(encoding="utf-8")
