# cyrodracs_docs

Documentation and the development specifications for cyrodracs
(backend `../cyrodracs`, frontend `../cyrodracs_frontend`, DBs `../cyrodracs_db`).
Sphinx + MyST Markdown + Furo, built locally only.

## Commands

- `./build.sh setup` — once: `.venv`, pinned `requirements.txt`, PlantUML jar
- `./build.sh build` — strict build (`-W`): any warning fails it
- `./build.sh check` — every spec reference in the specs and in the code repos
  must resolve, and guide pages must match the code (drift check, below)
- `./build.sh verified <page>` — after re-checking a guide page against the
  code, set its `verified` commits to the repos' current HEAD
- `./build.sh serve` — live reload on http://127.0.0.1:8000

Run `build` and `check` after every spec change. Both must pass.

## Site structure

| Section | Folder | Reader | Source of truth |
|---|---|---|---|
| Introduction | `docs/intro/` | everyone | code |
| Administrator Guide | `docs/admin/` | installs, runs, configures an app | code + running app |
| Developer Guide | `docs/dev/` | changes the framework / builds on it | code |
| Reference | `docs/reference/` | both | generated from code where possible |
| Specifications (internal) | `docs/specs/` | Claude, design history | — |

## Guides (everything outside `docs/specs/`)

- Written for people: current state only, self-contained, easy to read,
  English. No task history, no "shipped on …".
- **Source is the code, never the specs.** Trace the behaviour in the code
  (targeted line ranges) and describe that. Spec IDs (`CF3.4.3`) are not
  allowed in guides (build error); linking a spec file for background
  (`` `columnFilters.md` ``) is fine.
- cyrodracs is a framework; the camera catalog is one example application.
  Say where something is currently camera-specific instead of describing
  the framework as more generic than it is.
- Front matter on every guide page (validated by `docs/_ext/guidemeta.py`):
  ```yaml
  ---
  covers:                 # code the page describes, per repo
    cyrodracs: [src/main/java/sciens/cyrodracs/appconfig/service/ViewDataService.java]
    cyrodracs_frontend: [lib/app/app_view.dart]
  verified:               # commit per repo the page was last checked against
    cyrodracs: fe6f63b
    cyrodracs_frontend: 47b1f96
  ---
  ```
  Stubs use `covers: {}` / `verified: {}`. After re-checking a page against
  the code, update `verified` to the repos' current commits.
- **Drift check** (`tools/check_drift.py`, part of `check`): fails if a
  covered file is gone, a verified commit is unknown, or a class/method name
  in the page's diagrams does not occur in its covered files; lists as
  STALE every page whose covered files changed since `verified`.
- **Done rule:** when code changes, run `./build.sh check`. For every STALE
  page: re-read the changed code, update the page (text and diagram) if the
  behaviour changed, then `./build.sh verified <page>`. A page is never
  marked verified without re-reading the code.
- Examples (column paths, templates, codes) are taken from the real
  configuration in `../cyrodracs_db/appConfig.db` or the code — never made up.
- The "Checked against the code at …" footer is generated from `verified`.
- Workflow pages: one end-to-end sequence diagram (Flutter → GraphQL →
  backend → DB and back) using the real class/method/widget names, plus
  prose. `dev/workflows/list-view.md` is the template.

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

PlantUML sources, shown on `docs/dev/architecture.md` and the workflow pages with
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
