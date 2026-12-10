"""Read the YAML front matter of a Markdown file directly from the source.

MyST stores nested front matter values as strings in Sphinx's metadata, so
extensions and tools/ read the file themselves through this one function.
"""
from __future__ import annotations

from pathlib import Path

import yaml


def read(path: Path) -> dict:
    """Front matter as a dict ({} if the file has none)."""
    text = Path(path).read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---", 4)
    if end < 0:
        return {}
    data = yaml.safe_load(text[4:end]) or {}
    return data if isinstance(data, dict) else {}
