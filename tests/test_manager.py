import unittest

from grade_manager import GradeManager, Student


class GradeManagerTest(unittest.TestCase):
    def setUp(self):
        self.manager = GradeManager([
            Student("01", "张三", {"数学": 80, "英语": 90}),
            Student("02", "李四", {"数学": 70, "英语": 60}),
            Student("03", "张小明", {"数学": 100, "英语": 90}),
        ])

    def test_duplicate_id_is_rejected(self):
        with self.assertRaises(ValueError):
            self.manager.add_student(Student("01", "重复", {"数学": 90}))

    def test_get_and_remove_student(self):
        self.assertEqual(self.manager.get_student("01").name, "张三")
        removed = self.manager.remove_student("01")
        self.assertEqual(removed.name, "张三")
        self.assertEqual(self.manager.statistics()["count"], 2)

    def test_missing_student_raises_key_error(self):
        with self.assertRaises(KeyError):
            self.manager.get_student("99")
        with self.assertRaises(KeyError):
            self.manager.remove_student("99")

    def test_update_scores_keeps_other_courses(self):
        student = self.manager.update_scores("01", {"数学": 95})
        self.assertEqual(student.scores, {"数学": 95, "英语": 90})

    def test_invalid_update_does_not_change_original(self):
        with self.assertRaises(ValueError):
            self.manager.update_scores("01", {"数学": 120})
        self.assertEqual(self.manager.get_student("01").scores["数学"], 80)

    def test_search_by_name(self):
        result = self.manager.search_by_name("张")
        self.assertEqual([s.student_id for s in result], ["01", "03"])

    def test_ranking_is_sorted_by_average(self):
        self.assertEqual([s.student_id for s in self.manager.ranking()], ["03", "01", "02"])

    def test_statistics(self):
        stats = self.manager.statistics()
        self.assertEqual(stats["count"], 3)
        self.assertAlmostEqual(stats["overall_average"], 245 / 3)
        self.assertEqual(stats["pass_rate"], 100)
        self.assertEqual(stats["highest"].student_id, "03")
        self.assertAlmostEqual(stats["course_averages"]["数学"], 250 / 3)

    def test_empty_statistics(self):
        stats = GradeManager().statistics()
        self.assertEqual(stats["count"], 0)
        self.assertIsNone(stats["highest"])
        self.assertEqual(stats["course_averages"], {})


if __name__ == "__main__":
    unittest.main()
