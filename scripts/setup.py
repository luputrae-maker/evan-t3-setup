import argparse
import json
import os
import re
import sys
import tomllib
from pathlib import Path

from home_state import (
    MANIFEST, PENDING, STATE, Entry, Home, SetupError, commit, decode_json,
    encode_json, fingerprint, read_snapshot, recover,
)

PACK = Path(__file__).resolve().parents[1] / "pack"
SHARED = Path(".agents/skills")
CLIENTS = {
    "claude": Path(".claude"),
    "codex": Path(".codex"),
    "opencode": Path(".config/opencode"),
    "cursor": Path(".cursor"),
}
CURSOR_PLUGIN = Path(".cursor/plugins/local/evan-portable")
LOCAL_BIN = Path(".local/bin")
RETIRED_SERVER = "youtrack"
RETIRED_FILES = (LOCAL_BIN / "mcp-youtrack", Path("mcp-shims/discover-ttl-shim.py"))
BEGIN = "<!-- evan-portable-setup:begin -->"
END = "<!-- evan-portable-setup:end -->"
REQUIRED_SKILLS = (
    "anti-ai-slop", "antislop", "antislop-ui", "antislop-copywriting",
    "avoid-ai-design", "evan-quality-bar", "poteto-mode", "architect",
    "gstack", "hallmark", "design-taste-frontend",
)
POLICIES = ("evan-quality-bar", "pstack-auto", "multiagent-auto", "no-slop", "startup-quality")


def replace_block(original, instructions):
    newline = "\r\n" if "\r\n" in original else "\n"
    block = newline.join([BEGIN, *instructions.splitlines(), END])
    if BEGIN not in original and END not in original:
        separator = "" if not original or original.endswith(newline * 2) else newline
        if original and not original.endswith(newline):
            separator += newline
        return original + separator + block + newline
    if original.count(BEGIN) != 1 or original.count(END) != 1:
        raise SetupError("Conflicting instruction markers")
    match = re.search(r"(?m)^" + BEGIN + r"\r?$[\s\S]*?^" + END + r"(?=\r?$)", original)
    if not match:
        raise SetupError("Malformed managed instruction block")
    return original[:match.start()] + block + original[match.end():]


def server_def(spec, client):
    if "url" in spec:
        url = spec["url"]
        if client == "t3":
            return {"enabled": False, "transport": {"type": "http", "url": url, "headers": []}}
        if client.startswith("opencode"):
            result = {"type": "remote", "url": url}
            state = {"disabled": True} if client == "opencode" else {"enabled": False}
            result.update(state)
            if url.startswith("http://127.0.0.1:"):
                result["oauth"] = False
            return result
        return {"type": "http", "url": url} if client == "claude" else {"url": url}

    command = spec["command"]
    args = spec.get("args", [])
    if client == "t3":
        return {"enabled": False, "transport": {"type": "stdio", "command": command, "args": args, "env": []}}
    if client.startswith("opencode"):
        state = {"disabled": True} if client == "opencode" else {"enabled": False}
        return {"type": "local", "command": [command, *args], **state}
    result = {"command": command, "args": args}
    if client == "claude":
        result["type"] = "stdio"
    if client == "codex" and spec.get("env_names"):
        result["env_vars"] = spec["env_names"]
    return result


def server_map(data, key, path):
    servers = data.setdefault(key, {})
    if not isinstance(servers, dict):
        raise SetupError(f"Expected an MCP server map at {path}")
    return servers


def merge_json(current, path, key, desired, preserve, nested=False, retire=False):
    data = decode_json(current, path)
    servers = server_map(data, key, path)
    legacy = servers if nested else {}
    if nested:
        servers = server_map(legacy, "servers", path)
    if retire:
        servers.pop(RETIRED_SERVER, None)
        legacy.pop(RETIRED_SERVER, None)
    existing = {**legacy, **servers}
    for name in desired.keys() & existing.keys():
        if not isinstance(existing[name], dict):
            raise SetupError(f"Invalid existing MCP entry {name} at {path}")
        preserve(path, name)
    missing = {name: spec for name, spec in desired.items() if name not in existing}
    if not missing and current and not retire:
        return current
    servers.update(missing)
    return Entry.file(encode_json(data), current.mode if current else 0o600)


