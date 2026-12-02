<h1 align="center">readme-authoring</h1>

<p align="center">README 美化与改写 Skill，让仓库首页更简洁、专业、易扫读。</p>

<p align="center">
  <a href="README.en.md">English</a> | <a href="README.md">简体中文</a>
</p>

<p align="center">
  <img src="assets/logo.png" width="192" height="192" alt="readme-authoring logo">
</p>

<p align="center">
  <a href="https://github.com/foorgange/readme-authoring"><img src="https://img.shields.io/badge/Skill-readme--authoring-blueviolet?style=flat-square&labelColor=555" alt="Skill: readme-authoring"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-22c55e?style=flat-square&labelColor=555" alt="License: MIT"></a>
  <a href="https://github.com/foorgange/readme-authoring/stargazers"><img src="https://img.shields.io/github/stars/foorgange/readme-authoring?style=flat-square&labelColor=555&color=181717" alt="GitHub Stars"></a>
  <a href="https://github.com/foorgange/readme-authoring/issues"><img src="https://img.shields.io/github/issues/foorgange/readme-authoring?style=flat-square&labelColor=555&color=16a34a" alt="Open Issues"></a>
</p>

<p align="center"><sub>本仓库的 README 由 readme-authoring 技能生成，作为输出示例展示。</sub></p>

<p align="center">
  <a href="#install">安装</a> ·
  <a href="#usage">使用</a> ·
  <a href="#presets">可选模块</a> ·
  <a href="#changelog">更新日志</a>
</p>

---

## 简介

`readme-authoring` 是一个专注于 README 美化与改写的通用 `SKILL.md` 技能。它先提取项目事实，再重排标题、简介、徽章、图片、多语言和更新日志，让仓库首页更适合快速阅读。

技能适用于开源库、插件、CLI、框架和内部工具。默认使用用户当前常用语言；用户明确要求多语言时，生成独立语言文件和顶部点击切换栏。

## 核心功能

| 能力 | 说明 |
|---|---|
| **事实优先** | 从版本、许可证、依赖和测试中提取真实信息 |
| **首屏模板** | 居中标题、一句话介绍、少量可信徽章和快速入口 |
| **多语言切换** | 默认单语言；明确要求时生成原生语言名切换栏 |
| **可选模块预案** | 赞助商、FAQ、Star History、截图墙等按需启用 |
| **资源本地化** | logo、截图和演示素材保存到专用目录，使用相对路径并检查主题对比度 |
| **折叠更新日志** | 所有版本保留在一个表格中 |
| **澄清与自检** | 只询问影响成稿的问题，交付前逐项检查 |

<a id="install"></a>

## 安装

以 Claude Code 为例，把仓库克隆到用户级技能目录：

```bash
git clone https://github.com/foorgange/readme-authoring.git ~/.claude/skills/readme-authoring
```

其他常见目录：

| Harness | 技能目录 |
|---|---|
| Claude Code | `~/.claude/skills/` |
| Codex | `~/.codex/skills/` |
| Gemini | `~/.gemini/skills/` |
| OpenCode | `~/.config/opencode/skills/` |
| ZCode | `~/.zcode/skills/` |

安装后重启 harness，或等待技能目录重新扫描。

<a id="usage"></a>

## 使用

技能会在以下场景自动触发：

- “帮我写一个 README。”
- “这个仓库首页太乱了，精简一下。”
- “加上标题、简介和徽章。”
- “支持中英双语，顶部加语言切换。”
- “把更新日志改成折叠表格。”
- “我有赞助商 logo，帮我加一个赞助商区域。”

也可以显式调用：

```text
/readme-authoring 为这个项目改写 README
```

技能会先读取仓库事实；只有语言、受众、结构或许可证等关键信息不明确时，才会弹窗询问。

## 技能规则

- 不使用 emoji。
- 不写“强大”“一站式”“赋能”“极致”等空泛文案。
- 首屏只回答项目是什么、给谁用、如何开始。
- 徽章必须有真实数据源和替代文本。
- 用户提供的图片默认本地化，不使用外链图床，并检查深色主题对比度。
- 更新日志统一为一个默认折叠表格。
- 可选模块默认不加入，只有用户要求或事实明确时才启用。
- 不公开私人信息、本地路径、密钥或服务器信息。

<a id="presets"></a>

## 可选模块

技能在 `references/presets.md` 中预设了常见情况。赞助商、FAQ、Star History 等展示模块默认不加入；文档、安全和贡献入口只在对应文件存在时添加。

| 模块 | 触发条件 | 默认处理 |
|---|---|---|
| Logo | 用户提供 logo | 保存到 `assets/`，使用相对路径和固定尺寸 |
| 赞助商 | 用户提供真实赞助商 | logo 本地化，按表格展示，过多时折叠 |
| FAQ | 用户要求常见提问 | 每个问题单独折叠 |
| Star History | 用户要求丰富展示 | 使用 Star History SVG 图表 |
| 截图墙 | 用户提供多张截图 | 保存到 `assets/screenshots/`，统一宽度 |
| 演示 GIF / 视频 | 用户提供演示素材 | 本地化并控制大小，避免拖慢首屏 |
| 路线图 | 用户要求 | 使用状态表格，不写未确认日期 |
| 基准测试 | 用户要求 | 写明环境、版本和复现命令 |
| 安全说明 | 仓库已有 `SECURITY.md` | 只添加入口链接 |
| 贡献指南 | 仓库已有 `CONTRIBUTING.md` | 只添加入口链接 |

## 目录结构

```text
readme-authoring/
├── assets/
│   └── logo.png
├── references/
│   ├── presets.md
│   ├── patterns.md
│   └── templates.md
├── LICENSE
├── README.md
├── README.en.md
└── SKILL.md
```

- `SKILL.md`：触发描述、工作流和硬性规则。
- `references/presets.md`：logo、赞助商、FAQ、Star History 等可选模块预案。
- `references/templates.md`：首屏、徽章、多语言、安装、配置和更新日志模板。
- `references/patterns.md`：Vite、Vue、uv、FastAPI、BiliCaption 和 CC Switch 的公开 README 模式。

<a id="changelog"></a>

## 更新日志

<details>
<summary>展开完整更新日志</summary>

| 版本 | 主要变化 |
|---|---|
| v1.1.3 | 新增 Star History 展示；完善图片类模块总览；仓库定位调整为 README 美化与改写 |
| v1.1.2 | 修复深色主题 logo 对比度；调整标题、语言切换与 logo 顺序；补充跨 harness 降级规则并修正模板 |
| v1.1.1 | 新增本地 logo，并在中英文 README 首屏展示 |
| v1.1.0 | 新增可选模块预案、logo 本地化规则、赞助商/FAQ/Star History 等模板；README 增加中英双语示例 |
| v1.0.0 | 首个版本：事实盘点、澄清流程、首屏模板、徽章规范、折叠更新日志与资源管理 |

</details>

## Star History

[![Star History Chart](https://api.star-history.com/svg?repos=foorgange/readme-authoring&type=Date)](https://www.star-history.com/#foorgange/readme-authoring&Date)

## 许可证

[MIT](LICENSE)

Logo 由仓库所有者提供，仅用于本项目展示。
