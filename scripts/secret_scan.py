import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys


REPO = Path(__file__).resolve().parents[1]
MAX_BYTES = 5_000_000
PACK_MANIFEST = Path("pack/skills-manifest.json")
ASSET_SIGNATURES = {
    ".jpg": b"\xff\xd8\xff",
    ".jpeg": b"\xff\xd8\xff",
    ".png": b"\x89PNG\r\n\x1a\n",
    ".webp": b"RIFF",
    ".pdf": b"%PDF-",
    ".ttf": b"\x00\x01\x00\x00",
    ".otf": b"OTTO",
}
PRIVATE_NAMES = re.compile(
    r"(?i)^(?:\.env(?:\..*)?|auth\.json|\.claude\.json|.*credentials\.(?:json|ya?ml)|"
    r"setup-session-private\.json|usage-host-id|\.netrc|\.npmrc|id_(?:rsa|dsa|ecdsa|ed25519)|"
    r"cookies(?:\..*)?|.*\.(?:p12|pfx|key|sqlite3?|log|jsonl))$"
)
PRIVATE_DIRS = {
    ".cache", "__pycache__", "caches", "node_modules", "secrets", "sessions",
    "chat_history", "history", "logs",
}
EMAIL = re.compile(r"(?i)(?<![\w@.+-])[\w.+-]+@(?:[a-z0-9-]+\.)+[a-z]{2,}(?![\w@-])")
EXAMPLE_DOMAIN = re.compile(r"(?:^|\.)(?:example\.(?:com|net|org)|example|invalid|test)$")
ASSIGNMENT = re.compile(
    r"""(?ix)
    (?:^\s*(?:export\s+)?|[,]\s*|(?<!\$)\{\s*)
    (?P<quote>["']?)
    (?P<field>
        (?:[a-z0-9]+[_-])*
        (?:api[_-]?key|(?:access|refresh|oauth|auth|session|bot)[_-]?token|
           client[_-]?secret|private[_-]?key|pass(?:word|phrase)|secret|token|
           pairing[ _-]?(?:code|pin)|user[ _-]?id|account[ _-]?id)
    )
    (?P=quote)\s*(?P<separator>[:=])\s*
    (?:"(?P<double>[^"]*)"|'(?P<single>[^']*)'|(?P<bare>[^\s,;}]+))
    """
)
PLACEHOLDER = re.compile(
    r"(?i)(?:null|none|undefined|true|false|[.]{3}|(?:x{3,}|\*{3,})|"
    r"(?:example|placeholder|redacted|changeme|your|replace|dummy)[-_][\w-]+|"
    r"\[[^\]]+\]|<[^>]+>|\$[\w{][^\s]*|\{[^}]+\}|"
    r"(?:os\.(?:environ|getenv)|process\.env|ENV\[|getenv\()[^\s]*)$"
)
RULES = tuple((label, re.compile(pattern)) for label, pattern in (
    ("private key", r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY(?: BLOCK)?-----"),
    ("GitHub token", r"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})\b"),
    ("Slack token", r"\bxox[baprs]-[0-9A-Za-z-]{10,}\b"),
    ("AWS access key ID", r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b"),
    ("Google API key", r"\bAIza[A-Za-z0-9_-]{35}\b"),
    ("Google OAuth token", r"\bya29\.[A-Za-z0-9_-]{20,}\b"),
    ("provider API key", r"\b(?:sk-(?:proj-|ant-api\d+-)?[A-Za-z0-9_-]{20,}|(?:sk|rk)_(?:live|test)_[A-Za-z0-9]{16,})\b"),
    ("package or service token", r"\b(?:npm_[A-Za-z0-9]{30,}|glpat-[A-Za-z0-9_-]{15,}|hf_[A-Za-z0-9]{20,})\b"),
    ("JSON web token", r"\beyJ[A-Za-z0-9_-]{8,}\.eyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\b"),
    ("authorization credential", r"""(?i)(?:\bauthorization["']?\s*[:=]\s*["']?(?:bearer|basic)\s+[A-Za-z0-9._~+/-]{8,}|\bbearer\s+[A-Za-z0-9._~+/-]{16,})={0,2}"""),
    ("URL credentials", r"(?i)\b(?:https?|socks5|postgres(?:ql)?|mysql|redis)://[^\s/:<>]+:[^\s/@<>]+@"),
    ("URL credential parameter", r"""(?i)[?&](?:access_token|api_key|refresh_token|client_secret|pairing_code)=[A-Za-z0-9._~+/-]{6,}"""),
    ("machine-specific path", r"(?<![\w])/(?:Users|home|Volumes)/[A-Za-z0-9_][^/\s\"'\x60<>()]*"),
))


def rules_for(line, literal_assignments=False):
    for label, pattern in RULES:
        if pattern.search(line):
            yield label
    for match in EMAIL.finditer(line):
        mailbox, domain = match[0].rsplit("@", 1)
        if mailbox == "git" and domain == "github.com" and line[match.end():].startswith(":"):
            continue
        if not EXAMPLE_DOMAIN.search(domain.lower()):
            yield "email address"
            break
    for match in ASSIGNMENT.finditer(line):
        value = match["bare"]
        if value is None:
            value = match["double"] if match["double"] is not None else match["single"]
            if value in {"'", '"'} and line[match.end():].startswith("$"):
                continue
        else:
            if not re.fullmatch(r"[\w./+!@%-]+", value):
                continue
            if match["separator"] == ":" and (
                (match["quote"] and value == match["field"])
                or (value == "string" and line[match.end():].lstrip().startswith(";"))
            ):
                continue
            if not (literal_assignments or match["field"].isupper() or re.search(r"\d", value)):
                continue
        if value and not PLACEHOLDER.fullmatch(value):
            yield "credential or account identifier assignment"
            break


def safe_name(path):
    name = path.as_posix()
    if any(rules_for(name)):
        return "<redacted path>"
    return name.encode("unicode_escape").decode("ascii")


def git(*args):
    return subprocess.run(
        ["git", "-C", str(REPO), *args], check=True, stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
    ).stdout


def reviewed_files(root, staged):
    manifest_path = PACK_MANIFEST
    if staged:
        try:
            manifest = git("show", f":{manifest_path}")
        except subprocess.CalledProcessError:
            return {}
    else:
        if (root / manifest_path.name).is_file():
            manifest_path = Path(manifest_path.name)
        candidate = root / manifest_path
        if not candidate.is_file():
            return {}
        if candidate.resolve() != candidate:
            raise ValueError("Asset manifest must be a regular file.")
        manifest = candidate.read_bytes()
    skills = json.loads(manifest)["exported"]
    return {
        manifest_path.parent / "skills" / name / relative: (kind, digest)
        for name, skill in skills.items()
        for kind in ("assets", "ofl_notices")
        for relative, digest in skill.get(kind, {}).items()
    }


def files(root, staged, explicit_root):
    if explicit_root:
        def walk_error(error):
            raise error

        for folder, dirs, names in os.walk(root, onerror=walk_error, followlinks=False):
            dirs[:] = sorted(name for name in dirs if name != ".git")
            directory = Path(folder)
            for name in [*names, *(name for name in dirs if (directory / name).is_symlink())]:
                yield (directory / name).relative_to(root), None
        return
    if staged:
        for entry in git("ls-files", "--stage", "-z").split(b"\0"):
            if entry:
                metadata, path = entry.split(b"\t", 1)
                mode, blob, _stage = metadata.decode("ascii").split()
                yield Path(os.fsdecode(path)), (mode, blob)
        return
    paths = git("ls-files", "--cached", "--others", "--exclude-standard", "-z")
    for path in sorted(set(paths.split(b"\0")) - {b""}):
        yield Path(os.fsdecode(path)), None


def scan_file(root, path, index_entry, reviewed):
    candidate = root / path
    if index_entry is None:
        if candidate.resolve() != candidate:
            return [(0, "symlink or symlinked parent")]
        if not candidate.exists():
            return [(0, "reviewed file is missing")] if path in reviewed else []
    if PRIVATE_NAMES.fullmatch(path.name) or any(part in PRIVATE_DIRS for part in path.parts[:-1]):
        return [(0, "credential, dependency, log, or state file")]
    if index_entry is not None:
        mode, blob = index_entry
        if mode not in {"100644", "100755"}:
            return [(0, "non-regular Git entry")]
        if int(git("cat-file", "-s", blob)) > MAX_BYTES:
            return [(0, "file exceeds scan size limit")]
        data = git("cat-file", "blob", blob)
    else:
        info = candidate.stat()
        if not stat.S_ISREG(info.st_mode):
            return [(0, "non-regular file")]
        if info.st_size > MAX_BYTES:
            return [(0, "file exceeds scan size limit")]
        data = candidate.read_bytes()
    suffix = path.suffix.lower()
    kind, digest = reviewed.get(path, (None, None))
    if kind and hashlib.sha256(data).hexdigest() != digest:
        return [(0, "reviewed file checksum mismatch")]
    if kind == "assets":
        signature = ASSET_SIGNATURES.get(suffix)
        if (
            signature is None
            or not data.startswith(signature)
            or (suffix == ".webp" and data[8:12] != b"WEBP")
            or (suffix == ".pdf" and not data.rstrip().endswith(b"%%EOF"))
        ):
            return [(0, "reviewed asset signature mismatch")]
        return []
    if kind == "ofl_notices" and (
        not path.name.endswith("-OFL.txt")
        or not data.startswith(b"Copyright ")
        or b"SIL OPEN FONT LICENSE" not in data
    ):
        return [(0, "invalid reviewed OFL notice")]
    if suffix in ASSET_SIGNATURES:
        return [(0, "unreviewed binary asset")]
    try:
        content = data.decode("utf-8")
    except UnicodeDecodeError:
        return [(0, "non-UTF-8 or binary file")]
    if "\0" in content:
        return [(0, "binary file")]
    literal_assignments = path.suffix.lower() in {".cfg", ".conf", ".ini", ".json", ".sh", ".toml", ".yaml", ".yml"}
    return [
        (number, label)
        for number, line in enumerate(content.splitlines(), 1)
        for label in rules_for(line, literal_assignments)
        if not (kind == "ofl_notices" and number == 1 and label == "email address")
    ]


def main():
    parser = argparse.ArgumentParser(description="Scan the portable setup without printing matched values.")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--staged", action="store_true", help="scan the Git index before committing")
    mode.add_argument("--root", type=Path, help="scan an explicit tree instead of Git-listed files")
    args = parser.parse_args()
    root = args.root.resolve() if args.root else REPO
    if not root.is_dir():
        parser.error("scan root must be a directory")
    count = findings = 0
    try:
        reviewed = reviewed_files(root, args.staged)
        unseen = set(reviewed)
        for path, index_entry in files(root, args.staged, args.root is not None):
            count += 1
            unseen.discard(path)
            for label in rules_for(path.as_posix()):
                print(f"<redacted path>: {label}", file=sys.stderr)
                findings += 1
            try:
                hits = scan_file(root, path, index_entry, reviewed)
            except (OSError, RuntimeError, subprocess.CalledProcessError):
                hits = [(0, "file could not be scanned")]
            for number, label in hits:
                location = f"{safe_name(path)}:{number}" if number else safe_name(path)
                print(f"{location}: {label}", file=sys.stderr)
                findings += 1
        for path in sorted(unseen):
            print(f"{safe_name(path)}: reviewed file is missing", file=sys.stderr)
            findings += 1
    except (OSError, ValueError, KeyError, TypeError, AttributeError, subprocess.CalledProcessError):
        print("Secret scan could not read files or the reviewed file manifest.", file=sys.stderr)
        return 2
    result = f"{findings} findings" if findings else "clean"
    print(f"Secret scan: {result} across {count} files.")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
