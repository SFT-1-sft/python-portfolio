# 第 5 课 · pandas 入门（求职技能的主菜）

> 前置：第 1-4 课全过了。这课开始进入"求职作品集"主线。
> 环境已就绪：你的虚拟环境 `D:/xuexi/.venv` 里已经装好 pandas 3.1.1 + numpy 2.4.6（我装好了，你直接用）。
> 数据文件：`python-learning/scores.csv`（12 行，三列：name, class, score）。
> 运行方式：用你 VS Code 里那个虚拟环境的解释器跑，代码文件放在 python-learning/ 目录下。

## 0. 运行前必看

```python
import pandas as pd
print(pd.__version__)     # 3.1.1
```

如果报 `ModuleNotFoundError`，说明 VS Code 选的解释器不是 `D:/xuexi/.venv/Scripts/python.exe`——右下角切换一下。

## 1. DataFrame：一张表，就是你熟悉的列表套字典

```python
import pandas as pd

df = pd.read_csv("scores.csv", encoding="utf-8-sig")
print(df)
```

`encoding="utf-8-sig"` 是为了兼容 Excel 另存的 CSV（带 BOM 头），以后读中文 CSV 一律写它。

你会看到一张整齐的表格。三个高频查看方法：

```python
df.head(3)      # 前 3 行
df.shape        # (12, 3)：12 行 3 列
df.columns      # 列名：Index(['name','class','score'], dtype='object')
df["name"]      # 取一列（Series）
```

**DataFrame 和你第 2 课学的"列表装字典"是亲兄弟**：`df["name"]` 就是从每行字典里取 `name` 字段。你那天的练习 3 其实已经在手写 pandas 的功能了。

## 2. 筛选：把满足条件的行挑出来

```python
df[df["score"] >= 90]               # 所有 90 分以上的行
df[df["class"] == "A班"]            # A 班的行
df[(df["score"] >= 60) & (df["score"] < 90)]   # 60-89 分，注意用 & 不用 and，括号不能省
```

第 2 课你写 `if p["score"] >= 60: passed.append(p["name"])`——pandas 里这一整坨就是一行 `df[df["score"] >= 60]`。**这就是pandas值钱的地方：把循环变成一行声明。**

## 3. 统计：一行出结论

```python
df["score"].mean()      # 平均分
df["score"].max()       # 最高分
df["score"].min()       # 最低分
df["score"].sum()       # 总分
df.describe()           #  count/mean/std/min/25%/50%/75%/max 一次性全给
```

## 4. groupby：分组统计，面试高频

```python
df.groupby("class")["score"].mean()
```

一行算出每个班的平均分。等价的纯 Python 写法要写好几行循环加字典——**面试官问你"会不会 pandas"，其实就是看你能不能把循环变成这种一行**。

## 5. 加一列 / 改一列

```python
df["及格"] = df["score"] >= 60         # 新列是布尔值 True/False
df["等级"] = df["score"].apply(
    lambda s: "优秀" if s >= 90 else ("及格" if s >= 60 else "不及格")
)
```

`apply` 就是"对每个元素跑一遍函数"——**它就是你第 2 课的 for 循环**。`lambda` 是临时写的匿名小函数，写熟了非常顺手。

## 6. 排序和保存结果

```python
result = df.sort_values("score", ascending=False)   # 按分数降序
result.to_csv("result_pandas.csv", index=False, encoding="utf-8-sig")
```

- `index=False`：不要把行号写进文件（面试作品集里这种小细节很加分）
- `encoding="utf-8-sig"`：保证你用 Excel 打开中文不乱码

---

## ✏️ 课后练习（用 scores.csv 做）

**练习 1**：读 `scores.csv`，打印：总行数、所有列的名字、前 3 行。

**练习 2**：筛选出不及格（<60）的人，打印他们的姓名和分数（只显示这两列：`df.loc[df["score"]<60, ["name","score"]]`）。

**练习 3**：算出每个班的平均分，按平均分从高到低排序打印（提示：`groupby(...).mean().sort_values("score", ascending=False)`）。

**练习 4（主菜，作品集雏形）**：
1. 给 df 加一列 `等级`，规则：≥90 优秀，60-89 及格，<60 不及格（用 `apply` + `lambda`）
2. 统计每个等级的人数（提示：`df["等级"].value_counts()`）
3. 把带等级的完整表格保存到 `score_report.csv`
4. 打印一句人话总结，比如：`共 12 人，平均分 77.2，最高分 100（小月），优秀 4 人`

**交作业照例：代码 + 运行结果 + score_report.csv 的前 5 行内容。**

> 做完练习 4，你就有了一个**能写进简历的数据分析小项目**：读数据 → 加工 → 统计 → 导出报告。后面加个可视化图表，它就成了作品集项目 2 的雏形。
