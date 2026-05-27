# Phase 4+5: State & Control Flow — harness-engine

## State Design
harness-engine is stateless by design — it's instructions, not infrastructure.

The only persistent state is user preference (visibility mode), stored as a comment 
in the SKILL.md or in the user's AGENTS.md / workspace config.

## Control Flow
1. User message arrives
2. Task detection (decision tree in agent's head — no API call)
3. If NOT a task → normal response
4. If task → plan phases → execute phase 1 → verify → execute phase 2 → verify → ...
5. If any verify fails → report honestly → ask user
6. If all pass → deliver with evidence

No complex state machines. No databases. No persistence needed.
The harness lives in the instructions and dies when the session ends — 
which is fine because the SKILL.md is reloaded every session.
