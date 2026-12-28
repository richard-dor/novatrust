import hashlib
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import package as site


class PackageTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.out = self.root / "_pages"
        self.source = self.root / site.SOURCE
        self.approval = self.root / site.APPROVAL
        self.approval.parent.mkdir(parents=True)
        self.source.parent.mkdir(parents=True)
        self.source.write_text("<!doctype html>" + " ".join(f"M{i:02d}" for i in range(1, 28)))
        self.approve()

    def approve(self):
        self.approval.write_text(hashlib.sha256(self.source.read_bytes()).hexdigest())

    def reject(self, reason):
        with self.assertRaisesRegex(ValueError, reason):
            site.package(self.root, self.out)
        self.assertFalse(self.out.exists())

    def test_exact_bytes_only(self):
        (self.source.parent / "extra.txt").write_text("exclude me")
        site.package(self.root, self.out)
        self.assertEqual(list(self.out.iterdir()), [self.out / "index.html"])
        self.assertEqual((self.out / "index.html").read_bytes(), self.source.read_bytes())

    def test_hold(self):
        self.approval.write_text("HOLD")
        self.reject("No approved")

    def test_tamper(self):
        self.source.write_text("changed")
        self.reject("differs")

    def test_incomplete(self):
        self.source.write_text(self.source.read_text().replace("M27", "M270"))
        self.approve()
        self.reject("Missing module identifier M27")

    def test_old_blob_even_if_approved(self):
        data = self.source.read_bytes()
        old = hashlib.sha256(data).hexdigest()
        with patch.object(site, "OLD_SHA256", old):
            self.reject("Pre-Phase B")

    def test_symlink(self):
        self.source.unlink()
        self.source.symlink_to(self.approval)
        self.reject("Symlinks")

    def test_stale_output(self):
        self.out.mkdir()
        with self.assertRaises(FileExistsError):
            site.package(self.root, self.out)
