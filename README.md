<h1 align="center">readme-authoring</h1>

<p align="center">事实优先的 README 美化与重构 Skill，让仓库首页更简洁、专业、易扫读。</p>

<p align="center">
  <a href="README.en.md">English</a> | <a href="README.md">简体中文</a>
</p>

<p align="center">
  <img src="assets/logo.png" width="192" height="192" alt="readme-authoring logo">
</p>

<p align="center">
  <a href="https://github.com/foorgange/readme-authoring/releases/tag/v1.2.1"><img src="https://img.shields.io/badge/version-v1.2.1-2563eb?style=flat-square&labelColor=555" alt="Version: v1.2.1"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-22c55e?style=flat-square&labelColor=555" alt="License: MIT"></a>
  <a href="https://github.com/foorgange/readme-authoring/stargazers"><img src="https://img.shields.io/github/stars/foorgange/readme-authoring?style=flat-square&labelColor=555&color=181717" alt="GitHub Stars"></a>
  <a href="https://github.com/foorgange/readme-authoring/issues"><img src="https://img.shields.io/github/issues/foorgange/readme-authoring?style=flat-square&labelColor=555&color=16a34a" alt="Open Issues"></a>
</p>

<p align="center"><sub>本仓库的 README 由 readme-authoring 技能生成，作为输出示例展示。</sub></p>

<p align="center">
  <a href="#install">安装</a> ·
  <a href="#usage">使用</a> ·
  <a href="#workflow">工作流</a> ·
  <a href="#presets">可选模块</a> ·
  <a href="#validation">验证</a> ·
  <a href="#changelog">更新日志</a>
</p>

---

## 简介

`readme-authoring` 是一个事实优先的通用 `SKILL.md` 技能，用于撰写、美化和重构 GitHub README。它先核对版本、许可证、依赖、命令和仓库约束，再组织标题、简介、徽章、图片、多语言和更新日志，避免用空泛文案替代真实信息。

技能适用于开源库、插件、CLI、框架和内部工具。默认使用用户当前常用语言，保持克制；只有用户明确要求时，才增加多语言、赞助商、FAQ、Star History 等模块。预案不是白名单：未预设的请求按用户意图处理，不强行套模板。

## 核心功能

| 能力 | 说明 |
|---|---|
| **事实优先** | 从版本、许可证、依赖和测试中提取真实信息 |
| **结构重构** | 按最小、标准、丰富三档组织章节，删除重复和空泛内容 |
| **首屏模板** | 标题、简介、语言切换、logo、徽章和快速入口 |
| **多语言切换** | 默认单语言；明确要求时生成原生语言名切换栏 |
| **图片与模块预案** | logo、截图、演示、赞助商和 Star History 按需处理 |
| **可维护输出** | 折叠更新日志、相对路径、可复制模板和校验脚本 |
| **开放编排** | 优先配合已有 Agent 工作流；未预设场景按意图处理，不强行套模板 |

## 输入与输出示例

| 用户请求 | 技能读取 | 输出变化 |
|---|---|---|
| “仓库首页太乱，精简一下。” | README、元数据、许可证、测试约束 | 合并重复章节，保留安装、配置和许可证 |
| “支持中英双语，顶部加切换。” | 当前语言、文件结构、链接和锚点 | 生成英文 README 和原生语言名切换栏 |
| “我有赞助商 logo，帮我加一个区域。” | 赞助商事实、logo 文件、链接和披露要求 | 本地化 logo，生成表格或折叠区块 |

<a id="workflow"></a>

## 工作流

1. **盘点事实**：读取仓库文件，确认真实版本、许可证、命令和约束。
2. **澄清歧义**：只询问会改变成稿的问题，并给出推荐默认值。
3. **选择结构**：根据项目类型选择最小、标准或丰富档位。
4. **起草与资源处理**：使用模板，按预案处理图片和条件模块。
5. **自检与交付**：检查链接、代码围栏、双语结构、隐私和渲染结果。

## 开放编排

- 未预设的 README 请求不会被拒绝，也不会被强行套入默认结构。
- 用户已在其他 Agent 流程中处理 README 时，本技能默认补充事实、审查、校验和处理缺口。
- 只有事实、隐私、用户意图和可执行性是不可妥协的；标题、模块和风格都可以按需调整。
- 一次性自定义方案不会自动变成新预案，避免规则无限膨胀。

<a id="install"></a>

## 安装

以 Claude Code 为例，把仓库克隆到用户级技能目录：

