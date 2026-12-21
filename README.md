# Evan’s portable T3 setup

Use this private repository to set up the same product, design, development, and CPO workflows on another Mac. Install the shared skills and global instructions once. Then open any project in a supported agent and start from that project’s own rules.

The base install works with Claude Code, Codex, and OpenCode. It also prepares Cursor instructions, skills, and a local plugin. T3 Code can use the native providers directly. Jev is an optional connection to a separate private source checkout and the TypeSafe service.

| Path | What it contains |
| --- | --- |
| [CLAUDE.md](CLAUDE.md) | The one-message setup prompt and instructions for Claude Code |
| [INSTALL.md](INSTALL.md) | Install, verify, restore, and connect accounts and optional tools |
| [GSTACK.md](GSTACK.md) | Build optional tools from the bundled gstack source |
| [pack/](pack/) | Portable skills, global instructions, agent files, and MCP definitions |
| [Skill manifest](pack/skills-manifest.json) | Exported skills, source categories, and exclusions |
| [install.sh](install.sh) | Home-scoped install, dry run, and uninstall |
| [scripts/](scripts/) | Verification, secret scanning, and anti-slop checks |

The global instructions require anti-AI-slop and pstack for code changes. For product work, start with the decision, audience, evidence, and success measure. For design work, use gstack’s design consultation or design review to challenge the direction. Use Figma, Mobbin, and the existing product for references, then compare your work with the project’s design system and inspect the rendered result.

The skill manifest inventories the supported local skill stores. The base pack includes gstack’s source and skill entries. Atlassian Rovo connects Jira and Confluence after you enable it and complete browser OAuth with your approved work account. Existing projects, personal storage layouts, provider state, and application data stay on their original machines. [Atlassian setup](INSTALL.md#connect-atlassian-for-jira-and-confluence)
