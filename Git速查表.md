# Git 速查表 · 建仓库 + 上传

> 适用环境：Windows + PowerShell + Git 2.56 + GitHub（SSH 走 443）
> 整理日期：2026-12-13

---

## 0. 一次性的初始配置（已配好，换电脑才需要重做）

```powershell
git config --global user.name "ftf-code"
git config --global user.email "1544980485@qq.com"
git config --global init.defaultBranch main
```

验证：

```powershell
git config --global --list
```

### SSH 走 443（国内必备）

生成密钥（一路回车）：

```powershell
ssh-keygen -t ed25519 -C "1544980485@qq.com"
```

查看公钥，整行复制：

```powershell
Get-Content $env:USERPROFILE\.ssh\id_ed25519.pub
```

粘贴到 **https://github.com/settings/ssh/new**
- Title：随便，如 `my-laptop`
- **Key type：Authentication Key**（⚠️ 不能选 Signing Key，否则指纹一样但登录被拒）

配置 443 端口：

```powershell
Add-Content -Path "$env:USERPROFILE\.ssh\config" -Value "Host github.com`n  HostName ssh.github.com`n  Port 443`n  User git"
```

测试：

```powershell
ssh -T git@github.com
```

看到 `Hi ftf-code! You've successfully authenticated` 即成功。

---

## 1. 新建一个仓库并上传（从零开始，最常用）

### 第 1 步：网页建远程仓库

打开 **https://github.com/new**

| 填写项 | 值 |
|---|---|
| Repository name | 仓库名，如 `ai-journey` |
| 可见性 | Public |
| Add a README / .gitignore / license | **一个都别勾**（保持空仓库） |

点 Create repository。

### 第 2 步：本地初始化

```powershell
mkdir ~\ai-journey
cd ~\ai-journey
git init
```

预期：`Initialized empty Git repository in C:/Users/gcy/ai-journey/.git/`

### 第 3 步：创建第一个文件并提交

```powershell
"# AI Journey" | Out-File -Encoding utf8 README.md
git add .
git commit -m "init"
```

预期：`[main (root-commit) xxxxxxx] init` + `1 file changed`

### 第 4 步：连接远程

**SSH 方式（推荐，你这台机器用这个）：**

```powershell
git remote add origin git@github.com:ftf-code/ai-journey.git
```

**HTTPS 方式（公司网络/无 SSH 时）：**

```powershell
git remote add origin https://github.com/ftf-code/ai-journey.git
```

验证：

```powershell
git remote -v
```

### 第 5 步：推送

```powershell
git push -u origin main
```

`-u` 的作用：把本地 main 和远程 main 绑定。**只有第一次需要加，以后直接 `git push`。**

---

## 2. 日常三件套（每天都要用）

```powershell
git status                # 看改了什么（最常用，先看再动）
git add .                 # 把所有改动放进暂存区
git commit -m "说明"       # 存一个档
git push                  # 传到云端
```

### commit 说明怎么写

| 差 | 好 |
|---|---|
| `update` | `add csv export to wcsv` |
| `fix bug` | `fix crash when dir does not exist` |
| `修改` | `补充 README 的项目说明` |

格式建议：**动词开头 + 做了什么**。

---

## 3. 其他常见场景

### 已有项目要上传

```powershell
cd 你的项目目录
git init
git add .
git commit -m "init"
git remote add origin git@github.com:用户名/仓库名.git
git push -u origin main
```

### 克隆别人的仓库

```powershell
git clone git@github.com:用户名/仓库名.git
```

### 改远程地址（比如从 HTTPS 换成 SSH）

```powershell
git remote set-url origin git@github.com:用户名/仓库名.git
```

### 加第二个远程（比如同时挂 GitHub 和 Gitee）

```powershell
git remote add gitee https://gitee.com/用户名/仓库名.git
git push -u gitee main
```

之后可以 `git push origin main` 和 `git push gitee main` 分别推。

### 查看历史

```powershell
git log --oneline        # 一行一条，简洁
```

---

## 4. 报错对照表（今晚踩过的坑都在这里）

| 报错 | 原因 | 解决 |
|---|---|---|
| `not a git repository` | 当前目录不是仓库 | `cd` 到项目目录，或 `git init` |
| `remote origin already exists` | 已经加过 origin | `git remote set-url origin 新地址` |
| `Permission denied (publickey)` | SSH 密钥没被认可 | 检查密钥类型是否是 **Authentication Key**；用 `ssh -vT git@github.com` 看 `Offering` 之后有没有 `accepts` |
| `Recv failure: Connection was reset` | 直连 GitHub 被重置 | SSH 走 443（见第 0 节） |
| `nothing to commit` | 没有改动，或忘了 `git add` | 先 `git add .` |
| `src refspec main does not match any` | 还没有任何 commit | 先 `git commit` |
| `failed to push some refs` / `rejected` | 远程有你本地没有的提交 | `git pull --rebase origin main` 再 push |
| `fatal: refusing to merge unrelated histories` | 本地和远程是两段独立历史 | `git pull origin main --allow-unrelated-histories` |
| `python 无法识别` | 微软商店占位符 | 用 `py` 代替 `python` |
| `uv 无法识别` | PATH 没生效 | 重开终端；或 `py -m uv` |

---

## 5. 判断"我到底成没成功"的三步

```powershell
git status          # 应该是 "working tree clean"
git log --oneline   # 能看到你的提交记录
git remote -v       # 能看到 origin 地址
```

然后刷新 GitHub 页面，能看到文件 = 真的成了。

---

## 6. 核心概念一句话版

| 概念 | 一句话 |
|---|---|
| 仓库（repository） | 带历史记录的项目文件夹 |
| 本地仓库 | 你电脑上的 `.git` 目录 |
| 远程仓库 | GitHub/Gitee 上那份 |
| commit | 一次存档快照 |
| push | 把本地存档上传到远程 |
| pull | 把远程更新拉下来 |
| origin | 远程仓库的默认别名 |
| main | 主分支名 |
| `git add .` | 把改动放进"待提交"篮子 |
| `.gitignore` | 告诉 git 哪些文件不要管（如 `.venv/`、`__pycache__/`） |

---

## 7. 一定要有 .gitignore

Python 项目第一件事就是建 `.gitignore`，否则虚拟环境和缓存文件会被提交上去，仓库又大又脏。

```powershell
@"
.venv/
__pycache__/
*.pyc
.env
.pytest_cache/
"@ | Out-File -Encoding utf8 .gitignore
```

（`.env` 放 API Key 之类的密码，**绝对不能提交**。）
