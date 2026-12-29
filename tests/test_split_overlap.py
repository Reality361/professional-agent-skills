"""Exercise the CSV script's command-line interface and read errors."""

from contextlib import redirect_stderr, redirect_stdout
import importlib.util
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

SCRIPT = (
    Path(__file__).resolve().parents[1]
    / "skills" / "dataset-validation" / "scripts" / "check_split_overlap.py"
)


class SplitOverlapTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory(prefix="PAS 样本 ")
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.train = self.write("training split.csv", "entity_id,label\nalpha,0\n")
        self.test = self.write("holdout.csv", "label,entity_id\n1,beta\n")

    def write(self, name, content, encoding="utf-8"):
        path = self.root / name
        path.write_bytes(content.encode(encoding))
        return path

    def run_checker(self, *files, key="entity_id"):
        return subprocess.run(
            [sys.executable, "-B", str(SCRIPT), "--key", key, *map(str, files)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=20,
            check=False,
        )

    def test_clean_splits_accept_utf8_bom_quoted_values_and_reordered_headers(self):
        train = self.write("训练 split.csv", 'entity_id,label\r\n"客户,一",0\r\n', "utf-8-sig")
        result = self.run_checker(train, self.test)
        self.assertEqual(result.returncode, 0, result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["schema_version"], 1)
        self.assertFalse(payload["overlap"])
        self.assertEqual(payload["pairs"], [{"left": 1, "right": 2, "shared_keys": 0}])
        self.assertNotIn("客户", result.stdout)

    def test_reports_all_pairs_and_counts_within_split_duplicates(self):
        train = self.write("train.csv", "entity_id\nalpha\nalpha\nbeta\n")
        validation = self.write("validation.csv", "entity_id\nalpha\nALPHA\n")
        result = self.run_checker(train, validation, self.test)
        self.assertEqual(result.returncode, 1, result.stderr)
        payload = json.loads(result.stdout)
        self.assertTrue(payload["overlap"])
        self.assertEqual(
            payload["splits"][0],
            {"split": 1, "rows": 3, "unique_keys": 2, "duplicate_rows": 1},
        )
        self.assertEqual(payload["splits"][1]["unique_keys"], 2)
        self.assertEqual(
            payload["pairs"],
            [
                {"left": 1, "right": 2, "shared_keys": 1},
                {"left": 1, "right": 3, "shared_keys": 1},
                {"left": 2, "right": 3, "shared_keys": 0},
            ],
        )

    def test_rejects_missing_columns_bad_rows_empty_splits_and_malformed_csv(self):
        for content, expected in (
            ("other,label\nalpha,0\n", "key column missing"),
            ("entity_id,entity_id\nalpha,beta\n", "duplicate column names"),
            ("entity_id, \nalpha,0\n", "missing or blank column names"),
            ("entity_id,label\nalpha\n", "wrong column count"),
            ("entity_id,label\n   ,0\n", "blank key"),
            ("entity_id,label\n", "split is empty"),
            ('entity_id,label\n"alpha,0\n', "malformed CSV"),
        ):
            with self.subTest(expected=expected):
                malformed = self.write("bad.csv", content)
                result = self.run_checker(self.train, malformed)
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, "")
                self.assertIn("Split 2:", result.stderr)
                self.assertIn(expected, result.stderr)

    def test_rejects_bad_encoding_without_echoing_source(self):
        path = self.root / "bad encoding.csv"
        path.write_bytes(b"entity_id\nsecret-value\xff\n")
        result = self.run_checker(self.train, path)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertIn("invalid UTF-8", result.stderr)
        self.assertNotIn("secret-value", result.stderr)

    def test_rejects_missing_directory_and_duplicate_paths(self):
        for path, expected in (
            (self.root / "missing.csv", "expected a readable regular file"),
            (self.root, "expected a readable regular file"),
            (self.train, "split file was already supplied"),
        ):
            with self.subTest(path=path.name):
                result = self.run_checker(self.train, path)
                self.assertEqual(result.returncode, 2)
                self.assertIn(expected, result.stderr)

    def test_rejects_incomplete_arguments(self):
        for files, key in (((self.train,), "entity_id"), ((self.train, self.test), "  ")):
            with self.subTest(files=files, key=key):
                result = self.run_checker(*files, key=key)
                self.assertEqual(result.returncode, 2)
                self.assertIn("at least two files", result.stderr)

    def test_read_permission_failure_has_no_path_or_report(self):
        spec = importlib.util.spec_from_file_location("check_split_overlap", SCRIPT)
        checker = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(checker)
        out, err = io.StringIO(), io.StringIO()
        with (
            mock.patch.object(Path, "open", side_effect=PermissionError("sensitive path")),
            redirect_stdout(out),
            redirect_stderr(err),
        ):
            status = checker.main(["--key", "entity_id", str(self.train), str(self.test)])
        self.assertEqual(status, 2)
        self.assertEqual(out.getvalue(), "")
        self.assertEqual(err.getvalue(), "Split 1: permission denied\n")


if __name__ == "__main__":
    unittest.main()