def merge_toml(current, path, desired, preserve, retire=False):
    if current and current.kind != "file":
        raise SetupError(f"Expected a regular file at {path}")
    original = current.content.decode() if current else ""
    try:
        data = tomllib.loads(original)
    except ValueError:
        raise SetupError(f"Invalid TOML at {path}") from None
    existing = server_map(data, "mcp_servers", path)
    if retire:
        original, removed = re.subn(
            r"(?m)^\[mcp_servers\.youtrack\]\n(?:"
            r"(?:enabled|command|args|env_vars) = [^\n]*\n)+",
            "",
            original,
            count=1,
        )
        if removed != 1 or RETIRED_SERVER in tomllib.loads(original).get("mcp_servers", {}):
            raise SetupError(f"Could not safely retire the previous MCP entry at {path}")
        existing.pop(RETIRED_SERVER)
    for name in desired.keys() & existing.keys():
        if not isinstance(existing[name], dict):
            raise SetupError(f"Invalid existing MCP entry {name} at {path}")
        preserve(path, name)
    blocks = []
    for name, definition in desired.items():
        if name not in existing:
            fields = [f"{key} = {json.dumps(value, ensure_ascii=False)}" for key, value in definition.items()]
            blocks.append("\n".join([f"[mcp_servers.{name}]", "enabled = false", *fields]))
    if not blocks and not retire:
        return current
    merged = original
    if blocks:
        merged += ("\n\n" if original else "") + "\n\n".join(blocks) + "\n"
    try:
        tomllib.loads(merged)
    except ValueError:
        raise SetupError(f"Cannot extend {path}. Move inline MCP definitions into TOML tables first.") from None
    return Entry.file(merged.encode(), current.mode if current else 0o600)


def has_retired_server(entry, path, key, client):
    if entry is None:
        return False
    if client == "codex":
        data = tomllib.loads(entry.content.decode())
    else:
        data = decode_json(entry, path)
    servers = server_map(data, key, path)
    return RETIRED_SERVER in servers or (
        client.startswith("opencode") and RETIRED_SERVER in servers.get("servers", {})
    )


def retire_server(home, path, current, key, client, records):
    record = records.get(str(path))
    if client == "t3" or not record or fingerprint(current) != record["installed"]:
        return False
    if not has_retired_server(current, path, key, client):
        return False
    original = read_snapshot(home, record["backup"], record["original"])
    return not has_retired_server(original, path, key, client)


