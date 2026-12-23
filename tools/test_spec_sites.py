#!/usr/bin/env python3
"""Tests of the one spec index over both docs sites (repo split F2):
cyrodracs_docs (framework) and photracs_docs (application).

* prefix ownership and spec file names are checked across the sites,
* a reference to the other site links there (built folder or serve URL),
* a missing sibling is an error in the check and in the build,
* check_refs scans .py and .sh, but never the migration folders (V and A
  scripts are never edited) or the importer's export data,
* check_refs reads the guide pages of the application docs sites
  (photracs_docs, cyrodracs_demo_docs: playground phase DF2).

  .venv/bin/python tools/test_spec_sites.py     (or ./build.sh test)
"""
from __future__ import annotations

import io
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "docs" / "_ext"))
sys.path.insert(0, str(ROOT / "tools"))
import check_refs  # noqa: E402
import specids  # noqa: E402

FW_SPEC = "# Filters\n\n## F1 Filters\n\n### F1.2 Operators\n"
APP_SPEC = "# Lenses\n\n## L1 Lenses\n\n### L1.1 Mounts\n\nSee `filters.md` F1.2 and F1.2.\n"


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def sites(ws: Path) -> list[specids.SpecSite]:
    return [specids.SpecSite("cyrodracs_docs", ws / "cyrodracs_docs/docs/specs"),
            specids.SpecSite("photracs_docs", ws / "photracs_docs/docs/specs")]


def workspace(tmp: str) -> Path:
    """A workspace with both spec sites and every code location of check_refs."""
    ws = Path(tmp).resolve()
    (ws / "cyrodracs_db").mkdir()
    write(ws / "cyrodracs_docs/docs/specs/filters.md", FW_SPEC)
    write(ws / "photracs_docs/docs/specs/lenses.md", APP_SPEC)
    for _, rel in check_refs.PAGE_SITES:
        (ws / rel).mkdir(parents=True, exist_ok=True)
    for rel in check_refs.CODE_DIRS:
        if rel.endswith(".sh"):
            write(ws / rel, "#!/usr/bin/env bash\n")
        else:
            (ws / rel).mkdir(parents=True, exist_ok=True)
    return ws


class UnionIndexTest(unittest.TestCase):
    def test_both_sites_in_one_index(self):
        with tempfile.TemporaryDirectory() as tmp:
            ws = workspace(tmp)
            index = specids.index_specs(sites(ws))
            self.assertEqual([], index.problems)
            self.assertEqual({"filters": "cyrodracs_docs", "lenses": "photracs_docs"}, index.site_of)
            ref = specids.find_refs("lenses.md L1.1")[0]
            self.assertEqual(("lenses", "L1.1", None), specids.resolve(ref, index))

    def test_prefix_clash_across_sites(self):
        with tempfile.TemporaryDirectory() as tmp:
            ws = workspace(tmp)
            write(ws / "photracs_docs/docs/specs/fields.md", "# Fields\n\n## F7 Fields\n")
            index = specids.index_specs(sites(ws))
            self.assertEqual(1, len(index.problems), index.problems)
            self.assertIn("prefix F of F7 already belongs to filters.md (cyrodracs_docs)",
                          index.problems[0])
            self.assertIn("photracs_docs/fields.md:3", index.problems[0])

    def test_same_file_name_on_both_sites(self):
        with tempfile.TemporaryDirectory() as tmp:
            ws = workspace(tmp)
            write(ws / "photracs_docs/docs/specs/filters.md", "# Filters again\n")
            index = specids.index_specs(sites(ws))
            self.assertIn("spec filters.md exists on both sites", "\n".join(index.problems))

    def test_missing_sibling_is_an_error_in_the_check(self):
        with tempfile.TemporaryDirectory() as tmp:
            ws = workspace(tmp)
            (ws / "photracs_docs/docs/specs/lenses.md").unlink()
            (ws / "photracs_docs/docs/specs").rmdir()
            _, errors, _ = check_refs.check(ws)
            self.assertTrue(any("photracs_docs/docs/specs" in e and "not found" in e for e in errors),
                            errors)

    def test_check_resolves_references_across_sites(self):
        with tempfile.TemporaryDirectory() as tmp:
            ws = workspace(tmp)
            write(ws / "cyrodracs/framework/src/main/java/A.java", "// lenses.md L1.1, F1.2\n")
            index, errors, scanned = check_refs.check(ws)
            self.assertEqual([], errors)
            n_sh = sum(1 for rel in check_refs.CODE_DIRS if rel.endswith(".sh"))
            self.assertEqual(1 + n_sh, scanned)  # A.java and the .sh files of CODE_DIRS


