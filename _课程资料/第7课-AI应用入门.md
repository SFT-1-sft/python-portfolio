# 第 7 课 · AI 应用入门（作品集项目 3：调大模型 API）

> 前置：第 1-6 课通关。这是作品集第三个项目的起点，也是当下招聘 JD 里出现频率暴涨的技能。
> 本课要花钱：需要一个大模型 API key。**预算 10 元人民币封顶**，够你练几周（具体价格以官网为准，别囤）。

## 0. 准备工作（一次性）

1. 注册 **DeepSeek 开放平台**（platform.deepseek.com，国内直连，不用代理）
2. 充值最低档（10 元）
3. 在"API Keys"页面创建一个 key（一长串字符）
4. 把 key 告诉我？**不要。** key 等同密码。练习阶段写在脚本顶部即可，但**以后传 GitHub 前必须删掉**（错点本见）

## 1. 装 SDK（我来帮你装，或你自己跑一行）

```
pip install openai -i https://pypi.tuna.tsinghua.edu.cn/simple
```

DeepSeek 的接口和 OpenAI 格式兼容，所以用 openai 这个库就能调，不用额外装别的东西。

## 2. 第一段能跑的代码（跑通再往下）

```python
from openai import OpenAI

client = OpenAI(
    api_key="你的key写在这里",
    base_url="https://api.deepseek.com"
)

resp = client.chat.completions.create(
    model="deepseek-chat",
    messages=[
        {"role": "system", "content": "你是一个简洁的助手"},
        {"role": "user", "content": "用一句话介绍什么是 Python"}
    ]
)
print(resp.choices[0].message.content)
```

拆开看结构：
- `client` = 你和 DeepSeek 服务器之间的电话（api_key 是号码，base_url 是总机）
- `messages` = 对话记录，`system` 是设定人设，`user` 是你说的话
- 返回值层层包裹，最终文本在 `resp.choices[0].message.content`——**先照抄跑通，再理解**

## 3. 关键概念：messages 列表

```python
messages = [
    {"role": "system", "content": "你是成绩分析助手，回答不超过两句话"},
    {"role": "user", "content": "12 个学生平均分 77.7，优秀 4 人不及格 2 人，写三句点评"},
]
```

改 `system` 里的内容，同一个模型就能变成翻译、周报生成器、代码讲解员——**"AI 应用"的本质就是：把你业务的上下文塞进 messages，让模型按你的规矩输出**。

## 4. 和 pandas 结合：批量处理（这才是"应用"）

```python
import pandas as pd

df = pd.read_csv("D:/WorkBuddyData/Git/python-learning/scores_report.csv", encoding="utf-8-sig")

def write_comment(name, score, level):
    prompt = f"给名叫{name}的学生写一句评语，成绩{score}分，等级{level}。不超过20个字，语气鼓励。"
    resp = client.chat.completions.create(
        model="deepseek-chat",
        messages=[{"role": "user", "content": prompt}]
    )
    return resp.choices[0].message.content.strip()

df["评语"] = df.apply(lambda row: write_comment(row["name"], row["score"], row["等级"]), axis=1)
print(df[["name", "评语"]])
```

看出这个结构了吗？**`apply` 每行调一次 API**——第 5 课的循环思维 + 第 6 课的数据 + 大模型，三样合体就是一个真·AI 应用。

## 5. 省钱与自保三条

1. **每次调用都花钱**（按 token 计费）。调试时先用短 prompt，别上来就让它写 500 字作文
2. **批量跑之前先跑 1 行**：把 `df.head(1)` 先过一遍，确认输出正常再放全量 12 行
3. **key 泄露 = 别人拿你的钱**。传 GitHub、截图发群前，先把 key 删掉

---

## ✏️ 课后练习

**练习 1**：跑通第 2 节的代码，贴输出。改 `system` 的设定（比如"用东北口音回答"）再跑一次，对比输出——体会 system 的作用。

**练习 2**：把第 4 节的批量评语跑通（先 `df.head(1)` 试一行，再全量），把带评语的表格保存为 `score_with_comments.csv`（utf-8-sig）。

**练习 3**：写函数 `ask(question)`，接收一个问题字符串，返回模型回答。用它连续问 3 个关于你成绩表的问题（比如"B班几个人？"），把问答贴出来。

**练习 4（挑战题）**：做一个"周报生成器"：把 `analysis_summary.txt` 的内容读进来，发给模型让它扩写成 200 字左右的工作周报，结果保存为 `weekly_report.txt` 并读回来验证。

**交作业：代码 + 运行输出 + score_with_comments.csv 内容。练习 4 是作品集项目 3 的核心，强烈建议做。**

> 第 8 课预告：把你的三个项目（重命名工具 / 数据分析报告 / AI 应用）整理成规范目录 + GitHub 仓库 + README——求职敲门砖成型。