def payload(home, options, records, preserve):
    instructions = (PACK / "instructions.md").read_text()
    for name in POLICIES:
        if f"<!-- {name}:begin -->" not in instructions or f"<!-- {name}:end -->" not in instructions:
            raise SetupError(f"Missing required instruction section {name}")
    inventory = PACK / "skills-manifest.json"
    exported = decode_json(Entry.file(inventory.read_bytes()), inventory.name).get("exported")
    if not isinstance(exported, dict):
        raise SetupError("Expected an exported skill map in skills-manifest.json")
    skills = {path.parent.name for path in (PACK / "skills").glob("*/SKILL.md") if path.is_file()}
    absent = sorted((set(REQUIRED_SKILLS) | exported.keys()) - skills)
    if absent:
        raise SetupError(f"Missing required skills: {', '.join(absent)}")
    unlisted = sorted(skills - exported.keys())
    if unlisted:
        raise SetupError(f"Skills missing from the manifest: {', '.join(unlisted)}")
    checker = Path(__file__).with_name("antislop-check")
    desired = {Path(".local/share/evan-t3-setup/antislop-check"): (Entry.file(checker.read_bytes(), 0o700), False)}

    for path in RETIRED_FILES:
        record = records.get(str(path))
        if not record:
            continue
        current = home.read(path)
        if current and fingerprint(current) == record["installed"]:
            desired[path] = (read_snapshot(home, record["backup"], record["original"]), False)

    for root, destination in ((PACK / "home", Path()), (PACK / "skills", SHARED)):
        for source in sorted(root.rglob("*")):
            if source.is_symlink():
                raise SetupError(f"Unexpected symlink in pack: {source.relative_to(PACK)}")
            if not source.is_file():
                continue
            relative = destination / source.relative_to(root)
            if relative.parent == LOCAL_BIN:
                existing = home.path(relative)
                if existing.is_symlink() or existing.exists():
                    preserve(relative)
                    continue
            mode = 0o700 if source.stat().st_mode & 0o111 else 0o600
            desired[relative] = (Entry.file(source.read_bytes(), mode), False)
    for skill in sorted(exported):
        metadata = exported[skill]
        if not isinstance(metadata, dict):
            raise SetupError(f"Invalid skill metadata for {skill}")
        clients = metadata.get("clients", list(CLIENTS))
        if not isinstance(clients, list) or not clients or any(name not in CLIENTS for name in clients):
            raise SetupError(f"Invalid skill client list for {skill}")
        variants = metadata.get("client_paths", {})
        if not isinstance(variants, dict) or variants.keys() - set(clients):
            raise SetupError(f"Invalid skill client paths for {skill}")
        for name in clients:
            source = Path(variants.get(name, skill))
            if source.is_absolute() or ".." in source.parts or not (PACK / "skills" / source / "SKILL.md").is_file():
                raise SetupError(f"Missing or invalid {name} skill source for {skill}")
            link = CLIENTS[name] / "skills" / skill
            target = os.path.relpath(SHARED / source, link.parent)
            desired[link] = (Entry.link(target), False)
        if "integration_path" in metadata:
            link = Path(metadata["integration_path"])
            if not link.is_relative_to(".agents/integration-skills") or ".." in link.parts or link in desired:
                raise SetupError(f"Invalid integration skill alias for {skill}")
            target = os.path.relpath(SHARED / skill, link.parent)
            desired[link] = (Entry.link(target), False)

    rules = [
        CLIENTS["claude"] / "CLAUDE.md", CLIENTS["codex"] / "AGENTS.md", CLIENTS["opencode"] / "AGENTS.md",
        CURSOR_PLUGIN / "rules/setup.mdc",
    ]
    instructions = instructions.replace("${PORTABLE_HOME}", str(home.root))
    for path in rules:
        current = home.read(path)
        if current and current.kind != "file":
            raise SetupError(f"Expected a regular file at {path}")
        prefix = "---\ndescription: Evan's project workflow\nalwaysApply: true\n---\n\n" if path.suffix == ".mdc" else ""
        original = current.content.decode() if current else prefix
        updated = replace_block(original, instructions)
        desired[path] = (Entry.file(updated.encode(), current.mode if current else 0o600), True)
    plugin = {"name": "evan-portable", "description": "Global project workflow", "rules": "./rules/"}
    desired[CURSOR_PLUGIN / ".cursor-plugin/plugin.json"] = (Entry.file(encode_json(plugin)), False)

    catalog = json.loads((PACK / "mcp.json").read_text())
    opencode = CLIENTS["opencode"] / "opencode.json"
    opencode_jsonc = opencode.with_suffix(".jsonc")
    if home.read(opencode_jsonc):
        if home.read(opencode):
            raise SetupError("Both OpenCode JSON and JSONC files exist. Choose one before merging.")
        opencode = opencode_jsonc
    opencode_data = server_map(decode_json(home.read(opencode), opencode), "mcp", opencode)
    opencode_client = "opencode" if not opencode_data or "servers" in opencode_data else "opencode-legacy"
    hosts = {
        "claude": (Path(".claude.json"), "mcpServers"),
        "cursor": (CLIENTS["cursor"] / "mcp.json", "mcpServers"),
        opencode_client: (opencode, "mcp"),
        "codex": (CLIENTS["codex"] / "config.toml", "mcp_servers"),
    }
    if options.get("t3_settings"):
        path = Path(options["t3_settings"])
        if path.name != "settings.json" or path in desired or path.is_relative_to(STATE):
            raise SetupError("Use the existing HOME-relative T3 settings.json path")
        if home.read(path) is None:
            raise SetupError(f"T3 settings file is missing at {path}")
        hosts["t3"] = (path, "mcpServers")
    for client, (path, key) in hosts.items():
        servers = {}
        for name, spec in catalog.items():
            if client == "t3" and not spec.get("t3"):
                continue
            if client in ("claude", "cursor"):
                if spec.get("opt_in") and not options.get("enable_atlassian"):
                    continue
                if not (spec.get("default") or options.get("with_local_mcp")):
                    continue
            if spec.get("home_command"):
                target = LOCAL_BIN / spec["command"]
                if target.parent != LOCAL_BIN:
                    raise SetupError(f"Invalid local MCP command for {name}")
                spec = {**spec, "command": str(home.root / target)}
            servers[name] = server_def(spec, client)
        current = home.read(path)
        retire = retire_server(home, path, current, key, client, records)
        merged = (merge_toml(current, path, servers, preserve, retire=retire) if client == "codex"
                  else merge_json(current, path, key, servers, preserve, nested=client == "opencode", retire=retire))
        desired[path] = (merged, True)
    return desired, len(skills)


