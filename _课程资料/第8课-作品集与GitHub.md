# 第 8 课 · 作品集成型：整理 + 脱敏 + GitHub（求职敲门砖）

> 前置：第 1-7 课通关。你手里已经有三个真项目了，这一课不教新语法，教的是**把它们变成面试官看得懂、点得开、信得过的东西**。
> 一句话概括这课：**代码是你的内功，README 和 GitHub 是你的门面。** 内功再强，门面没搭好，面试官根本不会点进来。

---

## 0. 先看你的现状（问题比想象的多）

我看了 `python-learning/` 目录，现在是这样：

```
analysis_summary.txt      class_count.png       core_with_comments.csv
level_pie.png             pandas_exercises_加餐/ rename_log.txt
score_trend.png           score_with_comments.csv scores.csv
scores_report.csv         students.txt          weekly_report.txt
学习总计划.md 笔记本.md 错点本.md 第1课...第7课... 拆解指南... 骨架.py... 练习目录/
```

三个毛病：
1. **成品和草稿混在一起**——面试官打开仓库，先看到 7 个课程 md、拆解指南、骨架文件，真正的成品被埋在底下
2. **有垃圾文件**——`core_with_comments.csv`（拼错的文件名，正确是 score）、`class_count.png`（练习要求叫 class_avg）、`pandas_exercises_加餐/`（放弃的空目录）
3. **key 还硬编码在代码里**——这是最严重的，传上去就是公开送钱

这一课就干三件事：**清理 → 脱敏 → 上传**。

---

## 1. 设计目录结构（作品集长什么样）

目标结构，把成品按三个项目归类：

```
python-learning/                    ← 仓库根目录
├── README.md                       ← 门面，本课第 3 节写
├── .gitignore                      ← 过滤敏感文件，本课第 2 节写
├── requirements.txt                ← 依赖清单，让面试官能一键装环境
├── 01_批量重命名工具/
│   ├── rename.py                   ← 主脚本（DRY_RUN / 幂等 / 防覆盖 / 日志）
│   ├── rollback.py                 ← 回滚脚本
│   └── 测试截图.png                ← 可选：预演/日志的截图
├── 02_成绩数据分析/
│   ├── analyze.py                  ← 第 5+6 课合并的完整分析脚本
│   ├── scores.csv                  ← 源数据
│   ├── scores_report.csv           ← 带等级的分析结果
│   ├── score_with_comments.csv     ← 带 AI 评语的结果
│   ├── class_avg.png               ← 各班平均分柱状图
│   ├── level_pie.png               ← 等级分布饼图
│   ├── score_trend.png             ← 分数折线图
│   └── analysis_summary.txt        ← 人话结论
├── 03_AI周报生成器/
│   ├── weekly_report.py            ← 读 summary → 调 API → 存 txt
│   └── weekly_report.txt           ← 生成的周报成品
└── _课程资料/                       ← 不上传也行，上传就放这
    ├── 笔记本.md
    ├── 错点本.md
    └── 第1课...第7课.md
```

要点：**一个项目一个文件夹，名字带序号**。面试官点开 `01_`、`02_`、`03_` 就知道你有三个项目，而不是一堆散文件。

**动手前先确认**：这些文件都在你自己的项目工作区里，整理前先跟我说一声，我可以帮你写整理脚本；你要自己动手也行，但**先备份一份**（`cp -r python-learning python-learning_bak`），万一移错能退回来。

---

## 2. key 脱敏：把密码从代码里挪出去（最重要的一节）

### 为什么必须做

你的 key 已经在对话里出现 4 次，而且**是同一个 key 一直没吊销**。现在要传 GitHub——那是个公开网站，全世界的爬虫都在扫 `sk-` 开头的字符串。别人扫到就能拿你的余额去调 API，账单算你的。

**脱敏 = 让代码里再也看不到 key 本身，只看到"去某个地方取 key"的指令。**

### 做法：环境变量

**第 1 步**：在系统里设置一个环境变量（key 存在系统里，不写在任何代码文件里）

用 PowerShell 执行（永久生效，重开终端后可用）：

```powershell
setx DEEPSEEK_API_KEY "你的新key"
```

> 注意：这里的 `"你的新key"` 换成你**吊销旧 key 后重新生成**的那个。别用旧的。

**第 2 步**：改代码，从环境变量读 key

```python
import os
from openai import OpenAI

api_key = os.environ.get("DEEPSEEK_API_KEY")   # 从环境变量取，代码里没有明文
if not api_key:                                 # 没设置就明确报错，别让它悄悄跑
    raise ValueError("请先设置环境变量 DEEPSEEK_API_KEY")

client = OpenAI(api_key=api_key, base_url="https://api.deepseek.com")
```

以后 `weekly_report.py`、`score_with_comments` 那段、`ask()` 函数，全改成这个开头。**VS Code 里改完要重开终端**，环境变量才生效。

### 兜底：.gitignore

