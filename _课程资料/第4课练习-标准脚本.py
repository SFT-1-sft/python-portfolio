import os

FOLDER = "D:/WorkBuddyData/Git/python-learning/练习目录"
PREFIX = "2026-11-27_"
DRY_RUN = True          # 第一次跑必须是 True，确认输出后再改 False


def fmt(name):
    """显示用：只显示文件名，不显示完整路径"""
    return name


# ========== 改名 ==========
print("=== 预演 ===" if DRY_RUN else "=== 真跑 ===")
for name in os.listdir(FOLDER):            # 每次都重新读目录，不用旧列表
    if not name.endswith(".jpg"):
        continue
    if name.startswith(PREFIX):            # 幂等：已经加过前缀的不再加
        print(f"跳过（已有前缀）：{name}")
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
        os.rename(old_path, new_path)      # 用 rename，不是 renames
        print(f"[已改名] {name} → {new_name}")

print("当前目录:", sorted(os.listdir(FOLDER)))


# ========== 回滚（需要时把下面的注释去掉） ==========
# print("=== 回滚 ===")
# for name in os.listdir(FOLDER):          # 关键：重新读当前目录，不是用旧列表
#     if name.startswith(PREFIX):
#         clean = name.replace(PREFIX, "", 1)
#         old_path = os.path.join(FOLDER, name)
#         new_path = os.path.join(FOLDER, clean)
#         if os.path.exists(new_path):
#             print(f"跳过（目标已存在）：{clean}")
#             continue
#         os.rename(old_path, new_path)
#         print(f"[已还原] {name} → {clean}")
# print("回滚后:", sorted(os.listdir(FOLDER)))
