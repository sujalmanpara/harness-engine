# Phase 1: Discovery — harness-engine

## What We're Building
A publishable OpenClaw skill (ClawHub) called **harness-engine** that makes any OpenClaw agent automatically harness itself before executing tasks.

## Target User
Any OpenClaw user who installs the skill — their agent becomes self-harnessing by default.

## Core Problem
AI agents are unreliable: one-shot everything, don't verify work, lie about completion, don't break tasks into phases, hallucinate success.

## Scope (v1)
- Smart detection: only harness "do something" tasks, not simple Q&A
- 4 task types: Coding, Browser, File ops, Research
- User-configurable visibility: silent / minimal / verbose (asked during setup)
- Human-in-the-loop on failures (ask user, don't auto-retry)
- Setup wizard on first install to configure preferences

## Key Research Findings (SAMURAI swarm, 2500+ lines)

### Universal Patterns Across ALL Production Systems:
1. **Edit → Verify → Fix loop** (every coding agent does this)
2. **Guides (before action) + Sensors (after action)** — Martin Fowler's taxonomy
3. **Deterministic where possible** — use plain code for verification, not AI
4. **Evidence-based completion** — require proof, not assertions
5. **Bounded retries** — max 2-3 attempts, then escalate to human
6. **Context management** — progressive disclosure, not context flooding
7. **Project config files** — AGENTS.md / CLAUDE.md as harness specs
8. **Independent verification** — separate verifier from builder

### Per-Domain Verification Patterns:
- **Coding:** Hooks (PostToolUse → lint), auto-test, evidence citation, AGENTS.md
- **Browser:** URL monitoring, screenshot ground truth, DOM assertions, actionability pre-checks, max_failures guardrail
- **Files:** Atomic write + read-back + SHA-256 verify, format validation, content non-empty check
- **Research:** Multi-source cross-reference, URL liveness check, faithfulness scoring, citation verification
