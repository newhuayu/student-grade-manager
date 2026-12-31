"""学生成绩的数据模型及输入校验。"""

from dataclasses import dataclass, field


@dataclass
class Student:
    student_id: str
    name: str
    scores: dict[str, float] = field(default_factory=dict)

    def __post_init__(self) -> None:
        self.student_id = self.student_id.strip()
        self.name = self.name.strip()
        if not self.student_id:
            raise ValueError("学号不能为空")
        if not self.name:
            raise ValueError("姓名不能为空")
        if not self.scores:
            raise ValueError("至少需要一门课程成绩")
        checked = {}
        for course, score in self.scores.items():
            course = course.strip()
            if not course:
                raise ValueError("课程名不能为空")
            if isinstance(score, bool) or not isinstance(score, (int, float)):
                raise ValueError(f"{course}成绩必须是数字")
            if not 0 <= score <= 100:
                raise ValueError(f"{course}成绩必须在0到100之间")
            checked[course] = float(score)
        self.scores = checked

    @property
    def total(self) -> float:
        return sum(self.scores.values())

    @property
    def average(self) -> float:
        return self.total / len(self.scores)

    @property
    def level(self) -> str:
        if self.average >= 90:
            return "优秀"
        if self.average >= 80:
            return "良好"
        if self.average >= 70:
            return "中等"
        if self.average >= 60:
            return "及格"
        return "不及格"

    def to_dict(self) -> dict:
        return {
            "student_id": self.student_id,
            "name": self.name,
            "scores": self.scores,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Student":
        return cls(
            student_id=data["student_id"],
            name=data["name"],
            scores=data["scores"],
        )
