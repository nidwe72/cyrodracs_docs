---
covers:
  cyrodracs:
    - tools/gate.sh
    - tools/app-release-check.sh
  cyrodracs_demo:
    - src/test/java/sciens/cyrodracs/CyrodracsTestApplication.java
    - ui-tests/run.sh
  photracs:
    - src/test/java/photracs/guards/PackageBoundaryTest.java
    - src/test/java/photracs/guards/PhotoAppDataTest.java
verified:
  photracs: ae8615e
  cyrodracs: 81da814
  cyrodracs_demo: 4cbcb7a
---

# The demo app

The **cyrodracs demo** is a small contact book built on the framework:
persons and organisations, their addresses and phone numbers, countries,
tags, employments, and the events of organisations with the registrations
of persons. It is the framework's own application next to the camera
catalog photracs. Everybody knows the domain, so it shows the framework's
ideas without camera knowledge; the framework's own tests run in it, and
the framework gate runs it on every change. It is also the template for a
new application: backend, web app, browser tests and docs, the same layout
as photracs.

| Repo | What |
|---|---|
| `cyrodracs_demo` | the backend (boot class `demo.DemoApplication`, model `demo.model`), its database dump, its tests and the browser tests in `ui-tests/` |
| `cyrodracs_demo_frontend` | the thin web app on the library `cyrodracs_frontend` |
| `cyrodracs_demo_docs` | the demo's own documentation |

## Where the demo is documented

The demo's own facts are in its docs site `cyrodracs_demo_docs`, built on
the shared docs tools of this repo like photracs' `photracs_docs`:
`cyrodracs_demo_docs/build.sh build` (then
`cyrodracs_demo_docs/docs/_build/html/index.html`) or `build.sh serve`
(http://127.0.0.1:8002). It describes what the demo is, its model, its
database dump and `db/demo-db.sh`, the dev app (8091 / 8384), its tests
and browser tests (8191 / 8292), its known limits and how to run it. The
pages of this site only point there.

## The framework's tests run in the demo

The framework's Spring tests that need an application run in the demo, on
its model: they sit in the framework's packages (`sciens.cyrodracs…`)
under `cyrodracs_demo/src/test/java` and start the test-only boot class
`sciens.cyrodracs.CyrodracsTestApplication`, on a database built from the
demo's dump. photracs has no test in the framework's packages any more:
its tests live in `photracs.model` and `photracs.guards`;
`photracs.guards.PackageBoundaryTest` fails when a source file of photracs
declares a package outside `photracs…`, and what the moved tests also
checked of the photo app's own data stays in
`photracs.guards.PhotoAppDataTest`. The framework's browser tests of its
form widgets and the walk-through run in the demo's `ui-tests/`.

## In the gate

The small framework gate `cyrodracs/tools/gate.sh` runs the demo's tests
on the framework's working copy and then the demo's release check, the
same `cyrodracs/tools/app-release-check.sh` that photracs' full gate runs
for photracs: switches not tracked, the web app's lock on the library tag,
the same version on both sides, the web app and the backend built offline
on the released library and framework without the switches, and the
browser tests compiled without their switch on the released testkit. In
`full` the small gate also runs the browser tests (`ui-tests/run.sh`, suite
`demo-ui`; built in the gate's prepare stage, then run beside the other
lanes with `run.sh --no-build`). It also notes when the dump's migration ledger lags behind a
new `V` script (a re-dump is due; red only with an explicit `--strict`)
and builds and checks the demo's docs site. Photracs' full gate `photracs/tools/gate.sh` starts with the
small gate, so the demo is checked there too. The steps are listed in
{doc}`testing`, "The small framework gate" and "The release check".

## Related pages

- {doc}`framework-vs-app`: how an application plugs into the framework, and
  the release and local modes.
- {doc}`testing`: the gates and the test layers.
- {doc}`howtos`: adding an entity and the other recipes.
