<h1 align="center">readme-authoring</h1>

<p align="center">撰写和改写 README 的 Agent Skill，让仓库首页简洁、专业、易扫读。</p>

<p align="center">
  <a href="https://github.com/foorgange/readme-authoring"><img src="https://img.shields.io/badge/Skill-readme--authoring-blueviolet?style=flat-square&labelColor=555" alt="Skill: readme-authoring"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-22c55e?style=flat-square&labelColor=555" alt="License: MIT"></a>
  <a href="https://github.com/foorgange/readme-authoring/stargazers"><img src="https://img.shields.io/github/stars/foorgange/readme-authoring?style=flat-square&labelColor=555&color=181717" alt="GitHub Stars"></a>
  <a href="https://github.com/foorgange/readme-authoring/issues"><img src="https://img.shields.io/github/issues/foorgange/readme-authoring?style=flat-square&labelColor=555&color=16a34a" alt="Open Issues"></a>
</p>

<p align="center">
  <a href="#安装">安装</a> ·
  <a href="#使用">使用</a> ·
  <a href="#技能规则">规则</a> ·
  <a href="#更新日志">更新日志</a>
</p>

---

## 简介

`readme-authoring` 是一个通用的 `SKILL.md` 技能，用于撰写、改写和精简 GitHub README。它把项目事实、读者问题和仓库约束放在文案之前，输出稳定的信息结构，而不是堆砌形容词。

技能适用于开源库、插件、CLI、框架和内部工具。支持 Claude Code、Codex、Gemini、OpenCode、ZCode 等使用 `SKILL.md` 的 harness。

## 核心功能

| 能力 | 说明 |
|---|---|
| **事实优先** | 从版本、许可证、依赖和测试中提取真实信息 |
| **首屏模板** | 居中标题、一句话介绍、少量可信徽章和快速入口 |
| **澄清流程** | 只对影响成稿的未知项弹窗询问 |
| **文档精简** | 删除重复介绍、空泛章节和营销文案 |
| **多语言切换** | 默认沿用用户常用语言；明确要求多语言时生成顶部点击切换 |
| **折叠更新日志** | 所有版本保留在一个表格中 |
| **资源管理** | 图片先下载到统一目录，验证后本地化 |

## 安装

把仓库克隆到目标 harness 的用户级技能目录：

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

## 使用

技能会在以下场景自动触发：

- “帮我写一个 README。”
- “这个仓库首页太乱了，精简一下。”
- “加上标题、简介和徽章。”
- “把更新日志改成折叠表格。”
- “参考知名开源项目优化仓库介绍。”

也可以显式调用：

```text
/readme-authoring 为这个项目改写 README
```

技能会先读取仓库事实；只有语言、受众、结构或许可证等关键信息不明确时，才会弹窗询问。

## 技能规则

- 默认使用用户当前常用语言；多语言必须使用顶部原生语言名点击切换。
- 不使用 emoji。
- 不写“强大”“一站式”“赋能”“极致”等空泛文案。
- 首屏只回答项目是什么、给谁用、如何开始。
- 徽章必须有真实数据源和替代文本。
- 更新日志统一为一个默认折叠表格。
- 下载资源统一先放到用户下载目录下的独立临时文件夹，验证后再进入仓库。
- 不公开私人信息、本地路径、密钥或服务器信息。

## 目录结构

```text
readme-authoring/
├── SKILL.md
└── references/
    ├── templates.md
    └── patterns.md
```

- `SKILL.md`：触发描述、工作流和硬性规则。
- `references/templates.md`：首屏、徽章、安装、配置和更新日志模板。
- `references/patterns.md`：Vite、Vue、uv、FastAPI 和 BiliCaption 的公开 README 模式。

## 更新日志

<details>
<summary>展开完整更新日志</summary>

| 版本 | 主要变化 |
|---|---|
| v1.0.0 | 首个版本：事实盘点、澄清流程、首屏模板、徽章规范、折叠更新日志与资源管理 |

</details>

## 许可证

[MIT](LICENSE)
