import io
import unittest
from contextlib import redirect_stdout

from grade_manager.cli import print_statistics, print_students, sample_manager


class CliTest(unittest.TestCase):
    def test_demo_output_contains_ranking_and_statistics(self):
        output = io.StringIO()
        with redirect_stdout(output):
            manager = sample_manager()
            print_students(manager)
            print_statistics(manager)
        text = output.getvalue()
        self.assertIn("张晓明", text)
        self.assertIn("学生人数：3", text)
        self.assertIn("程序设计平均分", text)


if __name__ == "__main__":
    unittest.main()
