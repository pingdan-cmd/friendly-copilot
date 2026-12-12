#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SessionStart: inject a short, generic workflow bootstrap."""
from __future__ import annotations

import json
import os
import sys

CONTEXT = """【友好的副驾驶｜会话引导】
这是 Claude Code 的会话引导；本会话已加载插件，但这不是用户任务，不要主动执行。

- 全流程：技能检查 → 开工判定 → 执行 → 复核 → 收尾。
- 回复或动手前，先加载 `using-friendly-copilot`；只要有技能可能适用，就先读技能再回应。
- 可用技能：brainstorming、writing-plans、executing-plans、subagent-driven-development、test-driven-development、systematic-debugging、verification-before-completion、review 与 worktree 系列。
- 用户提交任务时：先判断能否开工；不能就只问一个关键问题；用户没授权就不连跳。
- 执行分派：主智能体把调研/执行/复核交给子智能体（intake、executor、verifier）；不要把任务发给外部平台的大模型。
- 高风险动作（删除、发布、改权限、安装、卸载、付款、批量调用）：先要人确认。
- 收尾卡不是验收；未复核不说“完成”。
- 本插件不内置知识库；需要时由使用者通过自己的 MCP 或外部存储接入。
"""


def main() -> int:
    try:
        print(json.dumps({
            "hookSpecificOutput": {
                "hookEventName": "SessionStart",
                "additionalContext": CONTEXT,
            }
        }, ensure_ascii=False))
        sys.stdout.flush()
    except OSError:
        try:
            os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
        except Exception:
            pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
