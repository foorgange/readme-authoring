<h1 align="center">readme-authoring</h1>

<p align="center">A README beautification and rewriting Skill for cleaner, more professional repository homepages.</p>

<p align="center">
  <a href="README.md">简体中文</a> | <a href="README.en.md">English</a>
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

<p align="center"><sub>This README was generated with the readme-authoring skill as a working example.</sub></p>

<p align="center">
  <a href="#install">Install</a> ·
  <a href="#usage">Usage</a> ·
  <a href="#presets">Optional modules</a> ·
  <a href="#changelog">Changelog</a>
</p>

---

## Introduction

`readme-authoring` is a portable `SKILL.md` focused on beautifying and rewriting README files. It extracts project facts first, then restructures titles, summaries, badges, images, multilingual navigation, and changelogs so repository homepages are easier to scan.

The skill works for open-source libraries, plugins, CLIs, frameworks, and internal tools. It uses the user's current language by default. When multiple languages are explicitly requested, it creates separate language files and a native-name language switcher.

## Core features

| Capability | What it does |
|---|---|
| **Fact-first** | Extracts version, license, dependencies, and test constraints from the repository |
| **Header template** | Centered title, one-line summary, trusted badges, and quick links |
| **Language switching** | Single language by default; native-name switcher when requested |
| **Optional presets** | Sponsors, FAQ, Star History, screenshot walls, and more only when requested |
| **Local assets** | Stores logos, screenshots, and demo media in dedicated directories with relative paths and theme contrast checks |
| **Collapsed changelog** | Keeps every release in one table |
| **Clarification and review** | Asks only about decisions that affect the result, then runs a checklist |

<a id="install"></a>

## Install

For Claude Code, clone the repository into the user-level skills directory:

```bash
git clone https://github.com/foorgange/readme-authoring.git ~/.claude/skills/readme-authoring
```

Other common locations:

| Harness | Skills directory |
|---|---|
| Claude Code | `~/.claude/skills/` |
| Codex | `~/.codex/skills/` |
| Gemini | `~/.gemini/skills/` |
| OpenCode | `~/.config/opencode/skills/` |
| ZCode | `~/.zcode/skills/` |

Restart the harness or wait for its skill scanner to discover the directory.

<a id="usage"></a>

## Usage

The skill triggers automatically for requests such as:

- “Write a README for this project.”
- “This repository homepage is cluttered. Trim it down.”
- “Add a title, short summary, and badges.”
- “Add Chinese and English versions with a language switcher.”
- “Move the changelog into a collapsed table.”
- “I have sponsor logos. Add a sponsor section.”

You can also invoke it explicitly:

```text
/readme-authoring Rewrite the README for this project
```

The skill reads repository facts first. It asks only when language, audience, structure, license, or another decision would change the result.

## Skill rules

- No emoji.
- No empty claims such as “powerful,” “all-in-one,” or “next-generation.”
- The first screen must explain what the project is, who it serves, and how to start.
- Every badge needs a real data source and alternative text.
- User-provided images are stored locally by default, not hotlinked, and checked for dark-theme contrast.
- The changelog uses one collapsed table.
- Optional modules stay out unless requested or supported by repository facts.
- Private information, local paths, keys, and server details never enter the README.

<a id="presets"></a>

## Optional modules

`references/presets.md` contains patterns for common requests. Display modules such as sponsors, FAQ, and Star History stay out by default; documentation, security, and contribution links appear only when their files exist.

| Module | Trigger | Default treatment |
|---|---|---|
| Logo | User provides a logo | Store under `assets/`, use a relative path and fixed dimensions |
| Sponsors | User provides real sponsors | Local logos, table layout, collapsed when the list is long |
| FAQ | User asks for common questions | One collapsed block per question |
| Star History | User asks for a richer page | Star History SVG chart |
| Screenshot wall | User provides screenshots | Store under `assets/screenshots/`, normalize widths |
| Demo GIF / video | User provides demo media | Store locally and constrain size to protect page speed |
| Roadmap | User asks for one | Status table without unconfirmed dates |
| Benchmarks | User asks for them | Include environment, version, and reproduction command |
| Security | `SECURITY.md` exists | Link to the file instead of copying it |
| Contributing | `CONTRIBUTING.md` exists | Link to the file instead of copying it |

## Repository structure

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

- `SKILL.md`: trigger description, workflow, and hard rules.
- `references/presets.md`: optional patterns for logos, sponsors, FAQ, Star History, and more.
- `references/templates.md`: header, badge, multilingual, installation, configuration, and changelog templates.
- `references/patterns.md`: patterns from the public READMEs of Vite, Vue, uv, FastAPI, BiliCaption, and CC Switch.

<a id="changelog"></a>

## Changelog

<details>
<summary>Show full changelog</summary>

| Version | Changes |
|---|---|
| v1.1.3 | Added Star History, an image-module overview, and a clearer README beautification focus |
| v1.1.2 | Fixed dark-theme logo contrast and header order; added cross-harness fallbacks and corrected templates |
| v1.1.1 | Added a local logo to both language versions of the README |
| v1.1.0 | Added optional module presets, local logo rules, sponsor/FAQ/Star History templates, and a bilingual README example |
| v1.0.0 | Initial release: fact inventory, clarification flow, header template, badge rules, collapsed changelog, and asset handling |

</details>

## Star History

[![Star History Chart](https://api.star-history.com/svg?repos=foorgange/readme-authoring&type=Date)](https://www.star-history.com/#foorgange/readme-authoring&Date)

## License

[MIT](LICENSE)

The logo was provided by the repository owner for this project.