```bash
git clone https://github.com/foorgange/readme-authoring.git ~/.claude/skills/readme-authoring
```

其他常见位置：

| Harness | 技能目录 |
|---|---|
| 通用 Agents 目录 | `~/.agents/skills/` |
| Claude Code | `~/.claude/skills/` |
| Codex | `~/.codex/skills/` |
| Gemini | `~/.gemini/skills/` |
| OpenCode | `~/.config/opencode/skills/` |
| ZCode | `~/.zcode/skills/` |

目录位置可能随 harness 版本变化，请以对应官方文档为准。安装后重启 harness，或等待技能目录重新扫描。

<a id="usage"></a>

## 使用

技能会在以下场景自动触发：

- “帮我写一个 README。”
- “这个仓库首页太乱了，精简一下。”
- “加上标题、简介和徽章。”
- “支持中英双语，顶部加语言切换。”
- “把更新日志改成折叠表格。”
- “我有赞助商 logo，帮我加一个赞助商区域。”
- “只审查 README，不要修改文件。”
- “在现有 Agent 流程中补充 README 校验。”

如果 harness 支持斜杠命令，可以显式调用：

```text
/readme-authoring 为这个项目改写 README
```

不支持该语法时，直接说“使用 readme-authoring 改写这个仓库的 README”即可。

完整规则见 [SKILL.md](SKILL.md)。

<a id="presets"></a>

## 可选模块

技能在 [references/presets.md](references/presets.md) 中预设了常见情况。赞助商、FAQ、Star History 等展示模块默认不加入；文档、安全和贡献入口只在对应文件存在时添加。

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
├── .github/
│   ├── ISSUE_TEMPLATE/
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── workflows/
├── assets/
│   └── logo.png
├── references/
│   ├── presets.md
│   ├── patterns.md
│   └── templates.md
├── scripts/
│   └── validate_skill.py
├── CONTRIBUTING.md
├── LICENSE
├── README.md
├── README.en.md
├── SECURITY.md
└── SKILL.md
```

- [SKILL.md](SKILL.md)：触发描述、工作流、约束和输出契约。
- [references/presets.md](references/presets.md)：图片类和条件模块预案。
- [references/templates.md](references/templates.md)：默认骨架与可复制模板。
- [references/patterns.md](references/patterns.md)：Vite、Vue、uv、FastAPI、BiliCaption 和 CC Switch 的结构参考。

<a id="validation"></a>

## 验证

仓库自带零依赖校验脚本：

```bash
python scripts/validate_skill.py
git diff --check
```

脚本检查必需文件、技能 frontmatter、Markdown 代码围栏、相对链接、中文章节与锚点、更新日志版本、emoji、私人路径和 logo 格式。GitHub Actions 会在推送和 Pull Request 时自动运行同一套检查。

## 贡献与安全

- 改进流程见 [CONTRIBUTING.md](CONTRIBUTING.md)。
- 安全问题请通过 [私有漏洞报告](https://github.com/foorgange/readme-authoring/security/advisories/new) 提交。

<a id="changelog"></a>

## 更新日志

<details>
<summary>展开完整更新日志</summary>

| 版本 | 主要变化 |
|---|---|
| v1.2.1 | 增加开放编排与伴随模式；未预设请求按用户意图处理，不强加模板或模块 |
| v1.2.0 | 重构规则分层、输出契约与三档完整度；去重 references；新增校验脚本、CI、贡献/安全文档和 Issue/PR 模板；README 增加工作流与输入输出示例 |
| v1.1.3 | 新增 Star History 展示；完善图片类模块总览；仓库定位调整为 README 美化与改写 |
| v1.1.2 | 修复深色主题 logo 对比度；调整标题、语言切换与 logo 顺序；补充跨 harness 降级规则并修正模板 |
| v1.1.1 | 新增本地 logo，并在中英文 README 首屏展示 |
| v1.1.0 | 新增可选模块预案、logo 本地化规则、赞助商/FAQ/Star History 等模板；README 增加中英双语示例 |
| v1.0.0 | 首个版本：事实盘点、澄清流程、首屏模板、徽章规范、折叠更新日志与资源管理 |

</details>

## Star History

可选模块示例：本仓库保留 Star History，展示技能支持的外链动态图表模式。

[![Star History Chart](https://api.star-history.com/svg?repos=foorgange/readme-authoring&type=Date)](https://www.star-history.com/#foorgange/readme-authoring&Date)

## 许可证

[MIT](LICENSE)

Logo 由仓库所有者提供，仅用于本项目展示。
