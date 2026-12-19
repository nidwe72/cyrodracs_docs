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


class CrossRepoMoveTest(unittest.TestCase):
    """--moved across repos (repo split phase E4): cyrodracs:photracs/... -> photracs:..."""

    APP = "photracs/src/main/java/photracs/model/Camera.java"
    APP_NEW = "src/main/java/photracs/model/Camera.java"
    REG = "src/main/java/sciens/cyrodracs/appconfig/Registry.java"
    CAM = JAVA.replace("sciens.cyrodracs.camera", "photracs.model")

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.ws = Path(self.tmp.name)
        for repo in ("cyrodracs", "photracs"):
            (self.ws / repo).mkdir()
            self.git(repo, "init", "-q", "-b", "main")
            self.git(repo, "config", "user.email", "t@example.invalid")
            self.git(repo, "config", "user.name", "t")
        self.write("cyrodracs", self.REG, FW)
        self.write("cyrodracs", self.APP, self.CAM)
        self.write("cyrodracs", "photracs/src/main/java/photracs/model/Lens.java", OTHER)
        self.sha = self.commit("cyrodracs", "start")
        self._old_ws = check_drift.WORKSPACE
        check_drift.WORKSPACE = self.ws

    def tearDown(self):
        check_drift.WORKSPACE = self._old_ws
        self.tmp.cleanup()

    def git(self, repo: str, *args: str) -> str:
        return subprocess.run(["git", "-C", str(self.ws / repo), *args], check=True,
                              capture_output=True, text=True).stdout.strip()

    def write(self, repo: str, rel: str, text: str) -> None:
        f = self.ws / repo / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(text, encoding="utf-8")

    def commit(self, repo: str, msg: str) -> str:
        self.git(repo, "add", "-A")
        self.git(repo, "commit", "-q", "-m", msg)
        return self.git(repo, "rev-parse", "--short", "HEAD")

    def split(self, cam: str | None = None) -> tuple[str, str]:
        """Import photracs/ into the photracs repo, then remove it from cyrodracs."""
        self.write("photracs", self.APP_NEW, cam if cam is not None else self.CAM)
        self.write("photracs", "src/main/java/photracs/model/Lens.java", OTHER)
        imported = self.commit("photracs", "import")
        self.git("cyrodracs", "rm", "-q", "-r", "photracs")
        return imported, self.commit("cyrodracs", "app moved")

    def page(self, *covers: str) -> Path:
        cov = "  cyrodracs:\n" + "".join(f"    - {c}\n" for c in covers)
        p = self.ws / "page.md"
        p.write_text(f"---\ncovers:\n{cov}  other:\n    - x\nverified:\n  cyrodracs: {self.sha}\n"
                     "  other: abc1234\n---\n\n# Page\n", encoding="utf-8")
        return p

    def run_moved(self, page: Path):
        report = check_drift.follow_moves(page)
        return report, check_drift.frontmatter.read(page)

    def test_pure_cross_move_goes_to_the_new_repo_and_is_restamped(self):
        head, _ = self.split()
        report, meta = self.run_moved(self.page(self.REG, self.APP))
        self.assertEqual(meta["covers"]["cyrodracs"], [self.REG])
        self.assertEqual(meta["covers"]["photracs"], [self.APP_NEW])
        self.assertEqual(str(meta["verified"]["photracs"]), head)
        self.assertEqual(str(meta["verified"]["cyrodracs"]), self.sha)
        self.assertEqual(meta["covers"]["other"], ["x"])
        self.assertIn("only pure moves into photracs", "\n".join(report))

    def test_folder_moves_across(self):
        head, _ = self.split()
        _, meta = self.run_moved(self.page("photracs/src/main/java/photracs/model", self.REG))
        self.assertEqual(meta["covers"]["photracs"], ["src/main/java/photracs/model"])
        self.assertEqual(str(meta["verified"]["photracs"]), head)

    def test_changed_content_gets_the_first_commit_and_stays_stale(self):
        first, _ = self.split(cam=self.CAM.replace("names;", "names2;"))
        self.write("photracs", self.APP_NEW, self.CAM.replace("names;", "names3;"))
        self.commit("photracs", "edit")
        report, meta = self.run_moved(self.page(self.REG, self.APP))
        self.assertEqual(str(meta["verified"]["photracs"]), first)
        self.assertIn("re-read the page", "\n".join(report))
        errors, stale = check_drift.check_page(self.ws / "page.md")
        self.assertEqual([e for e in errors if "verified.other" not in e], [])  # "other" is a stand-in
        self.assertTrue(any("photracs changed" in s for s in stale))

    def test_old_repo_list_emptied_drops_its_verified(self):
        head, _ = self.split()
        _, meta = self.run_moved(self.page(self.APP))
        self.assertNotIn("cyrodracs", meta["covers"])
        self.assertNotIn("cyrodracs", meta["verified"])
        self.assertEqual(str(meta["verified"]["photracs"]), head)

    def test_missing_in_the_new_repo_stays_an_error(self):
        self.git("cyrodracs", "rm", "-q", "-r", "photracs")
        self.commit("cyrodracs", "deleted, never imported")
        self.write("photracs", "README.md", "x\n")
        self.commit("photracs", "empty")
        p = self.page(self.APP)
        before = p.read_text()
        report, _ = self.run_moved(p)
        self.assertEqual(p.read_text(), before)
        self.assertIn("no move found", "\n".join(report))


