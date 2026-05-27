# Phase 2: Architecture — harness-engine

## The Formula
```
Agent + harness-engine = Self-Harnessed Agent
```

## How It Works (High-Level Flow)

```
User Message
    ↓
[TASK CLASSIFIER] — "Does this need harnessing?"
    ↓ NO → normal response (no overhead)
    ↓ YES → detect task type
    ↓
[HARNESS PLANNER] — generates a harness plan
    ↓
    ├── Guides (before each phase)
    ├── Execution (do the work)
    ├── Sensors (verify each phase)
    └── Report (honest evidence-based result)
    ↓
[CHECKPOINT] — did verification pass?
    ↓ YES → deliver result + evidence
    ↓ NO → report failure honestly to user, ask what to do
```

## Component Architecture

### 1. TASK CLASSIFIER (The Brain Gate)
Determines if a message needs harnessing and what type.

**Classification Categories:**
| Category | Trigger Signals | Harness? |
|----------|----------------|----------|
| Simple Q&A | "what is...", "explain...", "how does..." | ❌ NO |
| Casual chat | greetings, opinions, jokes | ❌ NO |
| CODING | "build", "create app", "fix bug", "write code", "make website" | ✅ YES |
| BROWSER | "go to", "click", "fill form", "scrape", "automate browser" | ✅ YES |
| FILE OPS | "create file", "organize", "rename", "move files", "edit config" | ✅ YES |
| RESEARCH | "find out", "research", "compare", "what are the best", "look up" | ✅ YES |
| MIXED | combination of above | ✅ YES (multi-phase) |

**Implementation:** A decision tree in the SKILL.md instructions. NOT a separate LLM call — zero overhead for non-harnessed tasks.

### 2. HARNESS PLANNER (The Architect)
Once a task is classified, the planner breaks it into phases with verification.

**Planning Template per Task Type:**

#### CODING Tasks:
```
Phase 1: SCAFFOLD — create project structure
  Sensor: verify files exist, structure makes sense
Phase 2: IMPLEMENT — write the core logic  
  Sensor: run lint, check for syntax errors
Phase 3: INTEGRATE — connect pieces together
  Sensor: run the code / start server, check for runtime errors
Phase 4: VERIFY — end-to-end check
  Sensor: test the actual functionality, provide evidence (output, screenshot, test results)
```

#### BROWSER Tasks:
```
Phase 1: NAVIGATE — go to target URL
  Sensor: verify URL is correct, page loaded
Phase 2: INTERACT — perform the action (click, fill, etc.)
  Sensor: check DOM changed, URL changed, screenshot before/after
Phase 3: VERIFY — confirm the action worked
  Sensor: check for error messages, login walls, expected result
```

#### FILE OPS Tasks:
```
Phase 1: PLAN — list what files need to change
  Sensor: verify paths are valid, no destructive overwrites
Phase 2: EXECUTE — create/edit/move files
  Sensor: read-back verification (re-read file, check content matches intent)
Phase 3: VALIDATE — check file integrity
  Sensor: format validation, non-empty check, schema validation if applicable
```

#### RESEARCH Tasks:
```
Phase 1: SEARCH — gather information from multiple sources
  Sensor: verify URLs are real (fetch them), count sources
Phase 2: CROSS-REFERENCE — compare facts across sources
  Sensor: flag contradictions, note confidence level per fact
Phase 3: SYNTHESIZE — compile findings
  Sensor: every claim must have a source citation, flag unsourced claims
```

### 3. EXECUTION ENGINE (The Worker)
The agent executes each phase normally using its existing tools. No new tools needed — harness-engine just structures HOW the agent uses them.

### 4. SENSOR LIBRARY (The Inspector)
Deterministic verification checks that run after each phase.

**Coding Sensors:**
- `file_exists_check` — do the expected files exist?
- `syntax_check` — run linter/compiler, check exit code
- `runtime_check` — execute the code, check for errors in stdout/stderr
- `test_check` — run tests if they exist, report pass/fail count
- `evidence_capture` — save terminal output as proof

**Browser Sensors:**
- `url_check` — is the current URL what we expected?
- `error_detection` — check for login walls, error messages, CAPTCHAs
- `screenshot_capture` — take screenshot as visual proof
- `dom_state_check` — verify expected element exists/changed

**File Sensors:**
- `readback_verify` — re-read the file, confirm content matches
- `non_empty_check` — file is not empty (0 bytes)
- `format_check` — if JSON/YAML/etc, parse it to verify valid format
- `diff_check` — show what changed vs what was intended

**Research Sensors:**
- `url_liveness` — fetch each cited URL, verify it loads
- `multi_source_check` — is this fact confirmed by 2+ sources?
- `claim_source_match` — does each claim have an explicit source?
- `confidence_flag` — mark low-confidence findings explicitly

### 5. REPORTER (The Honest Messenger)
After all phases complete, generates an evidence-based report.

**Report Template:**
```
✅ Task Complete (or ❌ Task Failed)

What was done:
- Phase 1: [description] → ✅ Verified
- Phase 2: [description] → ✅ Verified  
- Phase 3: [description] → ❌ Failed (reason)

Evidence:
- [terminal output / screenshot / test results / URLs checked]

Issues found:
- [honest list of problems, if any]
```

**Key Rule:** NEVER say "done" without evidence. Every completion must cite proof.

### 6. USER CONFIG (The Preferences)
Set during first-run setup wizard:

```yaml
harness_engine:
  visibility: minimal  # silent | minimal | verbose
  ask_on_failure: true  # ask user when verification fails
  auto_plan: true       # automatically generate phase plan
  task_types:
    coding: true
    browser: true
    files: true
    research: true
```

## What This is NOT
- NOT a sub-agent system (no extra LLM calls for classification)
- NOT a framework (no code to install)
- NOT a prompt hack (it's structured methodology baked into skill instructions)
- NOT costly (zero overhead for simple messages, minimal for tasks)

## Implementation as OpenClaw Skill
The entire harness-engine is a SKILL.md file with:
1. Task classification decision tree (in the instructions)
2. Phase planning templates (per task type)
3. Sensor checklists (deterministic verification steps)
4. Report templates (evidence-based completion)
5. Setup wizard instructions (first-run config)

The SKILL.md changes HOW the agent thinks and works — that's the harness.

## Design Principles (from research)
1. **Deterministic where possible** (Tejas Kumar, Stripe) — use code verification, not AI guessing
2. **Evidence over assertion** (Claude Code best practice) — show output, not "it works"
3. **Bounded execution** (Stripe's 2-round CI limit) — don't retry forever
4. **Independent verification** (multi-gate pattern) — verifier ≠ builder
5. **Progressive disclosure** (OpenAI/Lopopolo) — don't flood context, load what's needed
6. **Keep quality left** (Fowler) — catch errors early, not late
7. **Every failure improves the harness** (Hashimoto) — harness grows from mistakes
8. **Human in the loop for hard decisions** (Anthropic Factor 7) — escalate, don't guess
