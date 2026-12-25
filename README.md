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
| `docs/dev/architecture.md` | Architecture overview: AppConfig meta-model, storage model (the application's domain model is in `photracs_docs`) |
| `docs/specs/` | Development specifications of the framework and the roadmap (moved from the backend repo with their git history; the application's `lenses.md` and `domainEntities.md` moved on to `photracs_docs` in repo split F3) |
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
  AC appConfig, DF dataForms, E expressions, ED editability, F filteredEntitySelect, G gridElement, S frontendStyling,
  L lenses, T testing, U entityTableUnification, V viewIntegration, VE valueExpression, VR validity, WG widgetLibrary
  (D domainEntities and L lenses are the application's specs, in `photracs_docs`). A new spec picks a free
  prefix.
- Not definitions: ranges (`Task G5–G8 Dependency Order`) and headings that repeat the
  ID of the heading they are nested in (`### E8 Implementation Status` under `## Task E8`).
- References are linked automatically: `` `gridElement.md` G7.8 ``, `gridElement.md G7.8`,
  `domainEntities.md Task D4`, or a bare `CF3.4.3` (bare IDs need a dot).
- **Two sites, one index:** the framework's specs are here, the application's in
  the sibling repo `photracs_docs` (`docs/specs/`). File names and prefixes are unique
  over both sites, so a reference never says where a spec lives; one to the other
  site links to its built HTML (`docs/_build/html`, relative path; under
  `./build.sh serve` its serve URL, :8000 / :8001). The `{spec-index}` of each site
  ends with a pointer line to the other site's specs. A missing sibling stops the
  build and the check (`specrefs_sibling` in `docs/conf.py`).
- The build fails on a reference to a missing spec or section; `./build.sh check` does
  the same for the specs of both sites and the code repos (`.java`, `.dart`, `.py`,
  `.sh`, … in `cyrodracs/framework/src`, `cyrodracs/tools`, `photracs/src`, `photracs/tools`,
  `photracs/dev-app.sh`, `cyrodracs_frontend/lib`, `cyrodracs_frontend/test`,
  `photracs_frontend/lib`, `test`, `tools`, `start-frontend.sh`,
  `photracs_tests_ui/testkit/src`, `suite/src`, `run.sh`). Never scanned: the
  migration folders `src/main/resources/db/migrations*/` (scripts are never edited),
  the importer exports and the lens sources in `photracs/tools/migrations/` (data).
  Both use one parser: `docs/_ext/specids.py`.
