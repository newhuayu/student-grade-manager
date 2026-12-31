"""成绩管理业务逻辑，与输入输出方式分离。"""

from .models import Student


class GradeManager:
    def __init__(self, students=None):
        self._students = {}
        for student in students or []:
            self.add_student(student)

    def add_student(self, student: Student) -> None:
        if student.student_id in self._students:
            raise ValueError(f"学号{student.student_id}已存在")
        self._students[student.student_id] = student

    def get_student(self, student_id: str) -> Student:
        try:
            return self._students[student_id]
        except KeyError as exc:
            raise KeyError(f"未找到学号为{student_id}的学生") from exc

    def remove_student(self, student_id: str) -> Student:
        self.get_student(student_id)
        return self._students.pop(student_id)

    def update_scores(self, student_id: str, scores: dict[str, float]) -> Student:
        student = self.get_student(student_id)
        merged = {**student.scores, **scores}
        student.scores = Student(student_id, student.name, merged).scores
        return student

    def list_students(self) -> list[Student]:
        return sorted(self._students.values(), key=lambda item: item.student_id)

    def search_by_name(self, keyword: str) -> list[Student]:
        keyword = keyword.strip()
        return [s for s in self.list_students() if keyword in s.name]

    def ranking(self) -> list[Student]:
        return sorted(
            self._students.values(),
            key=lambda item: (-item.average, item.student_id),
        )

    def statistics(self) -> dict:
        students = self.list_students()
        if not students:
            return {
                "count": 0,
                "overall_average": 0.0,
                "pass_rate": 0.0,
                "highest": None,
                "lowest": None,
                "course_averages": {},
            }
        courses = {}
        for student in students:
            for course, score in student.scores.items():
                courses.setdefault(course, []).append(score)
        return {
            "count": len(students),
            "overall_average": sum(s.average for s in students) / len(students),
            "pass_rate": sum(s.average >= 60 for s in students) / len(students) * 100,
            "highest": self.ranking()[0],
            "lowest": self.ranking()[-1],
            "course_averages": {
                course: sum(scores) / len(scores)
                for course, scores in sorted(courses.items())
            },
        }
