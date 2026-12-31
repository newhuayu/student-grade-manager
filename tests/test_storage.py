import json
import tempfile
import unittest
from pathlib import Path

from grade_manager.models import Student
from grade_manager.storage import load_students, save_students


class StorageTest(unittest.TestCase):
    def test_missing_file_returns_empty_list(self):
        with tempfile.TemporaryDirectory() as directory:
            self.assertEqual(load_students(Path(directory) / "none.json"), [])

    def test_save_and_load_chinese_data(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "nested" / "students.json"
            original = [Student("01", "刘宏義", {"程序设计": 95})]
            save_students(path, original)
            self.assertEqual(load_students(path), original)
            self.assertIn("刘宏義", path.read_text(encoding="utf-8"))

    def test_invalid_json_raises_value_error(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.json"
            path.write_text("not json", encoding="utf-8")
            with self.assertRaises(ValueError):
                load_students(path)

    def test_non_list_json_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.json"
            path.write_text(json.dumps({"name": "错误格式"}), encoding="utf-8")
            with self.assertRaises(ValueError):
                load_students(path)


if __name__ == "__main__":
    unittest.main()
