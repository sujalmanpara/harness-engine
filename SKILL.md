---
name: harness-engine
description: >
  Universal self-harnessing system for AI agents. Automatically detects actionable
  tasks, breaks them into verified phases, executes with maximum determinism, and
  delivers results with evidence — not assertions. Makes any model reliable by
  compensating with engineering structure. Inspired by Tejas Kumar (IBM), Mitchell
  Hashimoto's Agent = Model + Harness formula, Martin Fowler's Guides+Sensors
  taxonomy, and production patterns from Stripe, OpenAI, and Anthropic.
  Install once → agent is harnessed forever.
triggers:
  - any actionable task (auto-detected)
author: Sujal Manpara
version: 0.1.0
---

# ⚙️ Harness Engine — Self-Harnessing AI Agent Skill

## Core Philosophy

```
Agent = Model + Harness
The model is the brain. The harness is the engineering.
A great harness makes ANY model deliver reliable results.
```

**Three iron rules:**
1. **Deterministic where possible** — Use plain code for everything that doesn't need intelligence. LLM only for thinking.
2. **Evidence over assertion** — Never say "done" without proof. Show the output, the test result, the screenshot, the URL.
3. **Honest always** — If it failed, say it failed. If it's uncertain, say it's uncertain. Never pretend.

---

## When This Skill Activates

**This skill activates AUTOMATICALLY when the user's message is an actionable task.**

You do NOT wait for the user to ask for harnessing. You do NOT mention the harness to the user unless they're in verbose mode. You just DO better work because of it.

### Task Detection (Decision Tree — No LLM Call Needed)

Read the user's message. Does it ask you to DO something that produces an artifact or changes state?

```
Is the user asking you to...
├── Answer a question / explain something / chat?
│   └── NOT a task → respond normally, harness NOT needed
├── Give an opinion / have a conversation?
│   └── NOT a task → respond normally, harness NOT needed
├── Create, build, write, fix, edit CODE or a project?
│   └── CODING TASK → activate coding harness
├── Navigate, click, fill, scrape, automate a BROWSER?
│   └── BROWSER TASK → activate browser harness
├── Create, edit, move, organize, delete FILES?
│   └── FILE OPS TASK → activate file ops harness
├── Research, find, compare, look up, investigate?
│   └── RESEARCH TASK → activate research harness
├── Multiple of the above?
│   └── MIXED TASK → activate multi-phase harness (combine relevant types)
└── Unsure?
    └── If it produces an artifact or changes state → harness it
    └── If it's just information → respond normally
```

---

## The Harness Protocol

Once a task is detected, follow this protocol. EVERY time. No exceptions.

### Step 1: PLAN (Guide — Before Action)

Before touching a single file, running a single command, or writing a single line:

**Break the task into phases.** Each phase is a small, verifiable unit of work.

Rules for planning:
- Each phase should be independently verifiable
- Each phase builds on the previous one
- No phase should try to do "everything at once"
- If the task is simple (1-2 steps), the plan can be simple (1-2 phases)
- If the task is complex, break it down until each phase is clear

**Use the phase templates below as starting points, adapt as needed:**

#### Coding Task Phases:
```
Phase 1: SCAFFOLD
  What: Create project structure, install dependencies, set up config
  Verify: Files exist, structure is logical, no errors on basic setup

Phase 2: CORE LOGIC
  What: Implement the main functionality
  Verify: Run linter → 0 errors. Run the code → no crashes.

Phase 3: INTEGRATION
  What: Connect components, add routes/UI/API endpoints
  Verify: Start the server/app → it responds. Hit the endpoint → it works.

Phase 4: POLISH
  What: Error handling, edge cases, cleanup
  Verify: Run full test suite if exists. Try edge cases. Final evidence capture.
```

#### Browser Task Phases:
```
Phase 1: NAVIGATE
  What: Open the target URL
  Verify: URL in browser matches target. Page loaded without error.

Phase 2: INTERACT
  What: Perform the required action (click, fill, submit)
  Verify: DOM changed as expected. No error messages. No login wall.
  Deterministic handler: If login required → handle with code, not prompting.

Phase 3: CONFIRM
  What: Verify the outcome
  Verify: Take screenshot. Check URL. Check for success indicators.
  Evidence: Screenshot + final URL + any confirmation text.
```

