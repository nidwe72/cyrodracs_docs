#!/usr/bin/env python3
"""Tests of check_drift.py --moved (R5-Q3) on throw-away git repos.

  python3 tools/test_check_drift.py     (or ./build.sh test)
"""
from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_drift  # noqa: E402

JAVA = """package sciens.cyrodracs.camera;

import java.util.List;

public class Camera {
    List<String> names;
}
"""
OTHER = "package sciens.cyrodracs.camera;\n\npublic class Lens {}\n"
FW = "package sciens.cyrodracs.appconfig;\n\npublic class Registry {}\n"


class MovedTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.ws = Path(self.tmp.name)
        self.repo = self.ws / "cyrodracs"
        self.repo.mkdir()
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.email", "t@example.invalid")
        self.git("config", "user.name", "t")
        self.write("src/main/java/sciens/cyrodracs/camera/Camera.java", JAVA)
        self.write("src/main/java/sciens/cyrodracs/camera/Lens.java", OTHER)
        self.write("src/main/java/sciens/cyrodracs/appconfig/Registry.java", FW)
        self.sha = self.commit("start")
        self._old_ws = check_drift.WORKSPACE
        check_drift.WORKSPACE = self.ws

    def tearDown(self):
        check_drift.WORKSPACE = self._old_ws
        self.tmp.cleanup()

    # --- helpers ---
    def git(self, *args: str) -> str:
        return subprocess.run(["git", "-C", str(self.repo), *args], check=True,
                              capture_output=True, text=True).stdout.strip()

    def write(self, rel: str, text: str) -> None:
        f = self.repo / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(text, encoding="utf-8")

    def commit(self, msg: str) -> str:
        self.git("add", "-A")
        self.git("commit", "-q", "-m", msg)
        return self.git("rev-parse", "--short", "HEAD")

    def move(self, old: str, new: str, package: str | None = None) -> None:
        (self.repo / new).parent.mkdir(parents=True, exist_ok=True)
        self.git("mv", old, new)
        if package:
            f = self.repo / new
            f.write_text(f.read_text().replace("package sciens.cyrodracs.camera;",
                                               f"package {package};"))

    def page(self, *covers: str, flow: bool = False) -> Path:
        if flow:
            cov = "  cyrodracs: [" + ", ".join(covers) + "]\n"
        else:
            cov = "  cyrodracs:\n" + "".join(f"    - {c}\n" for c in covers)
        p = self.ws / "page.md"
        p.write_text(f"---\ncovers:\n{cov}verified:\n  cyrodracs: {self.sha}\n---\n\n# Page\n",
                     encoding="utf-8")
        return p

    def run_moved(self, page: Path):
        report = check_drift.follow_moves(page)
        meta = check_drift.frontmatter.read(page)
        errors, stale = check_drift.check_page(page)
        return report, meta, errors, stale

    CAM = "src/main/java/sciens/cyrodracs/camera/Camera.java"
    REG = "src/main/java/sciens/cyrodracs/appconfig/Registry.java"

    # --- cases ---
    def test_plain_rename_is_restamped(self):
        new = "src/main/java/sciens/cyrodracs/camera/Kamera.java"
        self.move(self.CAM, new)
        head = self.commit("rename")
        _, meta, errors, stale = self.run_moved(self.page(self.CAM, self.REG))
        self.assertEqual(meta["covers"]["cyrodracs"], [new, self.REG])
        self.assertEqual(str(meta["verified"]["cyrodracs"]), head)
        self.assertEqual((errors, stale), ([], []))

    def test_rename_with_package_line_into_subfolder_is_restamped(self):
        new = "photracs/src/main/java/photracs/model/Camera.java"
        self.move(self.CAM, new, package="photracs.model")
        head = self.commit("move to photracs")
        _, meta, errors, stale = self.run_moved(self.page(self.REG, self.CAM, flow=True))
        self.assertEqual(meta["covers"]["cyrodracs"], [self.REG, new])
        self.assertEqual(str(meta["verified"]["cyrodracs"]), head)
        self.assertEqual((errors, stale), ([], []))

    def test_rename_with_edit_stays_stale(self):
        new = "photracs/src/main/java/photracs/model/Camera.java"
        self.move(self.CAM, new, package="photracs.model")
        f = self.repo / new
        f.write_text(f.read_text().replace("List<String> names;", "List<String> names2;"))
        self.commit("move and edit")
        report, meta, errors, stale = self.run_moved(self.page(self.CAM))
        self.assertEqual(meta["covers"]["cyrodracs"], [new])
        self.assertEqual(str(meta["verified"]["cyrodracs"]), self.sha)
        self.assertEqual(errors, [])
        self.assertEqual(len(stale), 1)
        self.assertIn("content changed", "\n".join(report))

    def test_rename_with_changed_import_stays_stale(self):
        new = "photracs/src/main/java/photracs/model/Camera.java"
        self.move(self.CAM, new, package="photracs.model")
        f = self.repo / new
        f.write_text(f.read_text().replace("import java.util.List;", "import java.util.*;"))
        self.commit("move, import changed")
        _, meta, _, stale = self.run_moved(self.page(self.CAM))
        self.assertEqual(str(meta["verified"]["cyrodracs"]), self.sha)
        self.assertEqual(len(stale), 1)

    def test_delete_stays_an_error(self):
        self.git("rm", "-q", self.CAM)
        self.commit("delete")
        p = self.page(self.CAM)
        before = p.read_text()
        report, meta, errors, _ = self.run_moved(p)
        self.assertEqual(p.read_text(), before)
        self.assertEqual(len(errors), 1)
        self.assertIn("no move found", "\n".join(report))

    def test_pure_move_but_other_covered_file_edited_stays_stale(self):
        new = "photracs/src/main/java/photracs/model/Camera.java"
        self.move(self.CAM, new, package="photracs.model")
        self.write(self.REG, FW + "// edited\n")
        self.commit("move + edit other")
        _, meta, _, stale = self.run_moved(self.page(self.CAM, self.REG))
        self.assertEqual(meta["covers"]["cyrodracs"], [new, self.REG])
        self.assertEqual(str(meta["verified"]["cyrodracs"]), self.sha)
        self.assertEqual(len(stale), 1)

    def test_uncommitted_edit_after_move_stays_stale(self):
        new = "photracs/src/main/java/photracs/model/Camera.java"
        self.move(self.CAM, new, package="photracs.model")
        self.commit("move")
        f = self.repo / new
        f.write_text(f.read_text() + "// wip\n")
        _, meta, _, stale = self.run_moved(self.page(self.CAM))
        self.assertEqual(str(meta["verified"]["cyrodracs"]), self.sha)
        self.assertEqual(len(stale), 1)

    def test_folder_move_is_restamped(self):
        old = "src/main/java/sciens/cyrodracs/camera"
        new = "photracs/src/main/java/photracs/model"
        for n in ("Camera.java", "Lens.java"):
            self.move(f"{old}/{n}", f"{new}/{n}", package="photracs.model")
        head = self.commit("folder move")
        _, meta, errors, stale = self.run_moved(self.page(old, self.REG))
        self.assertEqual(meta["covers"]["cyrodracs"], [new, self.REG])
        self.assertEqual(str(meta["verified"]["cyrodracs"]), head)
        self.assertEqual((errors, stale), ([], []))

    def test_folder_move_with_added_file_stays_stale(self):
        old = "src/main/java/sciens/cyrodracs/camera"
        new = "photracs/src/main/java/photracs/model"
        for n in ("Camera.java", "Lens.java"):
            self.move(f"{old}/{n}", f"{new}/{n}", package="photracs.model")
        self.write(f"{new}/Extra.java", "package photracs.model;\n\nclass Extra { int a, b, c; }\n")
        self.commit("folder move + new file")
        _, meta, errors, stale = self.run_moved(self.page(old))
        self.assertEqual(meta["covers"]["cyrodracs"], [new])
        self.assertEqual(str(meta["verified"]["cyrodracs"]), self.sha)
        self.assertEqual((errors, len(stale)), ([], 1))

    def test_tiny_file_below_rename_threshold_is_found(self):
        old = "src/main/java/sciens/cyrodracs/camera/A.java"
        self.write(old, "package sciens.cyrodracs.camera;\nclass A{}\n")
        self.sha = self.commit("tiny")
        new = "photracs/src/main/java/photracs/model/somewhere/deeper/A.java"
        self.move(old, new, package="photracs.model.somewhere.deeper")
        head = self.commit("move tiny")
        self.assertNotIn("R", self.git("diff", "-M30%", "--name-status", self.sha, "HEAD")[:1])
        _, meta, errors, stale = self.run_moved(self.page(old))
        self.assertEqual(meta["covers"]["cyrodracs"], [new])
        self.assertEqual(str(meta["verified"]["cyrodracs"]), head)
        self.assertEqual((errors, stale), ([], []))

    def test_no_move_changes_nothing(self):
        self.write(self.REG, FW + "// edited\n")
        self.commit("edit")
        p = self.page(self.CAM, self.REG)
        before = p.read_text()
        report, _, _, stale = self.run_moved(p)
        self.assertEqual((report, p.read_text(), len(stale)), ([], before, 1))


if __name__ == "__main__":
    unittest.main(verbosity=1)
