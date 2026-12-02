<h1 align="center">readme-authoring</h1>

<p align="center">A fact-first README beautification and refactoring Skill for cleaner, more professional repository homepages.</p>

<p align="center">
  <a href="README.md">简体中文</a> | <a href="README.en.md">English</a>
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

<p align="center"><sub>This README was generated with the readme-authoring skill as a working example.</sub></p>

<p align="center">
  <a href="#install">Install</a> ·
  <a href="#usage">Usage</a> ·
  <a href="#workflow">Workflow</a> ·
  <a href="#presets">Optional modules</a> ·
  <a href="#validation">Validation</a> ·
  <a href="#changelog">Changelog</a>
</p>

---

## Introduction

`readme-authoring` is a fact-first `SKILL.md` for writing, beautifying, and refactoring GitHub README files. It verifies versions, licenses, dependencies, commands, and repository constraints before organizing titles, summaries, badges, images, multilingual navigation, and changelogs.

The skill works for open-source libraries, plugins, CLIs, frameworks, and internal tools. It uses the user's current language by default and stays restrained. Multilingual navigation, sponsors, FAQ, Star History, and other modules are added only when explicitly requested. Presets are aids, not a whitelist: unanticipated requests follow the user's intent without forcing a template.

## Core features

| Capability | What it does |
|---|---|
| **Fact-first** | Extracts real versions, licenses, dependencies, and test constraints |
| **Structural refactoring** | Uses minimal, standard, and rich tiers to remove repetition and empty copy |
| **Header template** | Title, summary, language switcher, logo, badges, and quick links |
| **Language switching** | Single language by default; native-name switcher when requested |
| **Image and module presets** | Handles logos, screenshots, demos, sponsors, and Star History on demand |
| **Maintainable output** | Collapsed changelog, relative paths, reusable templates, and a validator |
| **Open orchestration** | Complements existing Agent workflows and handles unanticipated requests without forcing a template |

## Input and output examples

| User request | What the skill reads | Output change |
|---|---|---|
| “This homepage is cluttered. Trim it down.” | README, metadata, license, and test constraints | Merges duplicate sections while keeping install, configuration, and license |
| “Add Chinese and English with a language switcher.” | Current language, file structure, links, and anchors | Creates an English README and a native-name switcher |
| “I have sponsor logos. Add a sponsor section.” | Sponsor facts, logo files, links, and disclosure requirements | Localizes logos and creates a table or collapsed section |

<a id="workflow"></a>

## Workflow

1. **Inventory facts**: Read repository files and verify versions, licenses, commands, and constraints.
2. **Clarify ambiguity**: Ask only about decisions that change the result, with recommended defaults.
3. **Choose a structure**: Select a minimal, standard, or rich tier for the project type.
4. **Draft and handle assets**: Use templates and presets for images and conditional modules.
5. **Review and deliver**: Check links, code fences, bilingual structure, privacy, and rendering.

## Open orchestration

- Unanticipated README requests are accepted without forcing the default structure.
- When another Agent workflow already handles the README, this skill adds facts, review, validation, and gap filling.
- Only facts, privacy, user intent, and executability are non-negotiable; headings, modules, and style remain flexible.
- One-off custom solutions do not automatically become new presets, avoiding rule sprawl.

<a id="install"></a>

## Install

For Claude Code, clone the repository into the user-level skills directory:

```bash
git clone https://github.com/foorgange/readme-authoring.git ~/.claude/skills/readme-authoring
```

Other common locations:

| Harness | Skills directory |
|---|---|
| Generic Agents directory | `~/.agents/skills/` |
| Claude Code | `~/.claude/skills/` |
| Codex | `~/.codex/skills/` |
| Gemini | `~/.gemini/skills/` |
| OpenCode | `~/.config/opencode/skills/` |
| ZCode | `~/.zcode/skills/` |

Paths may vary by harness version. Check the official documentation, then restart the harness or wait for its skill scanner.

<a id="usage"></a>

## Usage

The skill triggers automatically for requests such as:

- “Write a README for this project.”
- “This repository homepage is cluttered. Trim it down.”
- “Add a title, short summary, and badges.”
- “Add Chinese and English versions with a language switcher.”
- “Move the changelog into a collapsed table.”
- “I have sponsor logos. Add a sponsor section.”
- “Review the README without changing files.”
- “Add README validation to the existing Agent workflow.”

If your harness supports slash commands, invoke it explicitly:

```text
/readme-authoring Rewrite the README for this project
```

Otherwise, say “Use readme-authoring to rewrite this repository's README.”

See [SKILL.md](SKILL.md) for the complete rules.

<a id="presets"></a>

## Optional modules

[references/presets.md](references/presets.md) contains patterns for common requests. Display modules such as sponsors, FAQ, and Star History stay out by default; documentation, security, and contribution links appear only when their files exist.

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

- [SKILL.md](SKILL.md): triggers, workflow, constraints, and output contract.
- [references/presets.md](references/presets.md): image and conditional module patterns.
- [references/templates.md](references/templates.md): default structure and copy-ready templates.
- [references/patterns.md](references/patterns.md): structural references from Vite, Vue, uv, FastAPI, BiliCaption, and CC Switch.

<a id="validation"></a>

## Validation

The repository includes a zero-dependency validator:

```bash
python scripts/validate_skill.py
git diff --check
```

It checks required files, skill frontmatter, Markdown code fences, relative links, bilingual sections and anchors, changelog versions, emoji, private paths, and logo format. GitHub Actions runs the same checks on pushes and pull requests.

## Contributing and security

- Follow [CONTRIBUTING.md](CONTRIBUTING.md) for changes.
- Report security issues through [private vulnerability reporting](https://github.com/foorgange/readme-authoring/security/advisories/new).

<a id="changelog"></a>

## Changelog

<details>
<summary>Show full changelog</summary>

| Version | Changes |
|---|---|
| v1.2.1 | Added open orchestration and companion mode; unanticipated requests follow user intent without forced templates or modules |
| v1.2.0 | Reorganized rule tiers, output contract, and completeness levels; deduplicated references; added validator, CI, contribution/security docs, and Issue/PR templates; expanded README workflow and examples |
| v1.1.3 | Added Star History, an image-module overview, and a clearer README beautification focus |
| v1.1.2 | Fixed dark-theme logo contrast and header order; added cross-harness fallbacks and corrected templates |
| v1.1.1 | Added a local logo to both language versions of the README |
| v1.1.0 | Added optional module presets, local logo rules, sponsor/FAQ/Star History templates, and a bilingual README example |
| v1.0.0 | Initial release: fact inventory, clarification flow, header template, badge rules, collapsed changelog, and asset handling |

</details>

## Star History

Optional module example: this repository keeps Star History to demonstrate the supported external dynamic chart pattern.

[![Star History Chart](https://api.star-history.com/svg?repos=foorgange/readme-authoring&type=Date)](https://www.star-history.com/#foorgange/readme-authoring&Date)

## License

[MIT](LICENSE)

The logo was provided by the repository owner for this project.
