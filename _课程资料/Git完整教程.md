# Git 完整教程（第 8 课配套）

> 这份教程不教新 Python，只教一件事：**怎么给文件夹拍"版本快照"，并传到 GitHub**。
> 你不需要死记命令——理解"四个区域"，命令自然就记住了。

---

## 一、Git 到底是什么

**一句话：Git 是给文件夹拍快照的工具。**

类比你玩游戏存档：
- 打完一关存一次档 → `git commit`
- 存档存在游戏机里 → 本地仓库（`.git/`）
- 把存档上传到云 → `git push`
- 打崩了读档 → `git checkout` / `git reset`

它解决的核心问题是：**改坏了能回去，且能看清每一次改了什么。**

### 四个区域（这是 Git 的全部世界观）

```
你的文件夹（工作区）
    │  git add        登记："这些改动我要存"
    ▼
暂存区（待提交清单）
    │  git commit     打包："存成一版快照"
    ▼
本地仓库（.git 文件夹）    ← 你已经有这个了
    │  git push       上传："同步到云端"
    ▼
远程仓库（GitHub）        ← 你差这一步
```

记住这条链，所有命令都在解决"文件在这四个格子之间怎么移动"。

---

## 二、六个必会命令（按使用频率排）

### 1. `git status` —— 看现在什么状态（用得最多）

```bash
git status
```

告诉你：哪些文件改了、哪些已登记、哪些还没登记。
**任何时候不知道自己在干嘛，先敲这个。** 它是你的指南针。

### 2. `git init` —— 把一个文件夹变成 Git 仓库

```bash
git init
```

效果：在这个文件夹里生成 `.git/` 隐藏目录（就是上次你问的那个）。
**一个项目只做一次**，你已经做过了，别再敲。

### 3. `git add` —— 登记改动

```bash
git add .                    # 登记当前目录所有改动（最常用）
git add 具体文件名.py         # 只登记一个文件
```

`.` 表示"当前目录"。登记 = 告诉 Git "这些改动我准备存"。

### 4. `git commit` —— 打包成一版快照

```bash
git commit -m "说清楚这版改了啥"
```

`-m` 后面是**提交说明**，必须写人话：
- 好：`git commit -m "作品集初版：三个项目"`
- 烂：`git commit -m "update"`（三个月后你自己都看不懂）

**每次 commit 都会生成一个版本号**（像 `08654f4`），凭它能回到这一版。

### 5. `git remote add` —— 告诉本地仓库"云端地址在哪"

```bash
git remote add origin https://github.com/你的用户名/python-portfolio.git
```

`origin` 是远程仓库的默认昵称（约定俗成，不是必须）。
**一个项目只做一次**，你还没做——这是第 5 步要做的。

### 6. `git push` —— 上传到云端

```bash
git push -u origin main
```

把本地的提交推到 GitHub。`-u` 是"记住这个关联"，以后直接 `git push` 就行。

---

## 三、第一次上传的完整流程（你走过的路）

```bash
cd "D:/WorkBuddyData/Git/python-learning"   # 进到项目目录

git init                                    # ① 建仓库（做过）
git add .                                   # ② 登记所有文件（做过）
git commit -m "作品集初版：三个项目"          # ③ 打成快照（做过，08654f4）

git remote add origin https://github.com/你的用户名/python-portfolio.git   # ④ 连云端（待做）
git branch -M main                          # ⑤ 主分支改名 main（做过）
git push -u origin main                     # ⑥ 上传（待做）
```

你已经走完 ①②③⑤，只差 ④⑥。

---

## 四、日常改代码的循环（以后天天用）

改完代码想保存，就这三步：

```bash
git status                          # 0. 看看改了啥（养成习惯）
git add .                           # 1. 登记
git commit -m "加了个xx功能"         # 2. 存一版
git push                            # 3. 上传（第一次带 -u origin main）
```

**纪律**：每次改动都走一遍，别攒一堆一起传。commit 信息写人话。

---

## 五、查看历史与"后悔药"

### 看历史

```bash
git log --oneline          # 简洁版历史，一排版本号 + 说明
git log                    # 完整版（作者、时间）
```

### 看改动了什么

```bash
git diff                   # 工作区 vs 暂存区：还没登记改了啥
git diff --staged          # 暂存区 vs 上次提交：已登记改了啥
```

### 后悔药（按"严重程度"排）

| 场景 | 命令 | 说明 |
|------|------|------|
| 改乱了，想回到上次提交 | `git checkout -- 文件名` | 丢弃未登记的改动（**不可恢复**，慎用） |
| add 错了，想撤回登记 | `git reset HEAD 文件名` | 文件改动还在，只是取消登记 |
| 提交错了说明 | `git commit --amend -m "新说明"` | 改最近一次 commit 的信息 |
| 想彻底回到某版 | `git reset --hard 版本号` | **危险**：丢弃之后所有提交 |

> ⚠️ `checkout --` 和 `reset --hard` 会让改动**永久消失**。拿不准就先别敲，来问我。

---

## 六、常见报错（照着查）

| 报错 | 原因 | 解决 |
|------|------|------|
| `fatal: not a git repository` | 当前文件夹不是仓库 | 先 `cd` 到项目目录，或 `git init` |
| `nothing to commit, working tree clean` | 没改动，或都还没 add | 改点东西，或 `git add .` 后再 commit |
| `Please tell me who you are` | 没配用户名邮箱 | `git config user.name "名字"` + `git config user.email "邮箱"`（你已配过） |
| `! [rejected] main -> main (fetch first)` | 云端有本地没有的提交 | 先 `git pull --rebase`，再 `git push` |
| `fatal: remote origin already exists` | 已经加过 origin 了 | 用 `git remote -v` 查，别重复 add |
| 中文文件名显示乱码 | Git Bash 编码问题 | `git config core.quotepath false` |

---

## 七、术语对照表（忘了来查）

| 术语 | 人话 |
|------|------|
| 仓库 repository | 一个受 Git 管理的文件夹 |
| 工作区 working directory | 你平时看到的文件 |
| 暂存区 staging area | 提交前的"待办清单" |
| 提交 commit | 一版快照，带版本号 |
| 分支 branch | 平行的时间线，默认叫 main |
| 远程 remote | 云端的仓库（GitHub） |
| origin | 远程仓库的默认昵称 |
| HEAD | 指向"当前所在版本"的指针 |
| push / pull | 上传 / 下载 |

---

## 八、你现在的位置

- ✅ 仓库已建（`git init`）
- ✅ 文件已登记并提交（`08654f4`，工作区干净）
- ✅ 主分支是 main
- ❌ 还没连远程仓库（`git remote -v` 是空的）
- ❌ 还没上传（`git push` 没跑）

**下一步**：去 GitHub 建空仓库 → 把 HTTPS 地址给我 → 我带你跑最后两条命令。
