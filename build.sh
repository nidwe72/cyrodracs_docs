#!/usr/bin/env bash
# cyrodracs docs — local build helper.
#   ./build.sh setup   create .venv, install pinned requirements, fetch PlantUML jar
#   ./build.sh build   strict HTML build (warnings are errors) into docs/_build/html
#   ./build.sh serve   live-reload server on http://127.0.0.1:8000
#   ./build.sh check [--strict]   spec references must resolve (tools/check_refs.py) and
#                      guide pages must match the code (tools/check_drift.py; stale pages
#                      are listed; with --strict they fail the check)
#   ./build.sh schema  regenerate the GraphQL schema snapshot (runs a backend test)
#   ./build.sh verified PAGE   after re-checking PAGE against the code: set its
#                      'verified' commits to the repos' current HEAD
#   ./build.sh moved [PAGE …]   follow pure moves of covered files (R5-Q3): rewrite
#                      covers: and re-stamp 'verified' where the content only moved
#   ./build.sh test    tests of the docs tools (tools/test_*.py)
#   ./build.sh clean   remove build output
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"

# --- workspace (docs/dev/howtos.md, "Find the workspace from a script or test")
find_workspace() {
  if [ -n "${CYRODRACS_WORKSPACE:-}" ]; then
    (CDPATH= cd -- "$CYRODRACS_WORKSPACE" && pwd) && return
    echo "build.sh: CYRODRACS_WORKSPACE=$CYRODRACS_WORKSPACE is not a folder" >&2; return 1
  fi
  local d="$PWD"
  while [ "$d" != / ]; do
    [ -d "$d/cyrodracs_db" ] && { echo "$d"; return 0; }
    d="$(dirname "$d")"
  done
  echo "build.sh: workspace not found (no cyrodracs_db/ above $PWD; set CYRODRACS_WORKSPACE)" >&2; return 1
}

PYTHON=${PYTHON:-python3}
PLANTUML_VERSION=1.2026.10
PLANTUML_SHA256=e9bc9e6b2eb715e8c0c929f3dcb5fc1923be13f37599b09c293c66d354e88686
PLANTUML_URL="https://github.com/plantuml/plantuml/releases/download/v${PLANTUML_VERSION}/plantuml-${PLANTUML_VERSION}.jar"
JAR=tools/plantuml.jar
VENV=.venv
OUT=docs/_build

need_setup() { [[ -x $VENV/bin/sphinx-build && -f $JAR ]] || { echo "Run ./build.sh setup first." >&2; exit 1; }; }

case "${1:-build}" in
  setup)
    [[ -d $VENV ]] || "$PYTHON" -m venv "$VENV"
    "$VENV/bin/pip" install -q --upgrade pip
    "$VENV/bin/pip" install -q -r requirements.txt
    mkdir -p tools
    if [[ ! -f $JAR ]] || ! echo "$PLANTUML_SHA256  $JAR" | sha256sum -c --quiet - 2>/dev/null; then
      curl -fsSL -o "$JAR.tmp" "$PLANTUML_URL"
      echo "$PLANTUML_SHA256  $JAR.tmp" | sha256sum -c --quiet - || { rm -f "$JAR.tmp"; echo "PlantUML checksum mismatch" >&2; exit 1; }
      mv "$JAR.tmp" "$JAR"
    fi
    command -v java >/dev/null || echo "WARNING: java not found — diagrams will not render" >&2
    command -v dot  >/dev/null || echo "WARNING: graphviz 'dot' not found — some diagrams need it" >&2
    echo "Setup done."
    ;;
  build)
    need_setup
    # -E: full re-read, so cross-spec links never go stale between builds (~3 s).
    "$VENV/bin/sphinx-build" -E -W --keep-going -q -b html docs "$OUT/html"
    echo "Built: $OUT/html/index.html"
    ;;
  serve)
    need_setup
    # links to the sibling site photracs_docs go to its serve URL (:8001)
    CYRODRACS_DOCS_SERVE=1 "$VENV/bin/sphinx-autobuild" -q docs "$OUT/html" --host 127.0.0.1 --port 8000
    ;;
  check)
    need_setup
    case "${2:-}" in ""|--strict) ;; *) echo "usage: $0 check [--strict]" >&2; exit 2 ;; esac
    rc=0
    "$VENV/bin/python" tools/check_refs.py || rc=1
    "$VENV/bin/python" tools/check_drift.py ${2:-} || rc=1
    exit $rc
    ;;
  schema)
    # GraphQL schema snapshot for docs/reference/graphql.md, written by a backend test
    need_setup
    WS="$(find_workspace)" || exit 2
    out="$PWD/docs/reference/_generated/schema.graphqls"
    (cd "$WS/cyrodracs" && ./mvnw -q test -Dtest=SchemaSnapshotTest -Dsurefire.failIfNoSpecifiedTests=false \
       -Dschema.snapshot="$out") >/dev/null
    echo "Wrote docs/reference/_generated/schema.graphqls"
    "$VENV/bin/python" tools/check_drift.py --verified reference/graphql
    ;;
  verified)
    need_setup
    [[ -n "${2:-}" ]] || { echo "usage: $0 verified <page, e.g. dev/workflows/list-view>" >&2; exit 2; }
    "$VENV/bin/python" tools/check_drift.py --verified "$2"
    ;;
  moved)
    need_setup
    shift
    "$VENV/bin/python" tools/check_drift.py --moved "$@"
    ;;
  test)
    need_setup
    "$VENV/bin/python" -m unittest discover -s tools -p 'test_*.py'
    ;;
  clean)
    rm -rf "$OUT"
    ;;
  *)
    echo "usage: $0 {setup|build|serve|check [--strict]|schema|verified PAGE|moved [PAGE ...]|test|clean}" >&2; exit 2 ;;
esac
