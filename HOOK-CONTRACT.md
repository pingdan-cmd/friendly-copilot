# Hook contract

| Event | Script | Output |
|---|---|---|
| SessionStart | `hooks/session_start.py` | `hookSpecificOutput.additionalContext` |
| UserPromptSubmit | `hooks/user_prompt.py` | `hookSpecificOutput.additionalContext`, only when useful |
| PreToolUse | `hooks/pre_tool.py` | exit 0 allow; exit 2 block |
| Stop | `hooks/stop.py` | `systemMessage` |

Rules:

- Hooks are advisory except PreToolUse, which only gates a project that opts in with `.friendly-copilot/contract.json`.
- Stop is not acceptance.
- No knowledge base, credentials or local user data are read or written by these hooks.
- Requires Python 3.10+ on `PATH`.
