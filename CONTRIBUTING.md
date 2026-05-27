# Contributing to Harness Engine

Thanks for your interest in contributing! 🎉

## How to Contribute

### Report Issues
- Found a task type that isn't handled well? Open an issue.
- Agent not following the harness protocol? Describe the scenario.
- Have an idea for a new verification sensor? We'd love to hear it.

### Submit Changes
1. Fork the repo
2. Create a branch: `git checkout -b feature/your-feature`
3. Make your changes
4. Test with a real agent if possible
5. Commit: `git commit -m 'Add your feature'`
6. Push: `git push origin feature/your-feature`
7. Open a PR with a clear description

### What We're Looking For
- **New task type templates** — DevOps, data processing, creative, communication
- **Better verification sensors** — more deterministic checks for edge cases
- **Real-world test cases** — "I tried this task and here's what happened"
- **SKILL.md improvements** — clearer instructions, better examples
- **Documentation** — tutorials, guides, blog posts

### Code of Conduct
Be respectful. Be constructive. We're all here to make AI agents more reliable.

## Architecture

The skill is intentionally simple:
- `SKILL.md` — the entire skill (instructions the agent reads)
- `README.md` — documentation
- `docs/` — research findings and design docs

No code. No framework. Just structured instructions that change agent behavior.

## Questions?

Open an issue or reach out on the [OpenClaw Discord](https://discord.com/invite/clawd).
