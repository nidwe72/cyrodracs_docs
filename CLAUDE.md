# cyrodracs_docs

Documentation and the development specifications for cyrodracs
(backend `../cyrodracs`, frontend `../cyrodracs_frontend`, DBs `../cyrodracs_db`).
Sphinx + MyST Markdown + Furo, built locally only.

## Commands

- `./build.sh setup` — once: `.venv`, pinned `requirements.txt`, PlantUML jar
- `./build.sh build` — strict build (`-W`): any warning fails it
- `./build.sh check` — every spec reference in the specs and in the code repos
  must resolve
- `./build.sh serve` — live reload on http://127.0.0.1:8000

Run `build` and `check` after every spec change. Both must pass.

## Specs (`docs/specs/`)

- `specifications.md` is the master index and roadmap.
- **File names and section IDs never change**: code comments cite them
  (`gridElement.md G7.8`, bare `CF3.4.3`). Don't renumber or rename; add new
  sections with new IDs instead.
- An ID is defined by a heading starting with it (optionally after `Task`):
  `### CF3.4.3 Title`, `## Task G5 — Title`. Each prefix belongs to one spec
  (C, CF, D, E, F, G, S, U, V; L is reserved for lenses); a new spec takes a
  free prefix and registers it in `README.md`.
- Cross-references: write `` `gridElement.md` G7.8 `` or a bare `G7.8`; the
  build turns them into links and fails on unknown targets.
- Every spec except `specifications.md` starts with front matter:
  ```yaml
  ---
  status: partial          # planned | in-progress | partial | done | future
  topic: "One line for the index table"
  status_note: "optional free text; IDs like CF3.6 become links"
  shipped: 2026-05-03      # optional, date of the latest shipped part
  ---
  ```
  The index table and "Recently shipped" in `specifications.md` are generated
  from it (`{spec-index}`, `{spec-recently-shipped}`); never edit them by
  hand. When something ships, update `status`/`status_note`/`shipped`.
  `specifications.md` itself holds only plans (roadmap, open items).
- New spec: front matter + add the file to the toctree in `docs/index.md`.
- When a feature ships, update the spec in the same piece of work.
- Before the move to this repo (2026-12-10) the specs lived in the backend
  repo root; `history/backend-commit-map.txt` maps old to new commit hashes.

## Diagrams (`docs/diagrams/`)

PlantUML sources, shown on `docs/architecture.md` with
```` ```{uml} diagrams/<name>.puml ```` plus `:caption:` and `:alt:`. Every
diagram does `!include style.iuml` (white background, so it stays readable
in dark mode). Generated SVGs and `tools/plantuml.jar` are not versioned.
Diagrams are hand-written from the code: `domain-entities` (camera package),
`appconfig-model` (appconfig package, without the `*NodeId` fields),
`storage-model` (app_config_type/object + bootstrap DB). When one of these
models changes, update its diagram in the same piece of work. Click on a
diagram opens it full size (`docs/_static/diagram-zoom.js`).

## Extension (`docs/_ext/`)

`specids.py` is the single parser for IDs and references; `specrefs.py`
(Sphinx) and `tools/check_refs.py` (check) both use it. Change rules there,
not in two places. `specstatus.py` validates the front matter and generates
the index table and the shipped list.
