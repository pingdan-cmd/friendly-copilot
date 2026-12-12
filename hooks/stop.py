#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Stop: emit an advisory closeout message; never block and never claim acceptance."""
from __future__ import annotations

import json
import os
import sys

TEXT = """【友好的副驾驶｜收尾】
交付只写最终版：状态（做成/带保留/被卡/缺信息）、产物、已验证、未验证、边界。
收尾卡不是验收；未复核不说“完成”。
高风险动作仍要人确认；临时文件、调试输出和失败版本先清掉。
"""


def main() -> int:
    try:
        print(json.dumps({"systemMessage": TEXT}, ensure_ascii=False))
        sys.stdout.flush()
    except OSError:
        try:
            os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
        except Exception:
            pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
