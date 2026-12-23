#!/usr/bin/env python3
"""Tests of the source roots and the workspace locator of the docs tools
(separation phase S4c0): the docs no longer depend on one backend source root
or on the folder depth of the docs repo.

  .venv/bin/python tools/test_source_roots.py     (or ./build.sh test)
"""
from __future__ import annotations

import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "docs" / "_ext"))
sys.path.insert(0, str(ROOT / "tools"))
import check_drift  # noqa: E402
import codefacts  # noqa: E402
import notation  # noqa: E402

FW = "package sciens.cyrodracs.appconfig;\n\npublic class Registry {}\n"
APP = "package photracs.model;\n\n@Entity\npublic class Camera {}\n"
SUB = "package photracs.model;\n\n@Entity\npublic class Lens {}\n"


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


class WorkspaceLocatorTest(unittest.TestCase):
    def test_walks_up_to_the_folder_holding_cyrodracs_db(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.dict(os.environ):
            os.environ.pop("CYRODRACS_WORKSPACE", None)
            ws = Path(tmp).resolve()
            (ws / "cyrodracs_db").mkdir()
            deep = ws / "photracs" / "docs" / "_ext"
            deep.mkdir(parents=True)
            self.assertEqual(ws, codefacts.find_workspace(deep))

    def test_environment_variable_wins(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.dict(os.environ, {"CYRODRACS_WORKSPACE": tmp}):
            self.assertEqual(Path(tmp).resolve(), codefacts.find_workspace(Path("/")))

    def test_no_workspace_is_an_error(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.dict(os.environ):
            os.environ.pop("CYRODRACS_WORKSPACE", None)
            with self.assertRaises(FileNotFoundError):
                codefacts.find_workspace(Path(tmp))

    def test_the_tools_found_this_workspace(self):
        self.assertTrue((check_drift.WORKSPACE / "cyrodracs_db").is_dir())
        self.assertEqual(ROOT.parent, check_drift.WORKSPACE)


class ClassOwnerTest(unittest.TestCase):
    """notation.py colours a class by the owner of its source root."""

    def setUp(self):
        notation._cache.clear()

    def tearDown(self):
        notation._cache.clear()

    def test_the_real_docs_classify_camera_as_application(self):
        index = notation._class_index(ROOT.parent)
        self.assertEqual("application", index["Camera"][0])
        self.assertEqual("application", index["PhotracsApplication"][0])
        self.assertEqual("framework", index["EntityProvider"][0])
        self.assertEqual("framework", index["EntityTypeRegistry"][0])

    def test_several_roots_with_their_owners(self):
        with tempfile.TemporaryDirectory() as tmp:
            ws = Path(tmp)
            write(ws / "cyrodracs/src/main/java/sciens/cyrodracs/appconfig/Registry.java", FW)
            write(ws / "cyrodracs/src/main/java/photracs/model/Camera.java", APP)
            write(ws / "photracs/src/main/java/photracs/model/Lens.java", SUB)
            roots = [("cyrodracs/src/main/java", "by package"),
                     ("photracs/src/main/java", "application")]
            with mock.patch.object(notation, "BACKEND", roots):
                index = notation._class_index(ws)
            self.assertEqual("framework", index["Registry"][0])
            self.assertEqual("application", index["Camera"][0])
            self.assertEqual(("application", "Java · photracs.model"), index["Lens"])

    def test_unknown_owner_is_an_error(self):
        with self.assertRaises(ValueError):
            notation._owner("app", "x/Y.java")


class EntityTypesTest(unittest.TestCase):
    def test_model_package_found_in_a_second_root(self):
        with tempfile.TemporaryDirectory() as tmp:
            ws = Path(tmp)
            write(ws / codefacts.APP_PROPERTIES, "cyrodracs.app.model-package=photracs.model\n")
            write(ws / "cyrodracs/src/main/java/sciens/cyrodracs/appconfig/Registry.java", FW)
            write(ws / "photracs/src/main/java/photracs/model/Lens.java", SUB)
            roots = [(codefacts.BACKEND_JAVA, "by package"), ("photracs/src/main/java", "application")]
            with mock.patch.object(codefacts, "BACKEND_SOURCES", roots):
                self.assertEqual(("photracs.model", [("LENS", "photracs.model.Lens")]), codefacts.entity_types(ws))

    def test_demo_examples_read_the_demo_model_package(self):
        with tempfile.TemporaryDirectory() as tmp:
            ws = Path(tmp)
            write(ws / codefacts.APP_PROPERTIES, "cyrodracs.app.model-package=photracs.model\n")
            write(ws / codefacts.DEMO_PROPERTIES, "cyrodracs.app.model-package=demo.model\n")
            write(ws / "photracs/src/main/java/photracs/model/Lens.java", SUB)
            write(ws / codefacts.DEMO_JAVA / "demo/model/EventSeries.java", "@Entity\npublic class EventSeries {}\n")
            self.assertEqual(("demo.model", [("EVENT_SERIES", "demo.model.EventSeries")]),
                             codefacts.entity_types(ws, "demo"))


class DriftSourcesTest(unittest.TestCase):
    def test_every_root_of_a_repo_is_scanned_and_checked(self):
        with tempfile.TemporaryDirectory() as tmp:
            ws = Path(tmp)
            write(ws / "cyrodracs/src/main/java/sciens/cyrodracs/appconfig/Registry.java", FW)
            write(ws / "photracs/src/main/java/photracs/model/Lens.java", SUB)
            sources = {"cyrodracs": [("src/main/java", ".java")], "photracs": [("src/main/java", ".java")]}
            with mock.patch.object(check_drift, "WORKSPACE", ws), \
                    mock.patch.object(check_drift, "SOURCES", sources), \
                    mock.patch.object(check_drift, "guide_pages", lambda: []):
                self.assertEqual([], check_drift.missing_sources())
                self.assertEqual(["cyrodracs/src/main/java/sciens/cyrodracs/appconfig/Registry.java",
                                  "photracs/src/main/java/photracs/model/Lens.java"],
                                 sorted(check_drift.undocumented()))
                sources["photracs"].append(("src/test/java", ".java"))
                self.assertEqual(1, len(check_drift.missing_sources()))


if __name__ == "__main__":
    unittest.main()
