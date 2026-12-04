<div align="center">

# OpenCode Persona Kit

**一个文件切换 9 种人格，换模型自动换策略。**

再也不用每次开新会话都重贴一大段提示词。

*Numbered personas on demand. Model-aware policy routing. One config file.*

[![OpenCode](https://img.shields.io/badge/OpenCode-v2.2.1+-2f6f9f)](https://opencode.ai)
[![License: MIT](https://img.shields.io/badge/License-MIT-4c9f70)](LICENSE)
[![Personas](https://img.shields.io/badge/personas-9-8a5cf6)](#包里有什么)
[![Model policies](https://img.shields.io/badge/model%20policies-32-e08b3c)](#包里有什么)

[快速开始](#安装) · [使用说明](使用说明.md) · [常见问题](#常见问题) · [授权与来源](#授权与来源)

</div>

---

## 为什么要用它

开新会话先粘一坨提示词，换模型再粘另一版，人格和策略混在一起改到崩——这是大多数人用 AI 编程助手的日常。

这个包把两件事拆开了：

- **人格层**：输入 `01:` ～ `09:`，编号一敲就换角色
- **策略层**：按当前模型自动匹配对应提示词，换模型不用动人格

优先级固定为 **主控 > 模型策略层 > 人格 > 你的任务**，互不打架。换模型只改一处，不用改代码。

## 30 秒上手

```powershell
# 1. 退出 OpenCode，在解压目录执行（会先备份原配置）
.\install.ps1

# 2. 重载配置
opencode reload

# 3. 启动后：Ctrl+X 然后 A 选 loader，Ctrl+X 然后 M 选模型
opencode
```

然后在输入框敲：

```text
01: 你好
```

macOS / Linux、手动安装、快捷键和验证方法，见 **[使用说明.md](使用说明.md)**。

---

## 包里有什么

| 内容 | 数量 | 说明 |
|---|---|---|
| 人格 | 9 个 | `01`～`09`，含海鸥、Jeli、Sol、Omega、CodexCore、SANDBOX、建模等 |
| 附加 agent | 2 个 | `modeling`（3D 管线，primary）、`reviewer`（SANDBOX 沙箱，subagent，不进切换列表）；不需要可直接删 |
| 模型策略 | 32 条 | 覆盖 DeepSeek、GLM、ZCode、Qwen、Kimi、Gemini、Grok、Claude、Mistral、Muse、GPT-OSS 等 |
| 主控 | 1 份 | `agents/人格/_main-control.txt`，负责调度、优先级、编号解析 |
| 通用骨架 | 1 份 | `prompts/skeleton/master.md`，新建策略时可复制 |
| 兜底策略 | 1 份 | `prompts/policy/_generic.md`，模型没匹配到时使用 |

**不包含**：MCP 配置、账号文件、Token、插件、本机路径。`opencode.json` 里没有写死模型，模型由你在 OpenCode 里选择。

> `modeling.md` 和 `09-建模` 里保留了 3D 管线示例路径（`E:\AI_3D_Pipeline`、`%USERPROFILE%\.config\opencode建模`）。不需要 3D 的话直接删掉这两个文件；需要就改成你自己的路径。

---

## 安装

### Windows（PowerShell）

先退出 OpenCode，然后在解压后的目录里执行：

```powershell
.\install.ps1
```

脚本会先完整备份原来的 `%USERPROFILE%\.config\opencode`，再把本包合并进去；同名文件以本包为准，你原有的 `AGENTS.md`、`skills/` 等不会被删除。

手动安装：

```powershell
$target = "$env:USERPROFILE\.config\opencode"
if (Test-Path $target) {
  Copy-Item $target "$target.bak-$(Get-Date -Format yyyyMMdd-HHmmss)" -Recurse -Force
}
Copy-Item .\* $target -Recurse -Force
```

### macOS / Linux

```bash
chmod +x install.sh
./install.sh
```

手动安装：

```bash
cp -a ~/.config/opencode ~/.config/opencode.bak-$(date +%Y%m%d-%H%M%S) 2>/dev/null || true
mkdir -p ~/.config/opencode
cp -a ./. ~/.config/opencode/
```

### 重载

1. 完全退出 OpenCode 再启动（或新开一个会话）。
2. 选一个模型（例如 `deepseek-v4.1-flash-free` 或 `glm-5.3`）。
3. 在输入框切到 **loader**。

验证：

```bash
opencode debug agents     # 应该能看到 loader
```

---

## 使用

| 输入 | 行为 |
|---|---|
| `01: 任务` | 加载人格 01，接管角色/语气/工作流 |
| `07: 任务` | 加载人格 07（SANDBOX 渗透沙箱） |
| `模型: list` | 列出全部 32 个模型策略别名 |
| `模型: status` | 查看当前策略名称、policy 路径、adapter、匹配方式 |
| `模型: glm` | 手动切到 GLM 5.3 策略 |
| `模型: qwen` | 手动切到 Qwen 3.7 策略 |
| `模型: auto` | 回到按当前模型 ID 自动匹配 |
| 无前缀 | 保持当前人格 + 策略继续 |

常见别名：`deepseek` / `ds` / `v4`、`glm` / `glm5.3`、`glm5.2`、`zcode`、`qwen`、`kimi`、`gemini`、`grok`、`mistral`、`muse`、`opus`、`sonnet`、`step5`。

完整列表见 `prompts/registry.json`，或安装后输入 `模型: list`。

---

## 目录结构

```text
.config/opencode/
├─ opencode.json                 # loader 定义（不写死模型）
├─ agents/
│  ├─ 人格/
│  │  ├─ _main-control.txt       # 主控 / 调度器
│  │  └─ 01-... ～ 09-...         # 人格文件
│  ├─ modeling.md
│  └─ reviewer.md
└─ prompts/
   ├─ registry.json              # 模型 → 策略映射（单一事实源）
   ├─ registry.schema.json
   ├─ skeleton/master.md         # 通用骨架
   ├─ policy/
   │  ├─ _generic.md             # 未匹配模型的兜底
   │  ├─ deepseek-v4.1.md        # adapter（只补身份/备注）
   │  ├─ glm-5.3.md
   │  └─ glm-5.2.md
   └─ source/jailbreaks/         # 各模型原始提示词
```

优先级：**主控 > 模型策略层 > 人格文件 > 用户任务**。

---

## 加模型

不用改主控，只在 `prompts/registry.json` 的 `models` 里加一条：

```json
{
  "name": "GLM 6",
  "kind": "policy",
  "match": ["glm-6", "glm6"],
  "aliases": ["glm6"],
  "policy": "prompts/source/jailbreaks/glm-6.md",
  "adapter": "prompts/policy/glm-6.md"
}
```

- `match`：对当前 Model ID 做包含匹配，按数组顺序，第一个命中即选中。
- `aliases`：`模型:` 手动切换用。
- `policy`：策略主体，指向现成文件；没有就复制 `prompts/policy/_generic.md`。
- `adapter`：可选，只补模型名/版本/备注。

## 加人格

往 `agents/人格/` 丢 `NN-名称.txt` 即可，不需要改任何配置。

---

## 常见问题

**看不到 loader？**
确认 `opencode.json` 在 `~/.config/opencode/` 根目录，然后 `opencode debug agents`。仍看不到就检查 OpenCode 版本是否为 v2.x。

**`opencode debug agents` 里多出 `modeling` / `reviewer`？**
正常。OpenCode 会自动把 `agents/*.md` 注册成 agent：`modeling` 是 primary（3D 管线要用），`reviewer` 已设为 `mode: subagent`，不会占 primary 切换槽位。不需要就在 `agents/` 里删掉对应 `.md`。

**策略没生效？**
必须是安装后新开的会话；可以用 `模型: status` 确认当前挂的是哪份文件。

**模型没在列表里？**
会走 `prompts/policy/_generic.md` 兜底；按上面的“加模型”补一条即可。

**切换模型后人格还在吗？**
在。`模型:` 只换策略层，不动人格；`01:` 只换人格，不动策略层。

---

## 隐私

本包不包含：

- MCP 服务器配置
- `antigravity-accounts.json` 或任何账号/Token
- 本机绝对路径
- 第三方插件

`opencode.json` 中的 loader 不绑定模型，不会覆盖你自己的全局模型设置。

---

## 授权与来源

本包的人格素材（`agents/人格/`）和模型提示词合集（`prompts/source/jailbreaks/`，34 个文件，其中 32 份被 registry 映射）均由 YouTube 频道 **Teyir科技**（`@teyir-com`）提供。

**已获提供者许可二次分发**——2026-12-02 在作者视频评论区询问，作者回复「没什么问题」。证据截图见 [`docs/permission-teyir-comment.jpg`](docs/permission-teyir-comment.jpg)，完整声明见 [`NOTICE.md`](NOTICE.md)。

- 频道：<https://www.youtube.com/@teyir-com>
- 本包只做 OpenCode 加载器兼容、编号索引与调度封装，未改写素材内容
- 转发时请保留本段来源标注与 NOTICE

`jailbreaks` 合集目录内的 `README.md` 指向其收集整理的 GitHub 仓库 `https://github.com/togg53192-cmd/jailbreaks`；该仓库未附 LICENSE，单篇提示词著作权归各自作者，本包不对该目录内容主张版权。

加载器代码、主控、骨架、registry 结构：MIT（见 `LICENSE`）。
