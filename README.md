# Python 数据分析与 AI 应用作品集

三个由浅入深的项目，覆盖文件自动化、数据分析可视化、大模型 API 应用。
技术栈：Python 3.13+ / pandas / matplotlib / DeepSeek API。

## 项目列表

### 1. 批量重命名工具（`01_批量重命名工具/`）
给一批照片按日期加前缀，支持安全预演和一键回滚。

- **技术点**：os 模块、异常处理、DRY_RUN 预演、幂等、防覆盖、操作日志
- **怎么跑**：`python 01_批量重命名工具/rename.py`（默认 `DRY_RUN=True` 只看不改；确认输出后改成 `False` 真跑）
- **改坏了**：`python 01_批量重命名工具/rollback.py` 一键去掉前缀还原
- **安全五件套**：预演 → 幂等 → 过滤 → 防覆盖 → 日志，跑十遍结果一致

### 2. 学生成绩数据分析（`02_成绩数据分析/`）
读 CSV → 加等级列 → 分组统计 → 三张图 → 人话结论。

- **技术点**：pandas（loc / groupby / apply / value_counts）、matplotlib（柱状图 / 饼图 / 折线图）
- **怎么跑**：`cd 02_成绩数据分析 && python analyze.py`
- **产物**：`scores_report.csv`（带等级）、`analysis_summary.txt`（结论）、`class_avg.png` / `level_pie.png` / `score_trend.png`
- **结果**：12 人平均 77.7，最高 100（小月），优秀 4 / 及格 6 / 不及格 2

### 3. AI 周报生成器（`03_AI周报生成器/`）
把分析结果交给大模型，自动扩写成一份工作周报。

- **技术点**：DeepSeek API、system 人设、环境变量脱敏、写文件读回验证
- **怎么跑**：
  1. 设置环境变量（PowerShell）：`setx DEEPSEEK_API_KEY "你的key"`，重开终端
  2. `cd 03_AI周报生成器 && python weekly_report.py`
- **产物**：`weekly_report.txt`
- **安全**：代码里没有明文 key，全部从环境变量读取

## 运行环境

```bash
pip install -r requirements.txt
```

## 学习资料（`_课程资料/`）

8 节课的讲义、笔记本（语法速查）、错点本（25 条真实踩坑记录）。
