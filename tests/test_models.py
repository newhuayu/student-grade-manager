import unittest

from grade_manager.models import Student


class StudentTest(unittest.TestCase):
    def setUp(self):
        self.student = Student("01", "刘同学", {"数学": 80, "英语": 90})

    def test_total_and_average(self):
        self.assertEqual(self.student.total, 170)
        self.assertEqual(self.student.average, 85)
        self.assertEqual(self.student.level, "良好")

    def test_levels(self):
        cases = [(95, "优秀"), (85, "良好"), (75, "中等"), (60, "及格"), (59, "不及格")]
        for score, expected in cases:
            with self.subTest(score=score):
                self.assertEqual(Student("01", "测试", {"数学": score}).level, expected)

    def test_empty_id_or_name_is_rejected(self):
        with self.assertRaises(ValueError):
            Student(" ", "测试", {"数学": 80})
        with self.assertRaises(ValueError):
            Student("01", "", {"数学": 80})

    def test_empty_scores_are_rejected(self):
        with self.assertRaises(ValueError):
            Student("01", "测试", {})

    def test_score_out_of_range_is_rejected(self):
        for score in (-1, 101):
            with self.subTest(score=score), self.assertRaises(ValueError):
                Student("01", "测试", {"数学": score})

    def test_non_number_score_is_rejected(self):
        with self.assertRaises(ValueError):
            Student("01", "测试", {"数学": "90"})

    def test_dict_round_trip(self):
        restored = Student.from_dict(self.student.to_dict())
        self.assertEqual(restored, self.student)


if __name__ == "__main__":
    unittest.main()