class SitePagesTest(unittest.TestCase):
    """The guide pages of the app docs sites are checked; specs/, _build/ and
    code blocks are not read as pages."""

    def test_reference_in_a_demo_docs_page_is_checked(self):
        with tempfile.TemporaryDirectory() as tmp:
            ws = workspace(tmp)
            write(ws / "cyrodracs_demo_docs/docs/tests.md",
                  "See `filters.md` and `filters.md` F1.2.\n\nAlso `nosuch.md`.\n")
            _, errors, _ = check_refs.check(ws)
            self.assertEqual(1, len(errors), errors)
            self.assertIn("cyrodracs_demo_docs/docs/tests.md:3", errors[0])

    def test_photracs_docs_pages_are_checked_but_not_twice_its_specs(self):
        with tempfile.TemporaryDirectory() as tmp:
            ws = workspace(tmp)
            write(ws / "photracs_docs/docs/running.md", "See `lenses.md` L9.9.\n")
            _, errors, _ = check_refs.check(ws)
            self.assertEqual(1, len(errors), errors)
            self.assertIn("photracs_docs/docs/running.md:1", errors[0])

    def test_code_blocks_and_build_output_are_skipped(self):
        with tempfile.TemporaryDirectory() as tmp:
            ws = workspace(tmp)
            write(ws / "cyrodracs_demo_docs/docs/data.md", "```bash\n# nosuch.md F9.9\n```\n")
            write(ws / "cyrodracs_demo_docs/docs/_build/html/_sources/x.md", "`nosuch.md`\n")
            _, errors, _ = check_refs.check(ws)
            self.assertEqual([], errors)

    def test_missing_docs_folder_is_an_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            ws = workspace(tmp)
            (ws / "cyrodracs_demo_docs/docs").rmdir()
            _, errors, _ = check_refs.check(ws)
            self.assertTrue(any("cyrodracs_demo_docs/docs" in e and "not found" in e for e in errors),
                            errors)

    def test_the_real_workspace_reads_the_demo_docs(self):
        pages = {p.relative_to(check_refs.WORKSPACE).as_posix()
                 for p in check_refs.site_pages(check_refs.WORKSPACE, [])}
        self.assertIn("cyrodracs_demo_docs/docs/index.md", pages)
        self.assertIn("photracs_docs/docs/running.md", pages)
        self.assertFalse([p for p in pages if "/specs/" in p or "/_build/" in p])


