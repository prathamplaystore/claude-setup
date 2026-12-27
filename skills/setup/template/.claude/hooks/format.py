"""Format hook: after Claude edits a file, run this project's formatter on just that file.

Claude Code calls this after every Write or Edit and passes the tool call as JSON on stdin.
It never blocks an edit: a missing formatter, an unknown file type or an error all exit 0.
To turn it off, delete the "hooks" block from .claude/settings.json.
"""

import json
import os
import shutil
import subprocess
import sys

ROOT = os.path.realpath(os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd())
WINDOWS = sys.platform == "win32"


def tool(name):
    """Find a formatter in the project's own env first, then on PATH."""
    if WINDOWS:
        local = (
            (".venv", "Scripts", f"{name}.exe"),
            ("node_modules", ".bin", f"{name}.cmd"),
        )
    else:
        local = ((".venv", "bin", name), ("node_modules", ".bin", name))
    for parts in local:
        path = os.path.join(ROOT, *parts)
        if os.path.isfile(path):
            return path
    return shutil.which(name)


def commands(path):
    ext = os.path.splitext(path)[1].lower()
    if ext == ".py":
        ruff = tool("ruff")
        if ruff:
            return [[ruff, "format", "--quiet", path]]
        black = tool("black")
        return [[black, "-q", path]] if black else []
    if ext in {
        ".js",
        ".jsx",
        ".ts",
        ".tsx",
        ".mjs",
        ".cjs",
        ".css",
        ".scss",
        ".html",
        ".json",
        ".md",
        ".yaml",
        ".yml",
        ".vue",
        ".svelte",
    }:
        prettier = tool("prettier")
        return [[prettier, "--write", "--log-level", "warn", path]] if prettier else []
    if ext == ".go":
        gofmt = tool("gofmt")
        return [[gofmt, "-w", path]] if gofmt else []
    if ext == ".rs":
        rustfmt = tool("rustfmt")
        return [[rustfmt, path]] if rustfmt else []
    if ext == ".dart":
        dart = tool("dart")
        return [[dart, "format", path]] if dart else []
    return []


def main():
    try:
        data = json.loads(sys.stdin.buffer.read().decode("utf-8"))
    except ValueError:
        return
    path = (data.get("tool_input") or {}).get("file_path") or ""
    if not path:
        return
    path = os.path.realpath(os.path.join(ROOT, path))
    # Only this project's files: never reformat something Claude edited elsewhere.
    if not os.path.isfile(path) or os.path.commonpath([ROOT, path]) != ROOT:
        return
    for cmd in commands(path):
        subprocess.run(cmd, cwd=ROOT, capture_output=True, timeout=25, check=False)


if __name__ == "__main__":
    try:
        main()
    except Exception:  # noqa: BLE001, S110 - a hook must never break an edit
        pass
    sys.exit(0)
