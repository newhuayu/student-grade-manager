# 学生成绩管理系统（student-grade-manager）

一个使用 Python 标准库开发的命令行学生成绩管理系统，支持学生成绩录入、查询、修改、删除、平均分排名和班级统计。项目使用 JSON 文件持久化数据，业务逻辑与命令行界面分离，并配有单元测试和 GitHub Actions 持续集成。

## 功能特性

- 学生信息与多门课程成绩管理
- 学号唯一性校验，成绩范围限定为 0～100 分
- 自动计算总分、平均分、等级和及格率
- 按平均分生成排行榜，统计各科平均分
- UTF-8 JSON 数据保存，中文姓名不会乱码
- 内置演示数据，不安装第三方依赖即可体验

## 运行环境

- Python 3.10 或更高版本
- Windows、macOS、Linux 均可运行
- 无第三方依赖，不需要单独安装软件包

本项目规模较小，使用 Python 自带的 `unittest` 和命令行模块即可满足需求，因此没有引入 Maven、npm 等额外构建工具。

## 安装与运行

```bash
git clone https://github.com/newhuayu/student-grade-manager.git
cd student-grade-manager
python --version
```

查看内置示例（不会写入数据文件）：

```bash
python -m grade_manager --demo
```

进入交互式管理界面：

```bash
python -m grade_manager
```

程序默认把数据保存到 `data/students.json`。也可以通过 `--data` 指定其他文件：

```bash
python -m grade_manager --data data/my_class.json
```

## 使用说明

交互菜单提供六个功能：录入学生、成绩排行、按学号查询、修改成绩、删除学生和统计分析。录入成绩时依次输入课程名和分数，课程名留空表示输入结束。每次新增、修改或删除后程序立即保存，选择“0”退出时也会再次保存。

示例输出：

```text
===== 学生成绩排行榜（示例数据） =====
排名  学号        姓名        总分    平均分    等级
----------------------------------------------------------
1    20240101  张晓明      361.0     90.25    优秀
2    20240102  李晓雨      334.0     83.50    良好
3    20240103  王志远      284.0     71.00    中等

===== 成绩统计 =====
学生人数：3
班级总平均分：81.58
及格率：100.0%
```

## 自动化测试

在项目根目录运行：

```bash
python -m unittest discover -s tests -v
```

测试覆盖数据校验、增删改查、排名统计、中文 JSON 持久化、异常文件处理和命令行输出。GitHub Actions 会在 Python 3.10、3.11、3.12、3.13 环境中重复执行同一套测试。

## 项目结构

```text
student-grade-manager/
├── grade_manager/          # 数据模型、业务逻辑、存储和命令行界面
├── tests/                  # unittest 自动化测试
├── data/                   # 本地运行数据目录（数据文件不提交）
├── .github/workflows/      # GitHub Actions 配置
├── LICENSE                 # MIT 许可证
├── CONTRIBUTING.md         # 贡献指南
└── README.md
```

## 开源许可证

项目采用 [MIT License](LICENSE)。在保留版权和许可证声明的前提下，可以自由使用、修改、分发及用于商业用途。

## 参与贡献

欢迎提交 Issue 和 Pull Request。开始前请先阅读 [CONTRIBUTING.md](CONTRIBUTING.md)。
