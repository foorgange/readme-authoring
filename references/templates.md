# README 模板

模板中的占位符必须替换为仓库事实。徽章颜色只是建议，可以按项目气质调整。赞助商、FAQ、Star History、截图墙等模块模板见 `presets.md`，默认不启用。

## 1. 首屏品牌区

```markdown
<h1 align="center">Project Name</h1>

<p align="center">一句话说明项目做什么，以及给谁使用。</p>

<p align="center">
  <img src="assets/logo.svg" width="160" height="48" alt="Project Name">
</p>

<p align="center">
  <a href="RELEASES_URL"><img src="https://img.shields.io/badge/version-1.2.3-2563eb?style=flat-square&labelColor=555" alt="Version: 1.2.3"></a>
  <a href="DOCS_URL"><img src="https://img.shields.io/badge/docs-online-16a34a?style=flat-square&labelColor=555" alt="Documentation"></a>
  <a href="LICENSE_URL"><img src="https://img.shields.io/badge/license-MIT-22c55e?style=flat-square&labelColor=555" alt="License: MIT"></a>
</p>

<p align="center">
  <a href="QUICKSTART_ANCHOR">Quick start</a> ·
  <a href="CONFIG_ANCHOR">Configuration</a> ·
  <a href="CHANGELOG_ANCHOR">Changelog</a>
</p>
```

深色主题下对比不足时，优先把浅色底烘焙进 logo 文件，不使用可能被过滤的行内样式。

如果仓库测试要求第一行必须是 Markdown H1 或包含版本号，保留该约束，例如：

```markdown
# Project Name · v1.2.3
```

不要为了居中效果破坏仓库已有测试。

### 1.1 多语言切换

默认只生成用户当前常用语言的 README。用户明确要求多语言时，在主 README 顶部添加原生语言名链接，并为每种语言创建独立文件：

```markdown
[English](README.en.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Türkçe](README.tr.md) | [Русский](README.ru.md) | [Deutsch](README.de.md)
```

规则：

- 语言名使用该语言的自称，不翻译成当前界面语言。
- 不使用 emoji、地球图标或图片按钮。
- 主 README 使用用户指定或确认的默认语言。
- 语言切换放在标题和一句话简介之后、logo 之前。
- 各语言文件保持相同章节、命令、链接和锚点。
- 每种语言都要单独检查版本、许可证、路径和可执行性。

## 2. 紧凑徽章

适合插件、工具和中小型项目：

```markdown
<a href="RELEASES_URL"><img src="https://img.shields.io/badge/version-1.2.3-2563eb?style=flat-square&labelColor=555" alt="Version: 1.2.3"></a>
<a href="COMPAT_URL"><img src="https://img.shields.io/badge/runtime-%3E%3D1.2-0ea5e9?style=flat-square&labelColor=555" alt="Runtime: >=1.2"></a>
<a href="LICENSE_URL"><img src="https://img.shields.io/badge/license-MIT-22c55e?style=flat-square&labelColor=555" alt="License: MIT"></a>
```

适合大型项目或需要强调状态的经典样式：

```markdown
<a href="RELEASES_URL"><img src="https://img.shields.io/badge/Latest_Version-v1.2.3-blue?style=for-the-badge" alt="Latest Version: v1.2.3"></a>
<a href="REPO_URL"><img src="https://img.shields.io/github/stars/OWNER/REPO?style=for-the-badge&color=181717" alt="GitHub Stars"></a>
<a href="REPO_URL/issues"><img src="https://img.shields.io/github/issues/OWNER/REPO?style=for-the-badge&color=22c55e" alt="Open Issues"></a>
```

Stars 和 Issues 只用于公开仓库，且必须能通过 GitHub 查询到。

## 3. 简介

```markdown
## 简介

**Project Name** 是一个用于 [目标场景] 的 [项目类型]。它帮助 [目标用户] 完成 [具体任务]，不改变 [重要边界]。

适合 [场景 A]、[场景 B] 和 [场景 C]。项目不依赖 [关键限制]，数据保存在 [本地/远端/双方]。
```

控制在一到两段。第二段只写边界、隐私或兼容信息，不重复功能。

## 4. 核心功能

```markdown
## 核心功能

| 能力 | 说明 |
|---|---|
| **能力 A** | 用户能感知到的结果 |
| **能力 B** | 输入、输出或性能边界 |
| **能力 C** | 与同类工具的实际差异 |
| **能力 D** | 稳定性、隐私或兼容特性 |
```

只保留 4–7 行。内部模块名、类名和实现细节放到文档或源码说明中。

## 5. 快速开始

````markdown
## 快速开始

### 环境要求

| 项目 | 要求 |
|---|---|
| Runtime | 实际最低版本 |
| Dependency | 必要依赖 |
| Data | 本地文件 / 数据库 / 无状态 |

### 安装

```bash
# 最短安装命令
```

### 第一个示例

```bash
# 一个可运行示例
```

预期结果：

```text
简短、真实的输出
```
````

命令必须来自真实脚本或包管理器。不要放置多个等价安装方式，除非项目确实需要。

## 6. 配置

```markdown
## 配置

| 配置项 | 说明 | 默认值 |
|---|---|---|
| `option_a` | 只写使用场景和影响 | `default` |
| `option_b` | 说明留空或关闭时的行为 | `default` |
```

只列使用者需要修改的项。完整字段链接到配置文档。

## 7. 更新日志

```markdown
## 更新日志

<details>
<summary>展开完整更新日志</summary>

| 版本 | 主要变化 |
|---|---|
| v1.2.3 | 新增能力；修复问题；调整默认行为 |
| v1.2.2 | 用户可见的修复或改进 |
| v1.2.1 | 用户可见的修复或改进 |

</details>
```

规则：

- 新版本只新增一行，放在表格顶部。
- 不写“优化体验”“增强稳定性”等无法验证的描述。
- 不写内部琐事、个人部署信息或测试数量。
- 不再嵌套 `<details>`。

## 8. 文档、贡献与许可证

```markdown
## 文档

- [快速开始](QUICKSTART_URL)
- [配置说明](CONFIG_URL)
- [常见问题](FAQ_URL)

## 贡献

请阅读 [贡献指南](CONTRIBUTING_URL) 和 [行为规范](CODE_OF_CONDUCT_URL)。

## 许可证

[LICENSE_NAME](LICENSE_URL)
```

没有对应文件时不要生成空链接。致谢可以放在许可证之前，用 2–4 条短列表。
