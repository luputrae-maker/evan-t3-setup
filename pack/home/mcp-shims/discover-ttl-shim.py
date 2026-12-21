#!/usr/bin/env python3
"""Stdio MCP shim: forwards to the wrapped server and adds the `ttlMs` field that
newer clients (Codex) require on a `server/discover` result when the server omits it."""
import json, subprocess, sys, threading

cmd = sys.argv[1:]
child = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=sys.stderr)
discover_ids = set()
lock = threading.Lock()

def client_to_child():
    for line in sys.stdin.buffer:
        try:
            msg = json.loads(line)
            if isinstance(msg, dict) and msg.get("method") == "server/discover" and "id" in msg:
                with lock:
                    discover_ids.add(json.dumps(msg["id"]))
        except Exception:
            pass
        try:
            child.stdin.write(line); child.stdin.flush()
        except Exception:
            break
    try:
        child.stdin.close()
    except Exception:
        pass

def child_to_client():
    for line in child.stdout:
        out = line
        try:
            msg = json.loads(line)
            if isinstance(msg, dict) and "id" in msg and isinstance(msg.get("result"), dict):
                with lock:
                    hit = json.dumps(msg["id"]) in discover_ids
                    if hit:
                        discover_ids.discard(json.dumps(msg["id"]))
                if hit:
                    r = msg["result"]
                    changed = False
                    if "ttlMs" not in r:
                        r["ttlMs"] = 0; changed = True
                    if "cacheScope" not in r:
                        r["cacheScope"] = "private"; changed = True
                    if changed:
                        out = (json.dumps(msg) + "\n").encode()
        except Exception:
            pass
        sys.stdout.buffer.write(out); sys.stdout.buffer.flush()

t = threading.Thread(target=client_to_child, daemon=True); t.start()
child_to_client()
child.wait()
sys.exit(child.returncode or 0)