class CodeScanTest(unittest.TestCase):
    """.py and .sh are scanned; migration folders and exports never are."""

    BAD = "# see filters.md F9.9 and F2.8\n"

    def scan(self, rel: str) -> list[str]:
        with tempfile.TemporaryDirectory() as tmp:
            ws = workspace(tmp)
            write(ws / rel, self.BAD)
            _, errors, _ = check_refs.check(ws)
            return errors

    def test_python_tool_is_reported(self):
        errors = self.scan("photracs/tools/importer/lens_import.py")
        self.assertEqual(2, len(errors), errors)
        self.assertIn("photracs/tools/importer/lens_import.py:1", errors[0])

    def test_shell_scripts_are_reported(self):
        self.assertEqual(2, len(self.scan("cyrodracs/tools/gate.sh")))
        self.assertEqual(2, len(self.scan("photracs_tests_ui/run.sh")))

    def test_migration_scripts_are_never_reported(self):
        for rel in ("photracs/src/main/resources/db/migrations-app/A0047__texts.py",
                    "photracs/src/main/resources/db/migrations-app/A0001__x.sql",
                    "cyrodracs/framework/src/main/resources/db/migrations/V0067__kinds.py",
                    "cyrodracs/framework/src/main/resources/db/migrations/V0001__x.sql"):
            with self.subTest(rel):
                self.assertEqual([], self.scan(rel))

    def test_export_yaml_and_lens_sources_are_never_reported(self):
        for rel in ("photracs/tools/importer/exports/lenses-2026-12-01/lens.yaml",
                    "photracs/tools/migrations/lenses/import.py"):
            with self.subTest(rel):
                self.assertEqual([], self.scan(rel))

    def test_demo_code_is_reported_and_its_dump_never(self):
        self.assertEqual(2, len(self.scan("cyrodracs_demo/dev-app.sh")))
        self.assertEqual(2, len(self.scan("cyrodracs_demo/src/main/java/demo/X.java")))
        self.assertEqual(2, len(self.scan("cyrodracs_demo_frontend/lib/main.dart")))
        with tempfile.TemporaryDirectory() as tmp:
            ws = workspace(tmp)
            dump = ws / "cyrodracs_demo/db/demo.sql"
            write(dump, self.BAD)
            self.assertTrue(check_refs.excluded(dump, ws))

    def test_other_resources_are_still_scanned(self):
        self.assertEqual(2, len(self.scan("photracs/src/main/resources/application.yaml")))

    def test_the_real_workspace_scans_the_new_kinds(self):
        files = list(check_refs.code_files(check_refs.WORKSPACE, []))
        rels = {p.relative_to(check_refs.WORKSPACE).as_posix() for p in files}
        self.assertIn("photracs_tests_ui/run.sh", rels)
        self.assertIn("photracs/tools/importer/lens_import.py", rels)
        self.assertIn("cyrodracs_demo/dev-app.sh", rels)
        self.assertFalse([r for r in rels if "/db/migrations" in r or "/importer/exports/" in r
                          or r.startswith("cyrodracs_demo/db/")])


