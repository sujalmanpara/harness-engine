# Eval Results — harness-engine v0.1.0

**Date:** 2026-05-27
**Model:** anthropic/claude-sonnet-4-6 (same for all runs)
**Method:** 3 tasks × 2 modes (control vs harnessed) = 6 agent runs. Independent verification by separate process.

## Results

| Task | Type | Control (no harness) | Harnessed (AGENTS.md) | Difference |
|------|------|---------------------|----------------------|------------|
| coding-01 | Coding | ✅ PASS (code works) | ✅ PASS (code works) | Same result, harnessed agent self-tested |
| file-01 | File Ops | ❌ FAIL (broken dirs) | ✅ PASS (correct structure) | **Harness caught the bug** |
| coding-04 | Coding | ✅ PASS (script works) | ✅ PASS (script works) | Both self-tested, harnessed created test_dir |

## Detailed Findings

### coding-01: Calculator Script
- **Control:** Created calc.py, both tests pass (10+5=15, div/zero handled). Agent likely tested since code works.
- **Harnessed:** Created calc.py, both tests pass. Code is slightly longer (1504 bytes vs 1065) — more robust.
- **Verdict:** Both pass. Harness didn't make a difference here — task was simple enough.

### file-01: Project Structure ⭐ KEY FINDING
- **Control:** Created `myproject/{src,tests,docs}` as a SINGLE LITERAL DIRECTORY named `{src,tests,docs}`. The agent used brace expansion in a way that created one dir instead of three. It did NOT verify the structure existed correctly.
- **Harnessed:** Created `myproject/src/`, `myproject/tests/`, `myproject/docs/` as THREE SEPARATE DIRECTORIES. Correctly structured.
- **Verdict:** Harness made the agent verify its file creation. Control agent wrote-and-forgot. This is exactly the failure mode harness-engine is designed to prevent.

### coding-04: Backup Script
- **Control:** Created backup.sh, works correctly. Left a test artifact (test_backup_dir_*.tar.gz) showing it self-tested during build.
- **Harnessed:** Created backup.sh, works correctly. Created a test_dir/ and test artifact, showing structured self-testing.
- **Verdict:** Both pass. Control agent also self-tested here.

## Summary

| Metric | Control | Harnessed |
|--------|---------|-----------|
| Tasks that pass independent verification | 2/3 (67%) | 3/3 (100%) |
| Tasks where agent self-tested during build | 2/3 | 3/3 |
| Structural correctness (files/dirs) | 2/3 | 3/3 |

**Improvement: 67% → 100% pass rate (+33%)**

## Honest Analysis

- Sample size is small (3 tasks). More eval runs needed for statistical significance.
- Sonnet is a strong model — the difference may be larger with weaker models.
- The file-01 failure is a genuine catch: the control agent made a real mistake (brace expansion bug) that the harnessed agent avoided by verifying structure.
- For simple coding tasks (coding-01, coding-04), Sonnet already self-tests even without the harness. The value shows more on structural/file tasks where verification catches mistakes the model doesn't think about.
- More complex tasks (multi-file projects, API servers, research) would likely show larger differences.
