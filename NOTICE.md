# NOTICE

## 授权说明 / Redistribution permission

本包 `agents/人格/` 的人格素材与 `prompts/source/jailbreaks/` 的模型提示词合集，
均由 YouTube 频道 **Teyir科技**（`@teyir-com`）提供。

**已获得提供者明确许可二次分发。** 2026-12-02，本包维护者在该频道视频
《3分钟搞定AI全局越狱！告别繁琐重复的人格注入／大模型越狱限制一键解除／网关全局提示词无损实操》
评论区留言询问「是否允许二次分发」，作者回复「没什么问题」。

- 授权形式：评论区公开回复（口头许可，非书面协议）
- 授权范围：二次分发本包内的人格素材与 `jailbreaks` 提示词合集
- 证据截图：[`docs/permission-teyir-comment.jpg`](docs/permission-teyir-comment.jpg)
- 要求：保留来源标注与引流链接

The original provider of both the persona material (`agents/人格/`) and the
model prompt collection (`prompts/source/jailbreaks/`) is the YouTube channel
**Teyir科技** (`@teyir-com`). Public permission to redistribute was granted in
the comment section on 2026-12-02 ("没什么问题" / "no problem"). The screenshot
is kept in `docs/`. Attribution is required; see below.

## 来源标注 / Attribution

- 频道：Teyir科技 — <https://www.youtube.com/@teyir-com>
- 素材：人格提示词（越狱 / 人格注入系列）+ 模型提示词合集（`jailbreaks`，34 个文件）
- 本包角色：只做 OpenCode 加载器兼容、编号索引与调度封装

If you republish this kit, keep this NOTICE and the attribution above intact.

## 提示词合集 / Prompt collection

`prompts/source/jailbreaks/` 是 Teyir科技 提供的模型提示词合集（34 个文件，覆盖 25+ 模型；其中 32 份被 `registry.json` 映射，`README.md` 与 `qwen-preferences.md` 为合集自带说明，不计入策略），
本包直接沿用，未做内容改写，只加了 `registry.json` 索引。
合集目录内的 `README.md` 指向其收集整理的 GitHub 仓库：

- <https://github.com/togg53192-cmd/jailbreaks>

该上游仓库未附 LICENSE，单篇提示词的著作权仍归各自作者。本包只做本地加载器兼容与索引，
不对该目录内容主张版权，`LICENSE` 里的 MIT 也不适用于它。

`prompts/source/jailbreaks/` is the model prompt collection (34 files, 25+ models; 32 of them are mapped by `registry.json`)
supplied by Teyir科技 and included here unchanged apart from the `registry.json`
index. Individual prompts remain the copyright of their respective authors; this
kit claims no ownership of that directory and the MIT license does not apply to
it.

## What this kit does not include

- MCP server configuration
- Account files, API keys, or tokens
- Machine-specific absolute paths
- Third-party plugins