万一哪天手滑把 key 写进某个文件，`.gitignore` 能让 git 不上传它。在仓库根目录建一个文件叫 `.gitignore`，内容：

```
# 环境变量和密钥
.env
*.key
secrets.txt
*api_key*.txt

# Python 缓存和虚拟环境
__pycache__/
*.pyc
.venv/

# 垃圾/临时文件
core_with_comments.csv
pandas_exercises_加餐/
```

**上传前务必自查一遍**，确认仓库里没有明文 key：

```bash
grep -rn "sk-" . --exclude-dir=.git
```

输出为空才安全。这一步漏了，前面全白做。

---

## 3. README：门面怎么写（面试官只看这一页）

README.md 是别人点进你仓库看到的第一屏，也是面试官判断"这人有没有料"的依据。三段就够：

```markdown
# Python 数据分析与 AI 应用作品集

简介：3 个项目，覆盖文件自动化、数据分析可视化、大模型 API 应用。

## 项目列表

### 1. 批量重命名工具
- **解决什么问题**：批量给文件加日期前缀、安全回滚
- **技术点**：os 模块、异常处理、DRY_RUN 预演、幂等、防覆盖、操作日志
- **怎么跑**：`python 01_批量重命名工具/rename.py`（DRY_RUN=True 先看预演）
- **亮点**：批量脚本五件套，跑十遍结果一致，改坏了能一键回滚

### 2. 学生成绩数据分析
- **解决什么问题**：读 CSV → 清洗 → 分组统计 → 三张图 → 人话结论
- **技术点**：pandas（loc / groupby / apply）、matplotlib（柱/饼/折线）
- **怎么跑**：`python 02_成绩数据分析/analyze.py`
- **结果**：12 人平均 77.7，输出 class_avg.png / level_pie.png / score_trend.png

### 3. AI 周报生成器
- **解决什么问题**：把分析结果交给大模型，自动扩写成工作周报
- **技术点**：DeepSeek API、system 人设、批量调用、环境变量脱敏
- **怎么跑**：先 `setx DEEPSEEK_API_KEY "你的key"`，再 `python 03_AI周报生成器/weekly_report.py`
- **结果**：weekly_report.txt

## 运行环境
- Python 3.13+
- 依赖见 requirements.txt：`pip install -r requirements.txt`
```

**写 README 的心法**：面试官不会逐行读你的代码，他扫的是"解决什么问题 + 技术点 + 结果"。**把亮点写到他眼睛会停的地方**。

顺手建 `requirements.txt`：

```
pandas
matplotlib
openai
```

---

## 4. 上传 GitHub（最后一步）

你机器上的 git 已经装好（2.55），user 也配过了（`sft`）。仓库还没建，按这个顺序：

**第 1 步：在 GitHub 网页上建空仓库**
- 打开 github.com → New repository
- 名字随意，比如 `python-portfolio`
- **不要勾选** "Add a README file"（我们本地已经有了，勾选会冲突）
- 创建后复制那串 HTTPS 地址

**第 2 步：本地初始化并上传**（在 `python-learning/` 目录下执行）

```bash
git init                          # 初始化仓库
git add .                         # 把所有文件加入暂存区
git commit -m "作品集初版：三个数据分析与 AI 项目"   # 提交
git remote add origin https://github.com/你的用户名/python-portfolio.git   # 连远程仓库
git branch -M main                # 主分支改名为 main
git push -u origin main           # 推送
```

**第 3 步：验证**
- 刷新 GitHub 页面，看到三个项目文件夹 + README 渲染出来 = 成功
- 点开 README，检查图片链接能不能显示

### 三条纪律

1. **每次改动后 `git add .` → `git commit -m "说清楚改了啥"` → `git push`**，别攒一堆改动一起传
2. **commit 信息写人话**，别写 `update`、`fix`——三个月后你自己都看不懂
3. **传之前跑一遍 `grep -rn "sk-" . --exclude-dir=.git`**，永远确认没有明文 key

---

## ✏️ 课后练习（这课的作业 = 把作品集真搭起来）

按顺序做，**每一步都贴证据**：

1. **清理**：删掉 `core_with_comments.csv`、`class_count.png`、`pandas_exercises_加餐/`；贴清理后的目录列表
2. **脱敏**：吊销旧 key、生成新 key、设环境变量、改一个脚本用 `os.environ.get` 读 key；贴改后的代码（key 那行显示 `"从环境变量读取"`，值别贴）和 `grep -rn "sk-" . --exclude-dir=.git` 的输出
3. **整理目录**：按第 1 节的结构建三个项目文件夹、把文件移进去；贴 `find . -type f | sort` 或 `ls -R` 的输出
4. **README + requirements**：写出来；贴内容
5. **上传**：建 GitHub 仓库、跑那 6 条 git 命令；贴仓库链接

五样齐了，**第 8 课通关，你的求职作品集正式上线**。

> 之后的方向：作品集有了，下一步是补 SQL 和面试题（对应总计划的求职线），或者往真实业务项目走（爬真实数据 → 分析 → 部署）。到那时候再说。
