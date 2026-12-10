# cyrodracs_docs

Documentation and development specifications for cyrodracs, built with
Sphinx + MyST (Markdown) + Furo. Local only — nothing is published.

## Usage

```bash
./build.sh setup   # once: .venv, pinned requirements, PlantUML jar (checksum-verified)
./build.sh build   # strict HTML build -> docs/_build/html/index.html
./build.sh serve   # live reload on http://127.0.0.1:8000
./build.sh check   # consistency checks (planned)
./build.sh clean
```

Needs Python 3.10+, Java (PlantUML) and Graphviz `dot`.

## Layout

| Path | Content |
|---|---|
| `docs/specs/` | Development specifications (moved from the backend repo with their git history) |
| `docs/diagrams/` | PlantUML sources; `style.iuml` is the shared style (white background for dark mode) |
| `docs/conf.py` | Sphinx configuration |
| `history/backend-commit-map.txt` | Old backend commit hash → new commit hash in this repo, for the imported spec history |

Spec file names and section IDs (`gridElement.md` G7.8, `columnFilters.md` CF3.4.3, …)
are cited in code comments and must never change.
