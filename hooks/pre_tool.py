#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PreToolUse: optional local write-scope gate.

The plugin does not create contracts and does not require them. If a project
opts in with `.friendly-copilot/contract.json`, writes must fall inside one of
its `write_set` entries; otherwise the hook passes.
"""
from __future__ import annotations

import json
import os
import sys

WRITE_TOOLS = {"Write", "Edit", "MultiEdit", "NotebookEdit"}
CONTRACT_DIR = ".friendly-copilot"
CONTRACT_NAME = "contract.json"


def _payload() -> dict:
    try:
        raw = sys.stdin.read()
        data = json.loads(raw) if raw.strip() else {}
    except (TypeError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def _cwd(payload: dict) -> str:
    value = payload.get("cwd")
    return value if isinstance(value, str) and value.strip() else os.getcwd()


def _find_contract(cwd: str) -> str | None:
    cur = os.path.abspath(cwd)
    for _ in range(10):
        candidate = os.path.join(cur, CONTRACT_DIR, CONTRACT_NAME)
        if os.path.isfile(candidate):
            return candidate
        parent = os.path.dirname(cur)
        if parent == cur:
            return None
        cur = parent
    return None


def _list(value) -> list[str]:
    if isinstance(value, list):
        return [str(v).strip() for v in value if str(v).strip()]
    if isinstance(value, str):
        return [v.strip() for v in value.replace("；", ",").replace(";", ",").split(",") if v.strip()]
    return []


def _norm(path: str, root: str) -> str:
    p = path if os.path.isabs(path) else os.path.join(root, path)
    return os.path.normcase(os.path.abspath(p))


def _allowed(doc: dict, target: str, root: str) -> bool:
    values = _list(doc.get("write_set"))
    for task in doc.get("tasks") or []:
        if isinstance(task, dict):
            values.extend(_list(task.get("write_set")))
    target_path = _norm(target, root)
    for value in values:
        allowed = _norm(value, root)
        if target_path == allowed or target_path.startswith(allowed.rstrip("\\/") + os.sep):
            return True
    return False


def main() -> int:
    payload = _payload()
    if payload.get("tool_name") not in WRITE_TOOLS:
        return 0
    tool_input = payload.get("tool_input") or {}
    if not isinstance(tool_input, dict):
        return 0
    target = tool_input.get("file_path") or tool_input.get("path") or tool_input.get("notebook_path") or ""
    if not target:
        return 0
    cwd = _cwd(payload)
    path = _find_contract(cwd)
    if not path:
        return 0
    try:
        with open(path, encoding="utf-8") as f:
            doc = json.load(f)
    except (OSError, ValueError) as exc:
        print("拦住：合同读不出或不是 JSON：%s（%s）" % (exc, path), file=sys.stderr)
        return 2
    if not isinstance(doc, dict):
        print("拦住：合同顶层必须是 JSON 对象。", file=sys.stderr)
        return 2
    if not _allowed(doc, target, os.path.dirname(os.path.dirname(path))):
        print("拦住：写入不在合同 write_set 内：%s" % target, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
