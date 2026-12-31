"""学生成绩管理系统核心包。"""

from .manager import GradeManager
from .models import Student

__all__ = ["GradeManager", "Student"]
__version__ = "1.0.0"
