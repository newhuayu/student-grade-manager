"""命令行界面：默认进入交互菜单，--demo 用于快速体验。"""

import argparse
from pathlib import Path

from .manager import GradeManager
from .models import Student
from .storage import load_students, save_students

DEFAULT_FILE = Path(__file__).resolve().parent.parent / "data" / "students.json"


def sample_manager() -> GradeManager:
    return GradeManager([
        Student("20240101", "张晓明", {"语文": 86, "数学": 92, "英语": 88, "程序设计": 95}),
        Student("20240102", "李晓雨", {"语文": 78, "数学": 81, "英语": 85, "程序设计": 90}),
        Student("20240103", "王志远", {"语文": 65, "数学": 72, "英语": 68, "程序设计": 79}),
    ])


def print_students(manager: GradeManager) -> None:
    students = manager.ranking()
    if not students:
        print("暂无学生记录。")
        return
    print(f"{'排名':<4}{'学号':<12}{'姓名':<10}{'总分':>8}{'平均分':>10}{'等级':>8}")
    print("-" * 58)
    for rank, student in enumerate(students, 1):
        print(f"{rank:<4}{student.student_id:<12}{student.name:<10}"
              f"{student.total:>8.1f}{student.average:>10.2f}{student.level:>8}")


def print_statistics(manager: GradeManager) -> None:
    stats = manager.statistics()
    print("\n===== 成绩统计 =====")
    print(f"学生人数：{stats['count']}")
    print(f"班级总平均分：{stats['overall_average']:.2f}")
    print(f"及格率：{stats['pass_rate']:.1f}%")
    for course, average in stats["course_averages"].items():
        print(f"{course}平均分：{average:.2f}")


def read_scores() -> dict[str, float]:
    scores = {}
    print("请输入课程和成绩，课程名留空则结束。")
    while True:
        course = input("课程名：").strip()
        if not course:
            break
        scores[course] = float(input("成绩（0-100）："))
    return scores


def interactive(manager: GradeManager, data_file: Path) -> None:
    actions = {
        "1": "录入学生", "2": "成绩排行", "3": "按学号查询",
        "4": "修改成绩", "5": "删除学生", "6": "统计分析", "0": "保存并退出",
    }
    while True:
        print("\n===== 学生成绩管理系统 =====")
        for key, value in actions.items():
            print(f"{key}. {value}")
        choice = input("请选择：").strip()
        try:
            if choice == "0":
                save_students(data_file, manager.list_students())
                print(f"数据已保存到 {data_file}")
                break
            if choice == "1":
                manager.add_student(Student(input("学号："), input("姓名："), read_scores()))
                save_students(data_file, manager.list_students())
                print("录入成功。")
            elif choice == "2":
                print_students(manager)
            elif choice == "3":
                print_students(GradeManager([manager.get_student(input("学号：").strip())]))
            elif choice == "4":
                manager.update_scores(input("学号：").strip(), read_scores())
                save_students(data_file, manager.list_students())
                print("修改成功。")
            elif choice == "5":
                manager.remove_student(input("学号：").strip())
                save_students(data_file, manager.list_students())
                print("删除成功。")
            elif choice == "6":
                print_statistics(manager)
            else:
                print("无效选项，请重新输入。")
        except (ValueError, KeyError) as exc:
            print(f"操作失败：{exc}")


def main() -> None:
    parser = argparse.ArgumentParser(description="学生成绩管理系统")
    parser.add_argument("--demo", action="store_true", help="展示内置示例，不写入数据文件")
    parser.add_argument("--data", type=Path, default=DEFAULT_FILE, help="JSON 数据文件路径")
    args = parser.parse_args()
    if args.demo:
        manager = sample_manager()
        print("===== 学生成绩排行榜（示例数据） =====")
        print_students(manager)
        print_statistics(manager)
        print("\n示例模式不会修改 data/students.json。")
    else:
        interactive(GradeManager(load_students(args.data)), args.data)


if __name__ == "__main__":
    main()
