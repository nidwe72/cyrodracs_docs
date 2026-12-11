"""Read facts straight from the cyrodracs sources (no JVM, no running backend).

Used by the ``reference`` Sphinx extension and by tools/check_drift.py, so the
reference pages and the checks read the code the same way.
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

BACKEND_JAVA = "cyrodracs/src/main/java"
APPCONFIG_PKG = BACKEND_JAVA + "/sciens/cyrodracs/appconfig"
SEEDER = APPCONFIG_PKG + "/service/AppConfigTypeSeeder.java"
FRONTEND_ELEMENT_RENDERER = "cyrodracs_frontend/lib/basic/form_renderer_view.dart"
SCHEMA_SNAPSHOT = "cyrodracs_docs/docs/reference/_generated/schema.graphqls"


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


def read(workspace: Path, rel: str) -> str:
    return (workspace / rel).read_text(encoding="utf-8")
