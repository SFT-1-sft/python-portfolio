"""批量重命名工具 - 回滚脚本
改坏了用它把所有 2026-11-27_ 前缀去掉，恢复原文件名。
关键：每次重新读目录，不用改名前缓存的旧列表。
"""
import os

BASE = os.path.dirname(os.path.abspath(__file__))
FOLDER = os.path.join(BASE, "练习目录")
PREFIX = "2026-11-27_"

print("=== 回滚 ===")
for name in os.listdir(FOLDER):
    if not name.startswith(PREFIX):
        continue
    clean = name.replace(PREFIX, "", 1)
    old_path = os.path.join(FOLDER, name)
    new_path = os.path.join(FOLDER, clean)
    if os.path.exists(new_path):           # 防覆盖
        print(f"跳过（目标已存在）：{clean}")
        continue
    os.rename(old_path, new_path)
    print(f"[已还原] {name} → {clean}")

print("回滚后：", sorted(os.listdir(FOLDER)))
