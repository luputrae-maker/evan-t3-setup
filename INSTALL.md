# Install the portable setup on a Mac

## Prepare the Mac

1. Check your employer’s policy on personal subscriptions, source code, AI services, and third-party MCP servers before using them with work projects. Ask IT for any required packages or approvals. Use the approved installation channels on managed Macs.
2. Install Git, Python 3.11 or newer, and the current supported Node.js LTS for Jev and Node-based MCP servers. Check that all three binaries are on your path.

   ```sh
	git --version
	python3 --version
	node --version
   ```

3. Install the agents you plan to use. Use the official installation instructions for [Claude Code](https://code.claude.com/docs/en/overview), [Codex CLI](https://github.com/openai/codex#installing-and-running-codex-cli), [OpenCode](https://opencode.ai/docs/), and [Cursor Agent CLI](https://cursor.com/blog/cli). Get the official desktop app from [T3 Code](https://t3.codes/) if you want the T3 interface. The base installer can stage config before those tools are installed.
4. Place this checkout in an approved local folder and open a terminal in it. No particular mount, user name, or project directory is required. To have Claude Code run the base setup, open it in this checkout and paste the prompt in [CLAUDE.md](CLAUDE.md).

Homebrew, the T3 Code app, local Figma Desktop MCP, GBrain, Pencil through the Cursor extension, background services, and network access to external providers or registries can be unavailable on a managed Mac. Skip the affected optional integration. Use an approved native provider if T3 or Jev is unavailable. Keep employer projects on approved storage and services.

## Rehearse, install, and verify

Run the scan and inspect what the installer will change.

```sh
	./scripts/secret-scan.sh
	./install.sh --dry-run
```

Run these commands to rehearse against a clean home.

```sh
	test_home="$(mktemp -d)"
	./install.sh --home "$test_home" --dry-run
	./install.sh --home "$test_home"
	./scripts/verify.sh --home "$test_home"
	./install.sh --home "$test_home"
```

After reviewing the dry run, apply and verify against your regular home.

```sh
	./install.sh
	./scripts/verify.sh
```

The installer defaults to `$HOME`. Pass `--home DIR` to select a different location. It links skills from the installed shared store at `~/.agents/skills`. Verification checks each skill in the [skill manifest](pack/skills-manifest.json) and the global instruction blocks. A second install with the same inputs and unchanged files has nothing to apply.

Claude Code, Codex, and OpenCode get managed blocks in their global Markdown files. For Cursor, the installer prepares a local plugin at `~/.cursor/plugins/local/evan-portable/`. If your Cursor build or CLI does not load local plugin rules, run **Open Customize** from the command palette and select **Rules → User Rules**. Older builds list User Rules in Settings. Copy the rendered instructions between the managed markers in `~/.cursor/plugins/local/evan-portable/rules/setup.mdc` into User Rules. When you choose a native provider in T3, its own agent applies its instructions. Verify that it sees them in a fresh session before relying on the policy.

### Resolve a conflict or restore files

Existing MCP entries with the same name take precedence. Review the service address and enabled state in the agent’s MCP settings. An existing entry may point at a different server than the one in the pack.

On upgrade, the installer backs up and removes its untouched YouTrack entries and launcher files. It preserves independently configured entries and launchers. If there is a conflict with a managed file you edited, compare it with the backup and resolve the conflict before retrying.

If the installer reports malformed markers, an unsupported config format, or a path conflict, correct the file or path and rerun the dry run. For OpenCode JSONC with comments, keep a private copy and migrate to valid JSON only if you want the installer to merge it. For symlinks outside the selected home, use a real directory inside that home. Preserve any existing rules or skills you want to keep when resolving a collision.

Review the uninstall dry run before restoring.

```sh
	./install.sh --uninstall --dry-run
	./install.sh --uninstall
```

Pass the same `--home DIR` if you installed to an alternate home. Uninstall removes empty directories recorded when it installed the files. Earlier versions did not record directory ownership, so upgrades can leave empty directories from those installations. Backups stay under `~/.local/state/evan-t3-setup/backups/` in the selected home. Treat that directory as private because it contains original configuration. If a file changed since installation, uninstall stops and preserves the edit. Compare your current file with its backup and merge your edits before retrying, or restore the managed portions manually.

## Sign in to your accounts

Perform these steps yourself, through each approved provider’s flow. Use existing subscriptions and usage settings.

| Account | What to do |
| --- | --- |
| Claude Code | Start `claude` and sign in with your Claude subscription. Use `/login` if needed. |
| Codex and ChatGPT | Run `codex login` and finish the ChatGPT browser sign-in. |
| Cursor | Start `cursor-agent` or `agent`, as installed, and finish the browser sign-in. |
| OpenCode | Start `opencode`, run `/connect`, and connect the approved provider. Select your existing OpenCode Go account if you will use that route. Run `/models` to check the available models. |
| GitHub | If you use GitHub CLI, run `gh auth login` and then `gh auth status`. The GitHub MCP server also needs its supported auth source. |
| Figma | Sign in to the account permitted for the project. Finish the remote MCP authorization in the client, or enable the local desktop server in Figma if you need it and it is allowed. |
| Mobbin | Sign in and authorize the remote MCP connection in the client. |
| Netlify | Sign in to the approved Netlify account and set up the integration’s supported auth source. |
| Atlassian Rovo for Jira and Confluence | Complete browser OAuth yourself after enabling the approved connection. Your company admin may need to allow the client or callback URL. See [Connect Atlassian](#connect-atlassian-for-jira-and-confluence). |

Source instructions for [Claude Code authentication](https://code.claude.com/docs/en/authentication), [Codex authentication](https://developers.openai.com/codex/auth/), [OpenCode providers](https://opencode.ai/docs/providers/), and [GitHub CLI authentication](https://docs.github.com/en/github-cli/github-cli/quickstart).

## Connect MCP servers

The base installer adds Figma and Mobbin definitions to Claude Code and Cursor. It installs the MCP catalog as disabled entries in Codex and OpenCode. For OpenCode, it uses the current nested server format on a fresh home and retains the flat format in an existing legacy config. Run `./install.sh --dry-run --with-local-mcp` before using `--with-local-mcp` to add the optional local servers to Claude Code and Cursor. Prepare the required commands and local settings first. Atlassian uses a separate opt-in for those two clients.

See [pack/mcp.json](pack/mcp.json) for transports, expected command names, and environment variable names. Some local commands in the catalog are adapter names from the old setup. Install an approved server and change the configured command to its installed executable, or provide a local shim under the catalog name. For Pencil, use the MCP executable supplied by its approved Cursor extension. Set values through your approved local environment or provider UI. Enable only servers you need. A verified config entry means the address or command was written. Complete your own connection test after sign-in.

### Connect Atlassian for Jira and Confluence

The pack uses the [official Atlassian Rovo MCP endpoint](https://developer.atlassian.com/cloud/rovo-mcp/guides/getting-started/) at `https://mcp.atlassian.com/v2/mcp`. The installer leaves it disabled in Codex, OpenCode, and the optional T3 merge. Claude Code and Cursor register it only when you opt in because their server files lack a portable, global disabled setting. Wait for company approval before enabling a connection or starting OAuth. [Atlassian OAuth approval guidance](https://support.atlassian.com/rovo/kb/fix-oauth-consent-block-for-atlassian-rovo-mcp-server-in-atlassian-cloud/)

For Claude Code or Cursor, review the dry run, then register the entry.

```sh
	./install.sh --dry-run --enable-atlassian
	./install.sh --enable-atlassian
```

Complete the browser sign-in in the client you plan to use. Confirm the Jira and Confluence sites listed in the Atlassian consent screen.

| Client | Enable and sign in |
| --- | --- |
| Claude Code | Open a fresh session, run `/mcp`, and select `atlassian`. Complete the browser OAuth flow. |
| Cursor | Open MCP settings, select `atlassian`, and start its browser sign-in. |
| Codex | Enable `atlassian` in MCP settings or set `enabled = true` under `[mcp_servers.atlassian]` in `~/.codex/config.toml`. Run `codex mcp login atlassian` and restart the session after signing in. |
| OpenCode | In its active user config, remove `"disabled": true` from the nested `mcp.servers.atlassian` entry or set `"enabled": true` on a legacy flat entry. Run `opencode mcp auth atlassian` and complete sign-in. |
| T3 Code | After the optional settings merge, enable `atlassian` in **Settings → Tools** and use the **Sign in** prompt. If your T3 configuration uses the native client for the connection, sign in through that client. |

See the [Codex MCP guide](https://learn.chatgpt.com/docs/extend/mcp?surface=cli), [OpenCode MCP guide](https://opencode.ai/docs/mcp-servers/), and [T3 Code tool settings](https://github.com/pingdotgg/t3code/blob/main/docs/user/tools.md).

### Configure GitHub and GBrain

The installer adds `mcp-github` and `mcp-gbrain` under `~/.local/bin` when those paths are free. An existing launcher stays in place. New MCP entries use the launcher path under the selected home. Each launcher searches your home bin, `PATH`, and the standard Apple Silicon and Intel Homebrew prefixes. Set `HOMEBREW_PREFIX` for a different Homebrew location.

On upgrades, existing MCP entries keep their configured command. If a GUI client cannot find a bare launcher name, edit that entry to use the absolute path to its launcher under your home, or add `~/.local/bin` to the client's launch environment.

| Launcher | Setup on the target Mac |
| --- | --- |
| `mcp-github` | Put the approved `github-mcp-server` binary on the path. Sign in with `gh auth login` to use the active CLI login at runtime, or supply `GITHUB_PERSONAL_ACCESS_TOKEN` through your approved credential store. |
| `mcp-gbrain` | Install an approved `mcp-remote` executable that supports environment placeholders in headers. Set `GBRAIN_MCP_URL` to the full GBrain MCP endpoint. Use HTTPS for a remote deployment. HTTP is accepted for a loopback endpoint. Supply the complete authorization header value as `GBRAIN_AUTH`, including its scheme when required. |

Provide the environment to the MCP client process through your approved launcher or secret manager. A terminal export only reaches applications started from that terminal. The wrappers keep credentials out of the checkout and server command arguments. [GitHub MCP binary setup](https://github.com/github/github-mcp-server/blob/main/docs/installation-guides/install-claude.md), [mcp-remote configuration](https://github.com/punkpeye/mcp-remote)

### Merge MCP settings into T3 Code

To add the disabled Figma, GBrain, and Atlassian entries to T3, give the installer a settings path relative to the selected home. Substitute the actual path for your T3 profile.

```sh
	./install.sh --dry-run --t3-settings .t3/userdata/settings.json
	./install.sh --t3-settings .t3/userdata/settings.json
	./scripts/verify.sh --t3-settings .t3/userdata/settings.json
```

Quit T3 before changing its settings file on the target Mac. Reopen it afterward and enable any approved services in Settings. The installer does not need your previous T3 profile, pairing data, or chat database. The GBrain entry uses the installed stdio launcher. For a direct HTTP connection, configure the approved endpoint and authentication through T3 instead. [T3 MCP settings guide](https://github.com/pingdotgg/t3code/blob/main/docs/user/tools.md)

## Build optional gstack tools

The base install includes gstack’s source and skill entries. If the Mac allows Bun and dependency downloads, follow the [gstack build guide](GSTACK.md) to compile the local tools. The base pack works without Bun.

## Connect Jev to T3 Code

Jev is optional. Its native T3 adapter uses the TypeSafe classifier and dispatches work to signed-in T3 providers. Bring your approved TypeSafe account, the complete private adapter source, and a compatible T3 build. Continue with manual native provider selection if any dependency is missing or disallowed.

1. Obtain a complete, reviewed private source checkout of the AI Router and its matching T3 adapter. A Git clone of the old checkout alone can omit active adapter files. Verify that `ai_router/` and `integrations/t3-jev/` are present. The adapter needs `agent.mjs`, `bridge-endpoint.mjs`, `classify.py`, `dispatch.mjs`, `policy.mjs`, `prompt.mjs`, `quota.mjs`, and `router.mjs`. Transfer only reviewed source and tests. Keep the old configuration, Keychain, session files, logs, backups, and caches off the transfer.
2. Review the adapter code for absolute paths and private examples. In `router.mjs`, point the work prompt at this Mac’s installed skill paths and remove project-specific examples. In `agent.mjs`, use the installed Python executable if the version at `/usr/bin/python3` is unsuitable. Keep the bridge validation enabled.
3. Build a fresh, private JSON config outside this repository. Set `home` to the actual T3 data directory, `stateDir` to a new private directory under it, and `skillsRoot` to the installed skill root used by the adapter’s prompt. Set `bridge.executable` and `bridge.entrypoint` to the actual executable and server entrypoint of the corresponding signed T3 build. Set `bridge.endpointOrigin` to that profile’s loopback origin. Set `profiles` to reviewed entries with `id`, `provider`, `model`, and `options`. The adapter expects provider keys `claudeAgent`, `codex`, `cursor`, and `opencode`. Use model IDs and options offered by the installed T3 build. The adapter reads literal paths, so expand any home or app directory reference before saving the file. Port any desired tier and quota policy fields from reviewed source or documentation. Keep third-party Cursor usage disabled unless it is already authorized. Use `routingLog` only if local routing logs are allowed.
4. Provision your approved TypeSafe API credential through Keychain Access on this Mac. The existing adapter reads the Keychain service `ai-router.jev` with the account field `JEV_API_KEY`. Enter the value directly in Keychain and use the approval flow your employer permits. Keep the value out of the JSON file, terminal command line, and chat.
5. In T3, sign in to and enable Claude Code, Codex, Cursor, and OpenCode as allowed. In **Settings → Providers → Add provider → Show more → Local ACP command**, register a provider named **Jev Auto**. Use the absolute path from `command -v node` as the executable and the absolute path to `integrations/t3-jev/agent.mjs` as its only argument. Set `JEV_T3_CONFIG` in the provider environment to the absolute path to the new config. Add `auto` under **Custom models** if needed. Keep the permission mode at your approved setting. [T3 ACP provider guide](https://github.com/pingdotgg/t3code/blob/main/docs/user/providers-acp.md)
6. Open a fresh T3 thread with **Jev Auto**, run `/jev-status`, and check that the expected providers are eligible. With permission to use the TypeSafe service, try a small request in a non-confidential test project. Check that Jev shows the selected provider and model and returns a native child result. Current T3 releases can change the bridge contract. If the adapter rejects the executable, entrypoint, or loopback origin, verify the release and match the private adapter to it before retrying.

T3 supplies the native bridge authorization variables at runtime. The routing service receives the request and selected conversation context, so apply your organization’s rules to what you send. Jev and the providers use their existing usage arrangements. The portable pack does not start a router daemon, install a launcher, or change billing.

## Check changed files for AI slop

Run the installed heuristic check from the project you are working on. The portable repository contains examples of patterns the check flags. Pass explicit files when checking changes to the pack itself.

```sh
	"$HOME/.local/share/evan-t3-setup/antislop-check"
```

Investigate any flagged filler comments, generic copy, emoji-heavy UI, purple gradients, or hardcoded colors. Use project tokens where applicable. The script exits nonzero when it finds a signal. Pass explicit paths to review a subset or use `--base REF` to compare against a different Git revision. Read the actual diff and inspect rendered screens at the project’s supported widths.
