# Changelog

All notable changes to Harness Engine will be documented here.

## [0.2.0] - 2026-05-27

### Changed
- **PIVOTED from SKILL.md to AGENTS.md** — works on ANY agent platform, not just OpenClaw
- Trimmed from 450 lines to 75 lines — sharp, no fluff
- Added real eval suite with before/after proof (67% → 100% pass rate)
- Honest claims in README — no more "makes ANY model reliable"
- Added eval/ directory with tasks.json, run_eval.py, and actual results

### Removed
- SKILL.md (replaced by AGENTS.md)
- Setup wizard (not needed for AGENTS.md)
- Visibility modes (agent just follows protocol)

## [0.1.0] - 2026-05-27

### Added
- Initial release as OpenClaw SKILL.md
- Task classification decision tree (coding, browser, file ops, research)
- Phase planning templates for all 4 task types
- Deterministic verification sensor library
- Evidence-based reporting (silent/minimal/verbose modes)
- Full research documentation from SAMURAI multi-agent swarm (2,500+ lines)

### Research Sources
- Tejas Kumar (IBM) — AI Harnesses talk
- Mitchell Hashimoto — Agent = Model + Harness
- Martin Fowler — Guides + Sensors taxonomy
- OpenAI — Harness Engineering (1M LOC experiment)
- Stripe Minions — Blueprint architecture
- Anthropic — Building Effective Agents
- Claude Code, Codex, Cursor, Devin, Aider, SWE-Agent verification patterns
- Playwright, browser-use, Selenium verification patterns
- SLSA, Terraform, Ansible verification patterns
- Perplexity, RAGAS, urlhealth research verification patterns
