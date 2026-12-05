"""批量重命名工具 - 主脚本
安全五件套：DRY_RUN 预演 / 幂等 / 防覆盖 / 过滤 / 日志
用法：先 DRY_RUN=True 看预演，确认无误后改 False 真跑。
"""
import os

# 用 __file__ 定位：脚本在哪，就找同目录下的"练习目录"，换电脑也能跑
BASE = os.path.dirname(os.path.abspath(__file__))
FOLDER = os.path.join(BASE, "练习目录")
LOG_PATH = os.path.join(BASE, "rename_log.txt")

PREFIX = "2026-11-27_"
DRY_RUN = True          # 第一次跑必须是 True，确认输出后再改 False


def has_digit(text):
    """判断字符串里有没有数字——没数字的文件不处理"""
    for ch in text:
        if ch.isdigit():
            return True
    return False


print("=== 预演 ===" if DRY_RUN else "=== 真跑 ===")
for name in os.listdir(FOLDER):
    if name.startswith(PREFIX):            # 幂等：已经加过前缀的不再加
        print(f"跳过（已有前缀）：{name}")
        continue
    if not has_digit(name):                # 过滤：没数字的不处理
        print(f"跳过（无数字）：{name}")
        continue

    new_name = PREFIX + name
    old_path = os.path.join(FOLDER, name)
    new_path = os.path.join(FOLDER, new_name)

    if os.path.exists(new_path):           # 防覆盖
        print(f"跳过（目标已存在）：{new_name}")
        continue

    if DRY_RUN:
        print(f"[预演] {name} → {new_name}")
    else:
        os.rename(old_path, new_path)
        print(f"[已改名] {name} → {new_name}")
        with open(LOG_PATH, "a", encoding="utf-8") as f:
            f.write(f"[已改名] {name} → {new_name}\n")

print("当前目录：", sorted(os.listdir(FOLDER)))
