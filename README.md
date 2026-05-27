<p align="center">
  <img src="assets/banner.png" alt="Harness Engine" width="100%" />
</p>

<h1 align="center">⚙️ Harness Engine</h1>

<p align="center">
  <strong>Universal self-harnessing system for AI agents</strong>
</p>

<p align="center">
  <a href="#-what-it-does">What It Does</a> •
  <a href="#-the-problem">The Problem</a> •
  <a href="#-how-it-works">How It Works</a> •
  <a href="#-install">Install</a> •
  <a href="#-examples">Examples</a> •
  <a href="#-research">Research</a> •
  <a href="#-contributing">Contributing</a>
</p>

<p align="center">
  <a href="https://clawhub.ai"><img src="https://img.shields.io/badge/ClawHub-harness--engine-blue?style=flat-square" alt="ClawHub" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-green?style=flat-square" alt="License" /></a>
  <a href="https://github.com/sujalmanpara/harness-engine/stargazers"><img src="https://img.shields.io/github/stars/sujalmanpara/harness-engine?style=flat-square" alt="Stars" /></a>
</p>

---

> *"Stop trying to make the AI smarter. Start making the cage smarter."*

**Harness Engine** is an `AGENTS.md` template that significantly improves AI agent reliability. Drop it into any repo or workspace — your agent starts breaking tasks into verified phases, uses deterministic checks instead of guessing, and delivers results with evidence instead of assertions.

Works with **any agent platform** that reads AGENTS.md: Claude Code, Cursor, Codex, OpenClaw, and more.

No code to install. No framework. No extra API calls. Just ~80 lines of structured instructions.

---

## 🔴 The Problem

Every AI agent today has the same failure modes:

| Failure | What Happens | How Often |
|---------|-------------|-----------|
| **One-shot everything** | Agent tries to build the entire project in one go. Half of it is broken. | Very common |
| **Claims "done" without proof** | Agent says "I created your API" but never ran it. Server crashes on start. | Extremely common |
| **Lies about success** | Agent reports "all tests passing" when no tests were run. | Common |
| **No verification** | Agent writes files but never reads them back. Creates JSON that doesn't parse. | Universal |
| **No error recovery** | Something fails → agent panics, gives up, or pretends it didn't happen. | Common |

**88% of AI agent projects never reach production.** The fix is almost never "better prompts" or "better models" — it's better harnesses.

## 💡 The Insight