class SiteTest(unittest.TestCase):
    """--site (repo split F4): the guide pages of another docs site."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.ws = Path(self.tmp.name)
        self.repo = self.ws / "photracs"
        self.repo.mkdir()
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.email", "t@example.invalid")
        self.git("config", "user.name", "t")
        (self.repo / "dev-app.sh").write_text("#!/bin/sh\necho start\n")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "start")
        self.sha = self.git("rev-parse", "--short", "HEAD")
        self.docs = self.ws / "photracs_docs" / "docs"
        (self.docs / "specs").mkdir(parents=True)
        (self.docs / "conf.py").write_text("")
        (self.docs / "index.md").write_text("# Start\n")
        self.page = self.docs / "running.md"
        self.page.write_text(f"---\ncovers:\n  photracs:\n    - dev-app.sh\n"
                             f"verified:\n  photracs: {self.sha}\n---\n\n# Running\n")
        self._saved = (check_drift.WORKSPACE, check_drift.DOCS, check_drift.OWN_SITE,
                       check_drift.SOURCES, sys.argv)
        check_drift.WORKSPACE, check_drift.SOURCES = self.ws, {}

    def tearDown(self):
        (check_drift.WORKSPACE, check_drift.DOCS, check_drift.OWN_SITE,
         check_drift.SOURCES, sys.argv) = self._saved
        self.tmp.cleanup()

    def git(self, *args: str) -> str:
        return subprocess.run(["git", "-C", str(self.repo), *args], check=True,
                              capture_output=True, text=True).stdout.strip()

    def main(self, *args: str) -> int:
        sys.argv = ["check_drift.py", "--site", str(self.docs), *args]
        check_drift.DOCS, check_drift.OWN_SITE = self._saved[1], True
        with open("/dev/null", "w") as null:
            old, sys.stdout = sys.stdout, null
            try:
                return check_drift.main()
            finally:
                sys.stdout = old

    def test_unchanged_page_passes_strict(self):
        self.assertEqual(self.main("--strict"), 0)
        self.assertFalse(check_drift.OWN_SITE)
        self.assertEqual(check_drift.DOCS, self.docs.resolve())

    def test_changed_code_is_stale_and_fails_strict_until_verified(self):
        (self.repo / "dev-app.sh").write_text("#!/bin/sh\necho start twice\n")
        self.git("commit", "-q", "-am", "change")
        self.assertEqual(self.main(), 0)
        self.assertEqual(self.main("--strict"), 1)
        self.assertEqual(self.main("--verified", "running"), 0)
        self.assertIn(f"photracs: {self.git('rev-parse', '--short', 'HEAD')}", self.page.read_text())
        self.assertEqual(self.main("--strict"), 0)

    def test_missing_covered_file_fails(self):
        self.page.write_text(self.page.read_text().replace("dev-app.sh", "gone.sh"))
        self.assertEqual(self.main(), 1)

    def test_folder_without_conf_py_is_refused(self):
        (self.docs / "conf.py").unlink()
        self.assertEqual(self.main(), 2)


if __name__ == "__main__":
    unittest.main(verbosity=1)