def install_changes(home, desired, manifest):
    changes = {}
    for path, (entry, merge) in desired.items():
        previous = home.read(path)
        if previous == entry:
            continue
        record = manifest["files"].get(str(path))
        if record and fingerprint(previous) != record["installed"]:
            raise SetupError(f"Managed file changed since installation: {path}")
        if previous and not (merge or record):
            if previous.kind == entry.kind and previous.content == entry.content:
                continue
            raise SetupError(f"Existing file would be overwritten: {path}")
        changes[path] = (previous, entry)
    return changes


def uninstall_changes(home, manifest):
    changes = {}
    for name, record in manifest.get("files", {}).items():
        path = Path(name)
        current = home.read(path)
        if fingerprint(current) == record["original"]:
            continue
        if fingerprint(current) != record["installed"]:
            raise SetupError(f"Managed file changed since installation: {path}")
        changes[path] = (current, read_snapshot(home, record["backup"], record["original"]))
    return changes


def main():
    parser = argparse.ArgumentParser(description="Install Evan's portable setup into HOME.")
    parser.add_argument("--home", type=Path, default=Path.home())
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--uninstall", action="store_true")
    parser.add_argument("--verify", action="store_true", help=argparse.SUPPRESS)
    parser.add_argument("--with-local-mcp", action="store_true")
    parser.add_argument("--enable-atlassian", action="store_true", help="Register Atlassian in Claude Code and Cursor.")
    parser.add_argument("--t3-settings", type=Path, metavar="HOME_RELATIVE_PATH")
    args = parser.parse_args()

    home = Home(args.home)
    with home.lock(args.dry_run or args.verify):
        pending = decode_json(home.read(PENDING), PENDING)
        if pending:
            if args.dry_run or args.verify:
                raise SetupError("An interrupted transaction is pending. Run the installer to resume it.")
            recover(home, pending)
        manifest = decode_json(home.read(MANIFEST), MANIFEST)
        options = dict(manifest.get("options", {}))
        if args.with_local_mcp:
            options["with_local_mcp"] = True
        if args.enable_atlassian:
            options["enable_atlassian"] = True
        if args.t3_settings:
            if options.get("t3_settings", str(args.t3_settings)) != str(args.t3_settings):
                raise SetupError("Uninstall before changing the T3 settings path.")
            options["t3_settings"] = str(args.t3_settings)

        if args.uninstall:
            changes = uninstall_changes(home, manifest)
        else:
            manifest = manifest or {"files": {}, "options": {}}

            def preserve(path, name=None):
                if args.dry_run:
                    print(f"Preserve MCP {name} at {path}" if name else f"Preserve existing {path}")

            desired, skill_count = payload(home, options, manifest["files"], preserve)
            if args.verify:
                failures = []
                for path, (entry, merge) in desired.items():
                    actual = home.read(path)
                    same = actual == entry if merge or entry is None else (
                        actual and actual.kind == entry.kind and actual.content == entry.content
                    )
                    if not same:
                        failures.append(str(path))
                if failures or not manifest["files"]:
                    raise SetupError("Missing or mismatched install data: " + ", ".join(failures or ["manifest"]))
                print(f"Verified {skill_count} skills, 4 instruction targets, and MCP entries in {4 + bool(options.get('t3_settings'))} clients.")
                return
            changes = install_changes(home, desired, manifest)

        saving_options = not args.uninstall and options != manifest["options"]
        if not changes and not saving_options and not (args.uninstall and manifest):
            print("No changes.")
            return
        if args.dry_run:
            for path, (_, after) in changes.items():
                print(f"Would {'write' if after else 'remove'} {path}")
            print(f"Dry run: {len(changes)} change(s), no writes.")
            return
        commit(home, changes, manifest, options, args.uninstall)
        print(f"{'Restored' if args.uninstall else 'Installed'} {len(changes)} change(s).")


if __name__ == "__main__":
    try:
        main()
    except (SetupError, OSError, UnicodeError) as error:
        print(f"Setup: {error}", file=sys.stderr)
        sys.exit(1)