From [Tejas Kumar's (IBM) talk at AI Engineer Europe](https://youtu.be/C_GG5g38vLU):

> *"I did not change the prompt once. I did not change the model. I just built a harness, and the outcome radically changed."*

He used **GPT-3.5 Turbo** (a 2023 model) and made it reliably complete browser automation tasks — by adding guardrails, verification, and deterministic handlers around it.

**The formula** (coined by [Mitchell Hashimoto](https://mitchellh.com/writing/my-ai-adoption-journey)):

```
Agent = Model + Harness
```

The model is a commodity. The harness is the competitive moat.

## 📊 Eval Results (Proof It Works)

We ran 3 tasks × 2 modes (control vs harnessed) on Claude Sonnet 4.6, then independently verified all outputs:

| Task | Control | Harnessed | Difference |
|------|---------|-----------|------------|
| Calculator script | ✅ PASS | ✅ PASS | Same |
| Project structure | ❌ FAIL (broken dirs) | ✅ PASS | **Harness caught bug** |
| Backup script | ✅ PASS | ✅ PASS | Same |
| **Pass rate** | **67%** | **100%** | **+33%** |

The key finding: the unharnessed agent created `{src,tests,docs}` as a single literal directory instead of three separate ones — and never noticed. The harnessed agent verified its file structure and got it right.

> Full results with methodology: [`eval/results/EVAL_RESULTS.md`](eval/results/EVAL_RESULTS.md)

**Honest caveats:** Small sample (3 tasks). Sonnet is already strong — differences are likely larger with weaker models. More evals coming.

## ✅ What It Does

The AGENTS.md template makes your agent:

1. **Detects** actionable tasks (coding, browser, file ops, research) — zero overhead for simple Q&A
2. **Plans phases** — breaks complex work into small, verifiable steps
3. **Executes with verification** — after each phase, runs deterministic checks (actually runs the code, checks files exist, fetches URLs)
4. **Uses determinism over intelligence** — plain code for everything that doesn't need AI thinking
5. **Reports with evidence** — never says "done" without proof (terminal output, test results, screenshots)
6. **Fails honestly** — if something breaks, tells you what and why instead of pretending

## 🔧 How It Works

```
User: "Build me a todo API in Node.js"
                    ↓
            Task detected: CODING
                    ↓
    ┌─────────────────────────────────┐
    │  Phase 1: SCAFFOLD              │
    │  → mkdir, npm init, install     │
    │  → Verify: package.json exists? │ ✅
    │           node_modules exists?  │ ✅
    ├─────────────────────────────────┤
    │  Phase 2: CORE LOGIC            │
    │  → Write server.js with routes  │
    │  → Verify: node -c server.js    │ ✅
    │           eslint passes?        │ ✅
    ├─────────────────────────────────┤
    │  Phase 3: INTEGRATION           │
    │  → Start server                 │
    │  → Verify: curl localhost:3000  │ ✅
    │           POST/GET/DELETE work? │ ✅
    ├─────────────────────────────────┤
    │  Phase 4: POLISH                │
    │  → Error handling, validation   │
    │  → Verify: bad input → 400?    │ ✅
    │           tests pass?           │ ✅
    └─────────────────────────────────┘
                    ↓
    "Done — 4 endpoints, all verified working."
    Evidence: curl outputs for each endpoint.
```

For non-tasks like "what's 2+2?" → responds normally with **zero overhead**.

## 📦 Install

### Any Agent Platform (Claude Code, Cursor, Codex, etc.)
Copy `AGENTS.md` into your project root:
```bash
curl -o AGENTS.md https://raw.githubusercontent.com/sujalmanpara/harness-engine/main/AGENTS.md
```

### OpenClaw
```bash
# Copy to workspace
curl -o ~/.openclaw/workspace/AGENTS.md https://raw.githubusercontent.com/sujalmanpara/harness-engine/main/AGENTS.md
```

### Manual
```bash
git clone https://github.com/sujalmanpara/harness-engine.git
cp harness-engine/AGENTS.md /your/project/
```

That's it. The agent reads AGENTS.md on every session and follows the protocol.

## 📋 Examples

### Coding Task

**Without harness-engine:**
> "I've created your Flask API with all the endpoints. It should work great!"
> *(Never ran it. Server crashes on import error.)*

**With harness-engine:**
> ✅ Task Complete
> - Phase 1: Scaffold → ✅ venv created, Flask installed
> - Phase 2: Core Logic → ✅ 3 endpoints, syntax check passed
> - Phase 3: Integration → ✅ Server starts on port 5000, all endpoints respond
> - Phase 4: Polish → ✅ Error handling works, bad input returns 400
>
> Evidence: `curl localhost:5000/health` → `{"status": "ok"}`

### Research Task

**Without harness-engine:**
> "Here are the top AI frameworks: LangChain, CrewAI, AgentFlow..."
> *(AgentFlow doesn't exist. No sources cited.)*

**With harness-engine:**
> ✅ Research Complete (4 sources verified)
> - LangChain — mentioned in 4/4 sources ✅ (high confidence)
> - CrewAI — mentioned in 3/4 sources ✅ (high confidence)  
> - ~~AgentFlow~~ — only 1 unverified blog, URL returns 404 ❌ (excluded)
>
> Sources: [1] langchain.com, [2] github.com/..., [3] arxiv.org/..., [4] blog.anthropic.com/...

### Simple Question

**User:** "What's the capital of France?"
**With harness-engine:** "Paris." *(Harness not activated — zero overhead)*

## 🏗️ Architecture

The skill is built on Martin Fowler's **Guides + Sensors** taxonomy:

| Component | Type | What It Does |
|-----------|------|-------------|
| **Task Classifier** | Guide | Detects if a message needs harnessing (decision tree, no LLM call) |
| **Phase Planner** | Guide | Breaks tasks into verified phases before execution |
| **Deterministic Handlers** | Guide | Login handlers, file checks, pre-exec validation — plain code |
| **Verification Sensors** | Sensor | Runs code, checks files, fetches URLs — deterministic proof |
| **Evidence Reporter** | Sensor | Compiles proof of completion or honest failure report |
| **User Config** | - | Silent / Minimal / Verbose visibility preference |

### Verification is Deterministic

| What to Verify | How (Deterministic) | NOT This (Unreliable) |
|---------------|--------------------|-----------------------|
| File exists | `ls`, `cat`, `stat` | "I created the file" |
| Code works | Run it, check exit code | "The code looks correct" |
| Server responds | `curl localhost:PORT` | "The server should be running" |
| JSON is valid | Parse it programmatically | "The JSON looks right" |
| URL is real | `curl -sI URL`, check status | "This is a reputable source" |

## 📚 Research

This skill was built through deep research across the industry:

### Sources & Inspiration

| Source | Key Insight |
|--------|------------|
| [Tejas Kumar — AI Harnesses (AI Engineer Europe)](https://youtu.be/C_GG5g38vLU) | Weak model + great harness = reliable agent. Don't change the prompt — change the harness. |
| [Mitchell Hashimoto — My AI Adoption Journey](https://mitchellh.com/writing/my-ai-adoption-journey) | "Agent = Model + Harness." Every mistake → permanent fix in harness. |
| [Martin Fowler — Harness Engineering](https://martinfowler.com/articles/harness-engineering.html) | Guides (feedforward) + Sensors (feedback). Computational > Inferential verification. |
| [OpenAI — Harness Engineering](https://openai.com/index/harness-engineering/) | 1M LOC, 0 human-written lines. AGENTS.md as table of contents, not encyclopedia. |
| [Stripe — Minions](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents) | 1,300+ PRs/week. Blueprint architecture: deterministic nodes + agent nodes. 2-round CI max. |
| [Anthropic — Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents) | Start simple. Workflow patterns. Human-in-the-loop as a tool call. |
| [LangChain 2026 Survey](https://blog.langchain.dev/) | 88% of agent projects fail. Quality is #1 barrier (32%). 52% run evals. |

### Research Methodology

Built using a [SAMURAI](https://github.com/openclaw/openclaw) multi-agent research swarm:
- 4 parallel research agents covering coding verification, browser verification, file ops, and meta-harness patterns
- 2,500+ lines of primary source research
- Every pattern traced to a real production system

Full research findings available in [`docs/`](docs/).

## ⚙️ Customization

AGENTS.md is just a text file — edit it to fit your workflow:

- Add project-specific verification commands
- Add your own deterministic handlers
- Adjust the verification table for your stack
- Merge with your existing AGENTS.md

## 🗺️ Roadmap

- [x] v0.1 — Core skill with 4 task types (coding, browser, files, research)
- [ ] v0.2 — System/DevOps task support
- [ ] v0.3 — Data processing task support
- [ ] v0.4 — Multi-task decomposition for complex mixed tasks
- [ ] v0.5 — Self-improving harness (learns from failures)
- [ ] v1.0 — Production-grade with eval suite

## 🤝 Contributing

Contributions welcome! This is an open-source project.

1. Fork it
2. Create your branch (`git checkout -b feature/amazing-feature`)
3. Commit (`git commit -m 'Add amazing feature'`)
4. Push (`git push origin feature/amazing-feature`)
5. Open a PR

### Ideas for Contributions
- New task type templates (DevOps, data processing, creative)
- Better verification sensors
- Real-world test cases
- Translations of SKILL.md for different agent platforms

## 📄 License

MIT — see [LICENSE](LICENSE) for details.

## 🙏 Credits

Created by [Sujal Manpara](https://github.com/sujalmanpara) with research-driven engineering via [Agent-DNA](https://github.com/openclaw/openclaw) methodology.

Inspired by the brilliant work of Tejas Kumar, Mitchell Hashimoto, Martin Fowler, and the teams at Anthropic, OpenAI, and Stripe who pioneered harness engineering.

---

<p align="center">
  <strong>The model is the brain. The harness is the engineering.</strong><br/>
  <em>Install the harness. Ship reliable agents.</em>
</p>
