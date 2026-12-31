"""使用 UTF-8 JSON 文件保存和读取成绩。"""

import json
from pathlib import Path

from .models import Student


def load_students(file_path: str | Path) -> list[Student]:
    path = Path(file_path)
    if not path.exists():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"数据文件格式错误：{path}") from exc
    if not isinstance(data, list):
        raise ValueError("数据文件顶层必须是学生数组")
    return [Student.from_dict(item) for item in data]


def save_students(file_path: str | Path, students) -> None:
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    data = [student.to_dict() for student in students]
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(
        json.dumps(data, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    temporary.replace(path)
