# Evan’s portable T3 setup

Use this private repository to set up the same product, design, development, and CPO workflows on another Mac. Install the shared skills and global instructions once. Then open any project in a supported agent and start from that project’s own rules.

The base install works with Claude Code, Codex, and OpenCode. It also prepares Cursor instructions, skills, and a local plugin. T3 Code can use the native providers directly. Jev is an optional connection to a separate private source checkout and the TypeSafe service.

| Path | What it contains |
| --- | --- |
| [CLAUDE.md](CLAUDE.md) | The one-message setup prompt and instructions for Claude Code |
| [INSTALL.md](INSTALL.md) | Install, verify, restore, and connect accounts and optional tools |
| [pack/](pack/) | Portable skills, global instructions, agent files, and MCP definitions |
| [Skill manifest](pack/skills-manifest.json) | Exported skills, source categories, and exclusions |
| [install.sh](install.sh) | Home-scoped install, dry run, and uninstall |
| [scripts/](scripts/) | Verification, secret scanning, and anti-slop checks |

The global instructions require anti-AI-slop and pstack for code changes. For product work, start with the decision, audience, evidence, and success measure. For UI and copy, use the project’s design tokens and language. Check the rendered product and run the project’s existing checks before calling the work done.

The skill manifest inventories the supported local skill stores. Install gstack from its upstream repository. Set up any provider, integration, or memory service with its own sign-in on the target Mac. Existing projects, personal storage layouts, provider state, and application data stay on their original machines.
