#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""UserPromptSubmit: emit one small intake card only when it is useful.

Normal, sufficiently specified prompts produce no output (the skill handles
the workflow). Very short prompts get one clarification card; high-risk
prompts get a stop card.
"""
from __future__ import annotations

import json
import os
import re
import sys

HIGH_RISK = ("删除", "删掉", "清空", "发布", "上线", "改权限", "改配置",
             "安装", "卸载", "付款", "付费", "批量调用")


def _prompt(payload: dict) -> str:
    for key in ("prompt", "user_prompt", "text", "message"):
        value = payload.get(key)
        if isinstance(value, str) and value.strip():
            return value.strip()
    return ""


def _short(text: str) -> bool:
    compact = re.sub(r"\s+", "", text)
    return len(compact) <= 10 or compact in {"继续", "开始", "做一下", "帮我看看"}


def build_card(text: str) -> str:
    risk = [w for w in HIGH_RISK if w in text]
    if risk:
        return "\n".join([
            "【友好的副驾驶｜开工判定：停】",
            "任务含高风险动作：%s。" % "、".join(risk),
            "先确认目标、范围、回滚和验收；未确认不执行。",
            "需要时只问一个关键问题，不要连续追问。",
        ])
    if _short(text):
        return "\n".join([
            "【友好的副驾驶｜开工判定：需一问】",
            "任务还缺一个能决定做法的关键事实。",
            "只问一个最关键的问题；下一轮把回答当补充，不重复问。",
        ])
    return ""


def main() -> int:
    try:
        raw = sys.stdin.read()
        payload = json.loads(raw) if raw.strip() else {}
    except (TypeError, ValueError):
        payload = {}
    text = _prompt(payload)
    if not text:
        return 0
    context = build_card(text)
    if not context:
        return 0
    try:
        print(json.dumps({
            "hookSpecificOutput": {
                "hookEventName": "UserPromptSubmit",
                "additionalContext": context,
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