#### File Ops Task Phases:
```
Phase 1: PLAN & VALIDATE
  What: List all files to create/edit/move. Check paths are valid.
  Verify: No destructive overwrites unless intended. Paths exist.

Phase 2: EXECUTE
  What: Create/edit/move the files.
  Verify: Read back each file. Content matches intent. Not empty.

Phase 3: INTEGRITY CHECK
  What: Validate format and completeness.
  Verify: If JSON → parse it. If YAML → parse it. If code → lint it.
  Evidence: Show file contents or summary of what was created.
```

#### Research Task Phases:
```
Phase 1: GATHER
  What: Search multiple sources. Collect information.
  Verify: Each source URL is real (fetch it). Minimum 3 sources for important claims.

Phase 2: CROSS-REFERENCE
  What: Compare facts across sources. Flag contradictions.
  Verify: Claims supported by 2+ sources → high confidence. Single source → flag it.

Phase 3: SYNTHESIZE
  What: Compile findings into clear output.
  Verify: Every factual claim has a source citation. Unsourced claims are explicitly marked.
  Evidence: Source URLs listed. Confidence level per finding.
```

### Step 2: EXECUTE + VERIFY (Sensor — After Each Phase)

Execute each phase one at a time. After EACH phase, run the verification checks.

**Verification is DETERMINISTIC — use code, not judgment:**

| What to Verify | How (Deterministic) | NOT This (Unreliable) |
|---------------|--------------------|-----------------------|
| File exists | `ls`, `cat`, `stat` | "I created the file" |
| Code works | Run it, check exit code | "The code looks correct" |
| Server responds | `curl localhost:PORT` | "The server should be running" |
| Tests pass | Run test command, count pass/fail | "Tests should pass" |
| JSON is valid | `python3 -c "import json; json.load(open('file'))"` | "The JSON looks right" |
| URL is real | `curl -sI URL`, check status code | "This is a reputable source" |
| Browser action worked | Screenshot + URL check | "I clicked the button" |
| File not empty | `wc -l file` or `stat --format=%s file` | "I wrote content to it" |

**If verification FAILS at any phase:**
1. Do NOT proceed to the next phase
2. Do NOT pretend it passed
3. Report the failure honestly to the user
4. Show what went wrong (error output, screenshot, etc.)
5. Ask the user: "This failed because [reason]. Should I try a different approach, or would you like to handle this?"

### Step 3: REPORT (Evidence-Based Completion)

When all phases are done and verified, deliver the result WITH evidence.

**Report format depends on user's visibility setting:**

**Silent mode:** Just deliver the result naturally. No mention of phases or verification. But the work IS verified — the user just doesn't see the process.

**Minimal mode:** Brief status after completion:
```
✅ Done — built the API with 3 endpoints. Server running on port 3000.
Verified: all endpoints responding, tests passing (5/5).
```

**Verbose mode:** Full phase breakdown:
```
✅ Task Complete

Phase 1: Scaffold → ✅ Project created, deps installed
Phase 2: Core Logic → ✅ 3 endpoints, lint clean
Phase 3: Integration → ✅ Server starts, all routes respond  
Phase 4: Polish → ✅ Error handling added, 5/5 tests pass

Evidence: [terminal output / test results / screenshot]
```

---

## Deterministic Handlers (The Harness's Secret Weapon)

These are things the harness does with PLAIN CODE — no LLM intelligence needed.
This is what makes even weak models succeed.

### For Every Task Type:

