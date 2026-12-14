"""Run with python3 -B -m unittest discover -s tools from the project directory."""

import contextlib
import io
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch
from zipfile import ZipFile

import package_skill as pkg


class PackageTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.dest = self.root / "out"
        self.src = self.root / "skills" / pkg.SOURCE.name
        shutil.copytree(pkg.SOURCE, self.src)
        redirect = patch.object(pkg, "SOURCE", self.src)
        redirect.start()
        self.addCleanup(redirect.stop)

    def edit(self, filename, old, new):
        path = self.src / filename
        source = path.read_text(encoding="utf-8")
        self.assertIn(old, source)
        path.write_text(source.replace(old, new, 1), encoding="utf-8")

    def build(self, dest):
        with contextlib.redirect_stdout(io.StringIO()):
            pkg.build(dest)
        result, = dest.glob("*.zip")
        return result

    def reject(self):
        with self.assertRaises(ValueError):
            self.build(self.dest)
        self.assertFalse(list(self.dest.glob("*.zip")))

    def test_portability(self):
        (self.src / "private-note.txt").write_text("test-only")
        (self.src / "references" / "extra.md").write_text("not for export")
        a = self.build(self.dest)
        b = self.build(self.root / "out 2")
        self.assertEqual(a.read_bytes(), b.read_bytes())
        self.assertEqual(a, self.build(self.dest))
        with ZipFile(a) as z:
            self.assertIsNone(z.testzip())
            self.assertEqual(z.namelist(), [self.src.name + "/" + f for f in pkg.FILES])
            for name in pkg.FILES:
                self.assertEqual(z.read(self.src.name + "/" + name),
                                 (self.src / name).read_text(encoding="utf-8").encode())

    def test_prevent_overwrite(self):
        archive = self.build(self.dest)
        original = archive.read_bytes()
        self.edit("references/intent.md", "# ", "# v ")
        with self.assertRaises(FileExistsError):
            self.build(self.dest)
        self.assertEqual(archive.read_bytes(), original)

    def test_missing_reference_file(self):
        (self.src / "references/diagnosis.md").unlink()
        self.reject()

    def test_escaped_reference(self):
        self.edit("SKILL.md", "references/intent.md", "references/../intent.md")
        self.reject()

    def test_linked_reference(self):
        page = self.src / "references/director.md"
        copied = self.root / "elsewhere.md"
        page.rename(copied)
        page.symlink_to(copied)
        self.reject()

    def test_empty_page(self):
        (self.src / "references/rewrite.md").write_text(" \n")
        self.reject()

    def test_wrong_name(self):
        self.edit("SKILL.md", "name: fuyao-storyflow", "name: different-skill")
        self.reject()

    def test_unclosed_header(self):
        self.edit("SKILL.md", "\n---\n\n# ", "\n\n# ")
        self.reject()

    def test_missing_description(self):
        self.edit("SKILL.md", "\ndescription:", "\nother:")
        self.reject()

    def test_wrong_default_invocation(self):
        self.edit("agents/openai.yaml", "$fuyao-storyflow", "$fuyao-storyflow-other")
        self.reject()

    def test_unlinked_local_note(self):
        self.edit("references/intent.md", "# ", "[note](../draft.md)\n\n# ")
        self.reject()


if __name__ == "__main__":
    unittest.main()
