# 第 3 课练习 · 骨架（把 TODO 换成代码，每换一处就运行一次）
#
# 用法：
#   1. 这个文件放在 python-learning/ 目录下（和 students.txt 同级）
#   2. 先只补 TODO 1，运行，看输出
#   3. 再补 TODO 2，运行，看输出
#   4. 全补完，练习 1 就过了
#
# 运行方式（在 python-learning 目录下）：
#   python 第3课练习-骨架.py


# ==================== 练习 1：parse_line ====================
def parse_line(line):
    """把 "小满,95" 变成 {"name": "小满", "score": 95}"""

    # TODO 1：去掉行尾的换行符和空格
    # 提示：第 3 课学过 strip()
    line = TODO

    # TODO 2：按逗号切分成列表
    # 提示：line.split(",")  →  ['小满', '95']
    parts = TODO

    # TODO 3：拼成字典并返回
    # 提示：parts[0] 是姓名，int(parts[1]) 是成绩
    # 字典写法：{"name": 值1, "score": 值2}
    return TODO


# ==================== 自测区（补完上面再跑这里） ====================
print("--- 测试 parse_line ---")
print(parse_line("小满,95"))       # 期望：{'name': '小满', 'score': 95}
print(parse_line("老彭,88\n"))     # 期望：{'name': '老彭', 'score': 88}


# ==================== 练习 2：读文件（练习 1 过了再做） ====================
# TODO 4：打开 students.txt，逐行调用 parse_line，把结果 append 进 students 列表
# 骨架：
#   students = []
#   with open("students.txt", "r", encoding="utf-8") as f:
#       for line in f:
#           students.append(???)
#   print(students)

students = []
# 在这里写你的代码


# ==================== 练习 3：算平均分 + 写文件 ====================
# TODO 5：算平均分并写进 result.txt（格式：姓名: 成绩，最后一行 平均分: XX.X）
# 骨架提示：
#   total = sum(s["score"] for s in students)
#   avg = total / len(students)
#   用 "w" 模式写每人一行，再用 "a" 模式追加平均分行
