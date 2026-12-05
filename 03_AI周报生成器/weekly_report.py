"""AI 周报生成器 - 读分析结果 → 大模型扩写成周报 → 存文件并验证
依赖：pip install openai
运行前：先设置环境变量 DEEPSEEK_API_KEY（见 README）
"""
import os
from openai import OpenAI

# ===== key 脱敏：从环境变量读，代码里绝不写明文 =====
api_key = os.environ.get("DEEPSEEK_API_KEY")
if not api_key:
    raise ValueError("请先设置环境变量 DEEPSEEK_API_KEY")

client = OpenAI(api_key=api_key, base_url="https://api.deepseek.com")

# 用 __file__ 定位，脚本和 txt 放同一目录，换电脑也能跑
BASE = os.path.dirname(os.path.abspath(__file__))
summary_path = os.path.join(BASE, "analysis_summary.txt")
report_path = os.path.join(BASE, "weekly_report.txt")

# ① 读数据
with open(summary_path, "r", encoding="utf-8") as f:
    summary = f.read()

# ② 调模型扩写——system 是人设开关
resp = client.chat.completions.create(
    model="deepseek-chat",
    messages=[
        {"role": "system", "content": "你是一位擅长写工作周报的班主任，语言正式、数据准确、不夸大"},
        {"role": "user", "content": f"把下面这段学生成绩分析扩写成200字左右的工作周报：\n{summary}"}
    ]
)
report = resp.choices[0].message.content.strip().replace("。", "。\n")

# ③ 保存
with open(report_path, "w", encoding="utf-8") as f:
    f.write(report)

# ④ 读回验证（写操作看产物，不看返回值）
with open(report_path, "r", encoding="utf-8") as f:
    print(f.read())
