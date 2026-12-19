# cyrodracs_docs

Documentation and development specifications for cyrodracs, built with
Sphinx + MyST (Markdown) + Furo. Local only — nothing is published.

## Usage

```bash
./build.sh setup   # once: .venv, pinned requirements, PlantUML jar (checksum-verified)
./build.sh build   # strict HTML build -> docs/_build/html/index.html
./build.sh serve   # live reload on http://127.0.0.1:8000
./build.sh check   # spec references in specs + code repos must resolve
./build.sh clean
```

Needs Python 3.10+, Java (PlantUML) and Graphviz `dot`.

## Layout

| Path | Content |
|---|---|
| `docs/intro/`, `docs/admin/`, `docs/dev/`, `docs/reference/` | Human-facing guides (see CLAUDE.md "Guides") |
| `docs/dev/architecture.md` | Architecture overview: domain model, AppConfig meta-model, storage model |
| `docs/specs/` | Development specifications (moved from the backend repo with their git history) |
| `docs/diagrams/` | PlantUML sources; `style.iuml` is the shared style (white background for dark mode) |
| `docs/conf.py` | Sphinx configuration |
| `docs/_static/` | Click-to-enlarge for diagrams |
| `docs/_ext/` | Local Sphinx extensions `specrefs` (IDs, links), `specstatus` (spec front matter, generated index), `guidemeta` (guide front matter) + shared `specids.py`, `frontmatter.py` |
| `tools/check_refs.py` | `./build.sh check` |
| `history/backend-commit-map.txt` | Old backend commit hash → new commit hash in this repo, for the imported spec history |

## Spec status

Each spec has front matter with `status` (one of `planned`, `in-progress`,
`partial`, `done`, `future`), `topic`, and optionally `status_note` and
`shipped` (YYYY-MM-DD). The index table and the "Recently shipped" list in
`specifications.md` are generated from it; the build fails on a missing or
invalid field. Per-section status markers may come later.

## Spec IDs

Spec file names and section IDs (`gridElement.md` G7.8, `columnFilters.md` CF3.4.3, …)
are cited in code comments and **must never change**.

- A heading defines an ID when its text starts with one, optionally after `Task`:
  `### CF3.4.3 Picker …`, `## Task G5 — EditorStack`. The page anchor is the ID itself:
  `specs/columnFilters.html#CF3.4.3`.
- Each prefix belongs to one spec: C components, CF columnFilters, D domainEntities,
  E expressions, ED editability, F filteredEntitySelect, G gridElement, S frontendStyling,
  L lenses, T testing, U entityTableUnification, V viewIntegration, VE valueExpression, VR validity. A new spec picks a free
  prefix.
- Not definitions: ranges (`Task G5–G8 Dependency Order`) and headings that repeat the
  ID of the heading they are nested in (`### E8 Implementation Status` under `## Task E8`).
- References are linked automatically: `` `gridElement.md` G7.8 ``, `gridElement.md G7.8`,
  `domainEntities.md Task D4`, or a bare `CF3.4.3` (bare IDs need a dot).
- The build fails on a reference to a missing spec or section; `./build.sh check` does
  the same for the specs and the code repos (`cyrodracs/src`, `cyrodracs/tools`,
  `photracs/src`, `photracs/tools` without the importer exports and the lens sources
  in `tools/migrations/`, `cyrodracs_frontend/lib`, `cyrodracs_frontend/test`,
  `photracs_tests_ui/testkit/src`, `photracs_tests_ui/suite/src`).
  Both use one parser: `docs/_ext/specids.py`.