class SphinxCrossSiteTest(unittest.TestCase):
    """A small real build of one site with the other as its sibling."""

    def build(self, ws: Path, serve: bool = False, extra: str = "") -> tuple[str, str]:
        from sphinx.application import Sphinx
        src = ws / "cyrodracs_docs/docs"
        write(src / "conf.py", f"""
import sys
sys.path.insert(0, {str(ROOT / 'docs' / '_ext')!r})
extensions = ["myst_parser", "specrefs"]
root_doc = "index"
specrefs_sibling = {{"name": "photracs_docs", "title": "photracs docs", "label": "Application specs",
    "root": {str(ws / 'photracs_docs')!r}, "serve_url": "http://127.0.0.1:8001", "index": "index.html"}}
""")
        write(src / "index.md", "# Home\n\n```{toctree}\nspecs/filters\n```\n")
        write(src / "specs/filters.md",
              FW_SPEC + "\nApplication: `lenses.md` L1.1, bare L1.1, own F1.2, the file `lenses.md`.\n" + extra)
        warnings = io.StringIO()
        env = {"CYRODRACS_DOCS_SERVE": "1"} if serve else {}
        with mock.patch.dict(os.environ, env):
            if not serve:
                os.environ.pop("CYRODRACS_DOCS_SERVE", None)
            app = Sphinx(str(src), str(src), str(src / "_build/html"), str(src / "_build/doctrees"),
                         "html", status=None, warning=warnings, freshenv=True)
            app.build()
        html = (src / "_build/html/specs/filters.html").read_text(encoding="utf-8")
        return html, warnings.getvalue()

    def test_reference_to_the_other_site_links_its_built_html(self):
        with tempfile.TemporaryDirectory() as tmp:
            html, warnings = self.build(workspace(tmp))
            self.assertNotIn("spec reference", warnings)
            self.assertNotIn("spec index over both sites", warnings)
            sibling = "../../../../../photracs_docs/docs/_build/html/specs/lenses.html"
            self.assertIn(f'href="{sibling}#L1.1"', html)  # `lenses.md` L1.1 and bare L1.1
            self.assertIn(f'href="{sibling}"', html)  # the file name itself
            self.assertIn('href="#F1.2"', html)  # own site: internal link as before

    def test_under_serve_it_links_the_serve_url(self):
        with tempfile.TemporaryDirectory() as tmp:
            html, _ = self.build(workspace(tmp), serve=True)
            self.assertIn('href="http://127.0.0.1:8001/specs/lenses.html#L1.1"', html)

    def test_unknown_section_on_the_other_site_is_a_warning(self):
        with tempfile.TemporaryDirectory() as tmp:
            _, warnings = self.build(workspace(tmp), extra="Missing: lenses.md L9.9\n")
            self.assertIn("lenses.md has no section L9.9", warnings)

    def test_prefix_clash_across_sites_is_a_warning(self):
        with tempfile.TemporaryDirectory() as tmp:
            ws = workspace(tmp)
            write(ws / "photracs_docs/docs/specs/fields.md", "# Fields\n\n## F7 Fields\n")
            _, warnings = self.build(ws)
            self.assertIn("prefix F of F7 already belongs to filters.md (cyrodracs_docs)", warnings)

    def test_missing_sibling_stops_the_build(self):
        from sphinx.errors import ExtensionError
        with tempfile.TemporaryDirectory() as tmp:
            ws = workspace(tmp)
            (ws / "photracs_docs/docs/specs/lenses.md").unlink()
            (ws / "photracs_docs/docs/specs").rmdir()
            with self.assertRaisesRegex(ExtensionError, "sibling docs site photracs_docs is missing"):
                self.build(ws)

    def test_ids_in_a_generated_spec_index_on_a_guide_page_link(self):
        # photracs_docs has its spec index on the start page (a guide page): the
        # status notes come from the specs, so their IDs link instead of warning (F3).
        from sphinx.application import Sphinx
        with tempfile.TemporaryDirectory() as tmp:
            ws = workspace(tmp)
            src = ws / "cyrodracs_docs/docs"
            write(src / "conf.py", f"""
import sys
sys.path.insert(0, {str(ROOT / 'docs' / '_ext')!r})
extensions = ["myst_parser", "specstatus", "specrefs"]
myst_enable_extensions = ["colon_fence"]
root_doc = "index"
specrefs_sibling = {{"name": "photracs_docs", "title": "photracs docs", "label": "Application specs",
    "root": {str(ws / 'photracs_docs')!r}, "serve_url": "http://127.0.0.1:8001", "index": "index.html"}}
""")
            write(src / "index.md", "# Home\n\n```{spec-index}\n```\n\nGuide text: F1.2\n\n"
                  "```{toctree}\nspecs/filters\n```\n")
            write(src / "specs/filters.md",
                  '---\nstatus: partial\ntopic: "Filters"\narea: lists\nstatus_note: "F1.2 and `lenses.md` L1.1 built"\n---\n\n'
                  + FW_SPEC)
            warnings = io.StringIO()
            os.environ.pop("CYRODRACS_DOCS_SERVE", None)
            app = Sphinx(str(src), str(src), str(src / "_build/html"), str(src / "_build/doctrees"),
                         "html", status=None, warning=warnings, freshenv=True)
            app.build()
            html = (src / "_build/html/index.html").read_text(encoding="utf-8")
            guide = [w for w in warnings.getvalue().splitlines() if "in a guide page" in w]
            self.assertEqual(1, len(guide), guide)  # only the guide's own text
            self.assertIn("'F1.2'", guide[0])
            self.assertIn('href="specs/filters.html#F1.2"', html)
            self.assertIn("photracs_docs/docs/_build/html/specs/lenses.html#L1.1", html)


if __name__ == "__main__":
    unittest.main()
