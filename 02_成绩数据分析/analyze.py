"""学生成绩数据分析 - 读数据 → 加工 → 统计 → 画图 → 导出报告
依赖：pip install pandas matplotlib
运行后生成：scores_report.csv / analysis_summary.txt / 三张 png
"""
import os
import pandas as pd
import matplotlib.pyplot as plt

# 中文咒语：matplotlib 默认字体显示中文是方框，这两行必须写
plt.rcParams["font.sans-serif"] = ["Microsoft YaHei"]
plt.rcParams["axes.unicode_minus"] = False

# 用 __file__ 定位，脚本和 csv 放在同一目录，换电脑也能跑
BASE = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE, "scores.csv"), encoding="utf-8-sig")

# ===== 加工：加"等级"列 =====
df["等级"] = df["score"].apply(
    lambda x: "优秀" if x >= 90 else ("及格" if x >= 60 else "不及格")
)
df.to_csv(os.path.join(BASE, "scores_report.csv"), index=False, encoding="utf-8-sig")

# ===== 统计：打印 =====
print(df.groupby("class")["score"].mean().sort_values(ascending=False))
print(df["等级"].value_counts())

# ===== 画图 1：各班平均分柱状图 =====
avg = df.groupby("class")["score"].mean()
plt.bar(avg.index, avg.values)
plt.title("各班平均分对比")
plt.xlabel("班级")
plt.ylabel("平均分")
plt.savefig(os.path.join(BASE, "class_avg.png"), dpi=150, bbox_inches="tight")
plt.close()                       # 关掉，防止下一张图叠上来

# ===== 画图 2：等级分布饼图 =====
levels = df["等级"].value_counts()
plt.pie(levels.values, labels=levels.index, autopct="%1.1f%%")
plt.title("成绩等级饼图")
plt.savefig(os.path.join(BASE, "level_pie.png"), dpi=150, bbox_inches="tight")
plt.close()

# ===== 画图 3：分数折线图 + 60 分基准线 =====
plt.plot(df.index, df["score"], marker="o")
plt.axhline(60, color="r", linestyle="--")
plt.title("学生成绩趋势")
plt.savefig(os.path.join(BASE, "score_trend.png"), dpi=150, bbox_inches="tight")
plt.close()

# ===== 人话结论 =====
avg_score = df["score"].mean()
best_score = df["score"].max()
best_name = df.loc[df["score"].idxmax(), "name"]
with open(os.path.join(BASE, "analysis_summary.txt"), "w", encoding="utf-8") as f:
    f.write(f"共 {len(df)} 人，平均分 {avg_score:.1f}，最高分 {best_score}（{best_name}）\n")
    f.write(f"等级分布：优秀 {levels['优秀']} 人、及格 {levels['及格']} 人、不及格 {levels['不及格']} 人\n")

# 写完读回来验证
with open(os.path.join(BASE, "analysis_summary.txt"), "r", encoding="utf-8") as f:
    print(f.read())
print("分析完成，报告已生成。")
