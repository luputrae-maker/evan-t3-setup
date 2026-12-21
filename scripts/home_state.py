import errno
import fcntl
import hashlib
import json
import os
import stat
import tempfile
import uuid
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

STATE = Path(".local/state/evan-t3-setup")
MANIFEST = STATE / "manifest.json"
PENDING = STATE / "pending.json"


@dataclass(frozen=True)
class Entry:
    kind: str
    content: bytes
    mode: int = 0o600

    @classmethod
    def file(cls, content, mode=0o600):
        return cls("file", content, mode)

    @classmethod
    def link(cls, target):
        return cls("link", os.fsencode(target), 0)

    def fingerprint(self):
        return [self.kind, hashlib.sha256(self.content).hexdigest(), self.mode]


class SetupError(Exception):
    pass


def fingerprint(entry):
    return entry.fingerprint() if entry else None


def encode_json(value):
    return (json.dumps(value, indent=2, ensure_ascii=False) + "\n").encode()


def unique_object(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Duplicate JSON keys")
    return result


def decode_json(entry, name):
    if not entry:
        return {}
    if entry.kind != "file":
        raise SetupError(f"Expected a regular file at {name}")
    try:
        value = json.loads(entry.content, object_pairs_hook=unique_object)
    except (ValueError, UnicodeError):
        raise SetupError(f"Expected a plain JSON object at {name}") from None
    if not isinstance(value, dict):
        raise SetupError(f"Expected a JSON object at {name}")
    return value


class Home:
    def __init__(self, root):
        self.root = root.resolve(strict=True)
        if not self.root.is_dir() or self.root == Path("/"):
            raise SetupError("Select an existing home directory")

    def path(self, relative):
        if relative.is_absolute() or ".." in relative.parts or not relative.parts:
            raise SetupError(f"Expected a path relative to HOME: {relative}")
        parent = self.root
        for part in relative.parts[:-1]:
            parent /= part
            if parent.is_symlink() or (parent.exists() and not parent.is_dir()):
                raise SetupError(f"Cannot use a symlink or non-directory parent: {parent.relative_to(self.root)}")
        return self.root / relative

    def read(self, relative):
        path = self.path(relative)
        try:
            info = path.lstat()
        except FileNotFoundError:
            return None
        if stat.S_ISLNK(info.st_mode):
            return Entry.link(os.readlink(path))
        if not stat.S_ISREG(info.st_mode):
            raise SetupError(f"Expected a file at {relative}")
        return Entry.file(path.read_bytes(), stat.S_IMODE(info.st_mode))

    def write(self, relative, entry):
        path = self.path(relative)
        if entry is None:
            path.unlink(missing_ok=True)
            return
        path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
        if entry.kind == "link":
            temporary = path.parent / f".evan-setup-{uuid.uuid4().hex}"
            try:
                temporary.symlink_to(os.fsdecode(entry.content))
                os.replace(temporary, path)
            finally:
                temporary.unlink(missing_ok=True)
            return
        fd, name = tempfile.mkstemp(prefix=".evan-setup-", dir=path.parent)
        temporary = Path(name)
        try:
            with os.fdopen(fd, "wb") as stream:
                stream.write(entry.content)
                os.fchmod(stream.fileno(), entry.mode)
                stream.flush()
                os.fsync(stream.fileno())
            os.replace(temporary, path)
        finally:
            temporary.unlink(missing_ok=True)

    def remove_empty_dir(self, relative):
        path = self.path(relative)
        if path.is_symlink():
            return
        try:
            path.rmdir()
        except OSError as error:
            if error.errno not in (errno.ENOENT, errno.ENOTDIR, errno.ENOTEMPTY, errno.EEXIST):
                raise

    @contextmanager
    def lock(self, read_only):
        fd = os.open(self.root, os.O_RDONLY | os.O_DIRECTORY)
        try:
            fcntl.flock(fd, fcntl.LOCK_SH if read_only else fcntl.LOCK_EX)
            yield
        finally:
            os.close(fd)


def read_snapshot(home, snapshot, expected):
    if expected is None:
        return None
    path = Path(snapshot)
    if not path.is_relative_to(STATE / "backups"):
        raise SetupError("Invalid backup location")
    stored = home.read(path)
    if stored is None or stored.kind != "file":
        raise SetupError(f"Missing backup at {path}")
    entry = Entry(expected[0], stored.content, expected[2])
    if entry.fingerprint() != expected:
        raise SetupError(f"Backup contents changed at {path}")
    return entry


def recover(home, pending):
    transaction = Path(pending["transaction"])
    ready = []
    for index, (name, record) in enumerate(pending["changes"].items()):
        path = Path(name)
        current = fingerprint(home.read(path))
        if current == record["after"]:
            continue
        if current != record["before"]:
            raise SetupError(f"Interrupted transaction conflicts with {path}")
        after = read_snapshot(home, transaction / "after" / str(index), record["after"])
        ready.append((path, after))
    for path, entry in ready:
        home.write(path, entry)
    for name in pending.get("remove_dirs", []):
        home.remove_empty_dir(Path(name))
    manifest = pending["manifest"]
    home.write(MANIFEST, Entry.file(encode_json(manifest)) if manifest else None)
    for index in range(len(pending["changes"])):
        home.write(transaction / "after" / str(index), None)
    home.remove_empty_dir(transaction / "after")
    home.write(PENDING, None)


def tracked_directories(home, changes, directories):
    owned = {Path(name) for name in directories}
    for path, (_, after) in changes.items():
        if after:
            for parent in path.parents:
                if parent != Path(".") and not home.path(parent).exists():
                    owned.add(parent)
    return [str(path) for path in sorted(owned, key=lambda path: (-len(path.parts), str(path)))]


def commit(home, changes, manifest, options, uninstall):
    transaction = STATE / "backups" / (
        datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ") + "-" + uuid.uuid4().hex[:8]
    )
    # Journal directory ownership before creating any destination directories.
    directories = tracked_directories(home, changes, manifest.get("directories", []))
    records = {}
    for index, (path, (before, after)) in enumerate(changes.items()):
        original = transaction / "before" / str(index)
        if before:
            home.write(original, Entry.file(before.content))
        if after:
            home.write(transaction / "after" / str(index), Entry.file(after.content))
        name = str(path)
        records[name] = {"before": fingerprint(before), "after": fingerprint(after)}
        if not uninstall:
            if name not in manifest["files"]:
                manifest["files"][name] = {
                    "original": fingerprint(before),
                    "backup": str(original) if before else None,
                }
            manifest["files"][name]["installed"] = fingerprint(after)
    if not uninstall:
        manifest["options"] = options
        manifest["directories"] = directories
    pending = {
        "transaction": str(transaction),
        "changes": records,
        "manifest": {} if uninstall else manifest,
        "remove_dirs": directories if uninstall else [],
    }
    home.write(transaction / "index.json", Entry.file(encode_json(records)))
    home.write(PENDING, Entry.file(encode_json(pending)))
    recover(home, pending)
    print(f"Backups: {transaction}")
