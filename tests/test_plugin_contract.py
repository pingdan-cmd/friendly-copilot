#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Contract checks for the sanitized public plugin."""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PY = sys.executable


def run(script: str, payload: dict | None = None, args: list[str] | None = None):
    proc = subprocess.run(
        [PY, "-X", "utf8", str(ROOT / "hooks" / script)] + (args or []),
        input=json.dumps(payload or {}, ensure_ascii=False),
        cwd=str(ROOT), text=True, capture_output=True, encoding="utf-8",
        errors="replace", timeout=20,
    )
    return proc


def frontmatter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---", 4)
    if end < 0:
        return {}
    data = {}
    for line in text[4:end].splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            data[key.strip()] = value.strip()
    return data


class TestCleanPlugin(unittest.TestCase):
    def test_manifest(self):
        data = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(data["name"], "friendly-copilot")
        self.assertEqual(data["version"], "2.0.2")
        for key in ("skills", "hooks"):
            self.assertTrue((ROOT / data[key].lstrip("./")).exists(), key)
        self.assertNotIn("agents", data, "agents/ is discovered by default")
        self.assertTrue((ROOT / "agents").is_dir())
        market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
        entry = market["plugins"][0]
        self.assertEqual(entry["name"], "friendly-copilot")
        self.assertEqual(entry["version"], "2.0.2")
        self.assertEqual(entry["source"], "./")
        icon = ROOT / ".claude-plugin" / "icon.png"
        self.assertTrue(icon.is_file())
        self.assertLess(icon.stat().st_size, 2 * 1024 * 1024)
        self.assertEqual(icon.read_bytes()[:8], b"\x89PNG\r\n\x1a\n")

    def test_agents(self):
        agents = sorted((ROOT / "agents").glob("*.md"))
        self.assertEqual([p.stem for p in agents], ["executor", "intake", "verifier"])
        allowed = {"name", "description", "model", "tools", "color"}
        for path in agents:
            meta = frontmatter(path)
            self.assertEqual(meta.get("name"), path.stem)
            self.assertTrue(meta.get("description"))
            self.assertFalse(set(meta) - allowed, (path.name, set(meta) - allowed))

    def test_all_skills(self):
        skills = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())
        self.assertEqual(len(skills), 14)
        self.assertIn("using-friendly-copilot", [p.name for p in skills])
        for path in skills:
            meta = frontmatter(path / "SKILL.md")
            self.assertEqual(meta.get("name"), path.name)
            self.assertTrue(meta.get("description", "").startswith("Use "), path.name)

    def test_hooks_contract(self):
        data = json.loads((ROOT / "hooks" / "hooks.json").read_text(encoding="utf-8"))
        self.assertEqual(set(data["hooks"]), {"SessionStart", "UserPromptSubmit", "PreToolUse", "Stop"})
        for groups in data["hooks"].values():
            for group in groups:
                for hook in group["hooks"]:
                    self.assertEqual(hook["type"], "command")
                    self.assertIn("${CLAUDE_PLUGIN_ROOT}", hook["command"])
                    self.assertIn("python -X utf8", hook["command"])

    def test_session_start(self):
        proc = run("session_start.py")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        data = json.loads(proc.stdout)
        text = data["hookSpecificOutput"]["additionalContext"]
        self.assertIn("Claude Code", text)
        self.assertIn("子智能体", text)
        self.assertIn("using-friendly-copilot", text)
        self.assertIn("不内置知识库", text)

    def test_user_prompt_short_and_normal(self):
        short = run("user_prompt.py", {"prompt": "继续"})
        self.assertEqual(short.returncode, 0, short.stderr)
        self.assertIn("需一问", json.loads(short.stdout)["hookSpecificOutput"]["additionalContext"])
        normal = run("user_prompt.py", {"prompt": "给登录页加一个记住我选项，并补测试"})
        self.assertEqual(normal.returncode, 0, normal.stderr)
        self.assertEqual(normal.stdout.strip(), "")

    def test_pre_tool_contract(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            (base / ".friendly-copilot").mkdir()
            (base / ".friendly-copilot" / "contract.json").write_text(
                json.dumps({"write_set": ["src/"]}), encoding="utf-8")
            ok = run("pre_tool.py", {
                "tool_name": "Write",
                "tool_input": {"file_path": str(base / "src" / "a.py")},
                "cwd": str(base),
            })
            self.assertEqual(ok.returncode, 0, ok.stderr)
            blocked = run("pre_tool.py", {
                "tool_name": "Write",
                "tool_input": {"file_path": str(base / "other.txt")},
                "cwd": str(base),
            })
            self.assertEqual(blocked.returncode, 2)
            self.assertIn("write_set", blocked.stderr)

    def test_stop(self):
        proc = run("stop.py")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        data = json.loads(proc.stdout)
        self.assertIn("systemMessage", data)
        self.assertNotIn("hookSpecificOutput", data)


if __name__ == "__main__":
    unittest.main()
