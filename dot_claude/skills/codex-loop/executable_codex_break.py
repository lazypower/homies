#!/usr/bin/env python3
"""Driver for the codex-loop BREAK seat, over `codex exec --json`.

Runs Codex read-only in an isolated CODEX_HOME, streams its JSONL events to
stderr as heartbeats, and prints Codex's final message on stdout.

Failure is loud, never a silent wait:
  - codex exits before completing a turn  -> its stderr tail, exit 4
  - codex reports an error / failed turn  -> the message, exit 5
  - no event for --silence seconds        -> killed, exit 2
  - total runtime over --wall seconds     -> killed, exit 3

Usage: codex_break.py --prompt-file FILE [--cwd DIR] [--model M] [--effort medium]
                      [--silence 180] [--wall 600]
"""
import argparse, json, os, subprocess, sys, threading, time
from collections import deque

ap = argparse.ArgumentParser()
ap.add_argument("--prompt-file", required=True)
ap.add_argument("--silence", type=float, default=180.0)
ap.add_argument("--wall", type=float, default=600.0)
ap.add_argument("--effort", default="medium")
ap.add_argument("--model", default=None, help="override the CODEX_HOME model for this run")
ap.add_argument("--cwd", default=os.getcwd())
ap.add_argument("--codex-home", default=os.path.expanduser("~/.codex-loop"),
                help="Isolated CODEX_HOME so the reviewer has NO computer-use / "
                     "browser / node_repl surface — only what this dir's config allows.")
a = ap.parse_args()

prompt = open(a.prompt_file).read()
env = os.environ.copy()
env["CODEX_HOME"] = os.path.expanduser(a.codex_home)

cmd = ["codex", "exec", "--json", "--skip-git-repo-check",
       "-s", "read-only", "-C", a.cwd,
       "-c", f"model_reasoning_effort={a.effort}"]
if a.model:
    cmd += ["-m", a.model]
cmd.append("-")  # prompt on stdin: no argv size limit, no shell quoting

proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                        stderr=subprocess.PIPE, text=True, bufsize=1, env=env)
proc.stdin.write(prompt)
proc.stdin.close()

t0 = time.time()
state = {"last": t0, "final": None, "error": None, "done": False, "thread": None}
stderr_tail = deque(maxlen=20)

def log(msg):
    sys.stderr.write(f"[{time.time() - t0:6.1f}s] {msg}\n")
    sys.stderr.flush()

def read_stdout():
    for line in proc.stdout:
        line = line.strip()
        if not line:
            continue
        state["last"] = time.time()
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        typ = ev.get("type", "?")
        item = ev.get("item") or {}
        if typ == "thread.started":
            state["thread"] = ev.get("thread_id")
            log(f"thread.started {state['thread']}")
        elif typ in ("item.started", "item.completed"):
            log(f"{typ} {item.get('type', '?')}")
            if typ == "item.completed" and item.get("type") == "agent_message":
                state["final"] = item.get("text", "")
        elif typ in ("error", "turn.failed"):
            err = ev.get("message") or (ev.get("error") or {}).get("message") or line
            state["error"] = err
            log(f"{typ}: {err}")
        elif typ == "turn.completed":
            log(f"turn.completed {json.dumps(ev.get('usage', {}))}")
            state["done"] = True
        else:
            log(typ)

def read_stderr():
    for line in proc.stderr:
        state["last"] = time.time()
        stderr_tail.append(line.rstrip())

threading.Thread(target=read_stdout, daemon=True).start()
threading.Thread(target=read_stderr, daemon=True).start()

def fail(code, msg):
    sys.stderr.write(f"\n!! {msg}\n")
    if stderr_tail:
        sys.stderr.write("-- codex stderr (tail) --\n" + "\n".join(stderr_tail) + "\n")
    if proc.poll() is None:
        proc.kill()
    sys.exit(code)

while True:
    time.sleep(0.5)
    if state["done"]:
        break
    exited = proc.poll() is not None
    if exited:
        time.sleep(0.5)  # let the readers drain the last lines
        if state["done"]:
            break
        if state["error"]:
            fail(5, f"codex reported an error: {state['error']}")
        fail(4, f"codex exited (code {proc.returncode}) before completing a turn")
    now = time.time()
    if now - state["last"] > a.silence:
        fail(2, f"SILENCE >{a.silence:.0f}s — killing (wedged)")
    if now - t0 > a.wall:
        fail(3, f"WALL >{a.wall:.0f}s — killing")

proc.wait(timeout=30)
if state["thread"]:
    log(f"resume with: CODEX_HOME={a.codex_home} codex exec resume {state['thread']}")
print(state["final"] if state["final"] is not None else "(codex completed with no final message)")
