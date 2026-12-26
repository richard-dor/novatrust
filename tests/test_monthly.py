import hashlib
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from development.monthly.collect import collect
from novatrust.contracts import DATA, load


class MonthlyTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.data = load(DATA / "orion.json")

    def run_tasks(self):
        return collect(self.data, self.folder)["tasks"]

    def test_repeatable_receipts_and_logs(self):
        first = self.run_tasks()
        self.assertEqual([e["state"] for e in first], ["FILED"] * 4 + ["MISSING"])
        self.assertEqual(first[0]["result"], "FAIL")
        for event in first[:4]:
            raw = (self.folder / event["name"]).read_bytes()
            self.assertEqual(hashlib.sha256(raw).hexdigest(), event["expected_sha256"])
        again = self.run_tasks()
        self.assertEqual([e["state"] for e in again], ["UNCHANGED"] * 4 + ["MISSING"])
        self.assertEqual(again, self.run_tasks())
        self.assertEqual(len(list(self.folder.iterdir())), 6)

    def test_tampering_and_symlinks(self):
        first = self.run_tasks()
        path = self.folder / first[0]["name"]
        path.write_text("altered")
        link = self.folder / "other"
        link.mkdir()
        (link / path.name).symlink_to(path)
        for root in (self.folder, link):
            self.assertEqual(collect(self.data, root)["tasks"][0]["state"], "CONFLICT")
        self.assertEqual(path.read_text(), "altered")

    def test_stale_and_absent(self):
        self.data["evidence"]["E13"]["date"] = "2026-12-14"
        del self.data["evidence"]["E15"]
        self.assertEqual([e["state"] for e in self.run_tasks()],
                         ["FILED", "STALE", "MISSING", "FILED", "MISSING"])

    def test_write_failure_keeps_other_tasks_visible(self):
        from development.monthly.collect import publish

        def fail_one(folder, name, payload):
            if name.startswith("CTL03"):
                raise OSError
            return publish(folder, name, payload)

        with patch("development.monthly.collect.publish", side_effect=fail_one):
            self.assertEqual([e["state"] for e in self.run_tasks()],
                             ["FILED", "WRITE_ERROR", "FILED", "FILED", "MISSING"])

    def test_withdrawn_observations_flag_retained_files(self):
        original = self.run_tasks()
        saved = {self.folder / e["name"]: (self.folder / e["name"]).read_bytes()
                 for e in original[:2]}
        del self.data["evidence"]["E11"]
        self.data["evidence"]["E13"]["date"] = "2026-12-14"
        retry = self.run_tasks()
        self.assertEqual([e["state"] for e in retry[:2]], ["MISSING", "STALE"])
        for prior, event in zip(original[:2], retry[:2]):
            self.assertEqual(event["retained_path"], prior["name"])
            self.assertNotIn("expected_sha256", event)
        for path, content in saved.items():
            self.assertEqual(path.read_bytes(), content)

    def test_missing_input_marks_dangling_link_without_following_it(self):
        name = "CTL10_2026-12-15_E20.json"
        (self.folder / name).symlink_to("absent")
        missing = self.run_tasks()[-1]
        self.assertEqual((missing["state"], missing["retained_path"]), ("MISSING", name))
        self.assertTrue((self.folder / name).is_symlink())

    def test_unreadable_path_does_not_imply_absence(self):
        original = Path.lstat

        def restricted(path):
            if path.name == "CTL10_2026-12-15_E20.json":
                raise PermissionError
            return original(path)

        with patch.object(Path, "lstat", restricted):
            missing = self.run_tasks()[-1]
        self.assertEqual((missing["state"], missing["path_check"]), ("MISSING", "UNAVAILABLE"))
        self.assertNotIn("retained_path", missing)