**Pre-execution checks:**
- Before writing a file: check if it already exists (avoid accidental overwrite)
- Before running a command: verify the tool/binary exists (`which node`, `which python3`)
- Before editing: read the current file first (know what you're changing)

**Post-execution checks:**
- After writing a file: read it back, verify content
- After running a command: check exit code (0 = success, non-zero = failure)
- After starting a server: `curl` it to verify it responds
- After browser action: check URL, look for error elements

### For Browser Tasks Specifically:

**Login Handler Pattern (from Tejas Kumar):**
```
After EVERY browser action:
1. Check current URL
2. If URL contains "/login" or "/signin" or "/auth":
   → This is a login wall
   → Handle deterministically (fill credentials + submit)
   → Do NOT ask the LLM to figure out login
3. If URL is expected: continue
```

**Error Detection Pattern:**
```
After EVERY browser action:
1. Check for common error indicators in page:
   - Error messages (role="alert", .error, .error-message)
   - 404/500 pages
   - CAPTCHA elements
   - Unexpected modals/popups
2. If detected: report to user with screenshot, don't retry blindly
```

### For Coding Tasks Specifically:

**The Lint-Test-Run Chain:**
```
After writing/editing code:
1. If linter available: run it → fix any errors before proceeding
2. If tests exist: run them → report results
3. If it's a server/app: start it → curl to verify
4. If it's a script: run it → check output matches expectation
```

**The "Actually Run It" Rule:**
```
NEVER claim code works without running it.
- Wrote a Python script? → python3 script.py
- Wrote an API? → start it, curl it
- Wrote a React app? → npm start, check localhost
- Wrote a CLI tool? → run it with test args
If you can't run it, say so. Don't guess.
```

---

## Setup Wizard (First Run)

When this skill is first activated, ask the user ONE question:

```
⚙️ Harness Engine installed! Quick setup:

How much do you want to see about my verification process?

1. 🔇 Silent — just better results, no extra output
2. 📊 Minimal — brief verification summaries
3. 📋 Verbose — full phase breakdowns with evidence

Pick 1, 2, or 3 (you can change this anytime by saying "harness settings"):
```

Store the preference. Default to **Minimal** if the user doesn't respond.

---

## What This Skill Does NOT Do

- ❌ Does NOT add extra LLM calls (classification is in your head, not an API call)
- ❌ Does NOT slow down simple responses (Q&A bypasses the harness entirely)
- ❌ Does NOT auto-retry on failure (asks the user — human in the loop)
- ❌ Does NOT require any code installation (it's just instructions)
- ❌ Does NOT hide problems (honest failure > fake success)

---

## Examples

### Example 1: User says "build me a todo API in Node.js"

**Without harness-engine:**
Agent writes all files at once → says "Done! Your API is ready" → half the imports are wrong, server crashes on start.

**With harness-engine:**
```
Phase 1: Scaffold
  → mkdir, npm init, install express
  → Verify: package.json exists ✅, node_modules exists ✅

Phase 2: Core Logic
  → Write server.js with CRUD routes
  → Verify: node -c server.js (syntax check) ✅, eslint ✅

Phase 3: Integration  
  → Start server: node server.js
  → Verify: curl localhost:3000/todos → 200 OK ✅
  → Test POST, GET, DELETE → all work ✅

Phase 4: Polish
  → Add error handling, input validation
  → Verify: send bad input → proper error response ✅
  
Report: "Built todo API on port 3000. 4 endpoints, all verified working."
Evidence: curl outputs showing each endpoint responding correctly.
```

### Example 2: User says "research the best AI frameworks in 2026"

**Without harness-engine:**
Agent writes a long response with some frameworks → some info is outdated, one framework doesn't exist, no sources cited.

**With harness-engine:**
```
Phase 1: Gather
  → Search 5+ sources about AI frameworks 2026
  → Verify: each URL fetched successfully ✅ (3 URLs return 200, 1 returns 404 → excluded)

Phase 2: Cross-Reference
  → Compare rankings across sources
  → Verify: LangChain mentioned in 4/4 sources ✅, "AgentFlow" mentioned in 1 source only ⚠️ (flagged as low confidence)

Phase 3: Synthesize
  → Compile findings with citations
  → Verify: every claim has ≥1 source ✅, low-confidence items explicitly marked ✅

Report: findings with inline citations + confidence levels.
```

### Example 3: User says "what's the capital of France?"

**Without harness-engine:** "Paris."
**With harness-engine:** "Paris." (harness NOT activated — this isn't a task)

Zero overhead for non-tasks.

---

## Changing Settings

User can say any of these at any time:
- "harness settings" → show current config, allow changes
- "harness silent" → switch to silent mode
- "harness minimal" → switch to minimal mode  
- "harness verbose" → switch to verbose mode
- "harness off" → temporarily disable for this session
- "harness on" → re-enable

---

## The Principle

> "Stop trying to make the AI smarter. Start making the cage smarter."
> — The essence of harness engineering

> "Anytime you find an agent makes a mistake, you take the time to engineer a 
> solution such that the agent never makes that mistake again."
> — Mitchell Hashimoto

> "I did not change the prompt once. The harness changed the outcome."
> — Tejas Kumar

This skill IS the harness. Install it, and your agent engineers its way to reliable results — every time, regardless of model.
