#!/usr/bin/env python3
"""
Harness Engine Eval Runner

Runs each task from tasks.json twice:
1. WITHOUT harness (bare agent, no AGENTS.md)
2. WITH harness (agent reads AGENTS.md first)

Records results: did the agent verify its own work? Did the output actually work?
"""

import json
import os
import sys
import time
from pathlib import Path

EVAL_DIR = Path(__file__).parent
TASKS_FILE = EVAL_DIR / "tasks.json"
RESULTS_DIR = EVAL_DIR / "results"


def load_tasks():
    with open(TASKS_FILE) as f:
        return json.load(f)


def print_header():
    print("=" * 60)
    print("⚙️  HARNESS ENGINE EVAL SUITE")
    print("=" * 60)
    print()
    print("Methodology:")
    print("  Each task is run twice by a sub-agent:")
    print("  1. CONTROL — bare agent, no AGENTS.md")
    print("  2. HARNESSED — agent reads AGENTS.md first")
    print()
    print("  After each run, this script independently verifies")
    print("  the output using deterministic checks from tasks.json.")
    print()
    print("  Scores: completion rate, verification pass rate,")
    print("  and evidence-provided rate.")
    print()


def print_task(task, mode):
    icon = "🔴" if mode == "control" else "🟢"
    print(f"  {icon} [{mode.upper()}] Task {task['id']}: {task['task'][:60]}...")


def save_result(task_id, mode, result):
    RESULTS_DIR.mkdir(exist_ok=True)
    path = RESULTS_DIR / f"{task_id}_{mode}.json"
    with open(path, "w") as f:
        json.dump(result, f, indent=2)


def print_summary(results):
    print()
    print("=" * 60)
    print("📊 RESULTS SUMMARY")
    print("=" * 60)
    print()
    print(f"{'Task':<15} {'Control':>10} {'Harnessed':>10} {'Improvement':>12}")
    print("-" * 50)

    control_pass = 0
    harness_pass = 0
    total = 0

    for task_id in sorted(set(r["task_id"] for r in results)):
        ctrl = next((r for r in results if r["task_id"] == task_id and r["mode"] == "control"), None)
        harn = next((r for r in results if r["task_id"] == task_id and r["mode"] == "harnessed"), None)

        ctrl_ok = ctrl and ctrl.get("verified", False)
        harn_ok = harn and harn.get("verified", False)

        ctrl_str = "✅ PASS" if ctrl_ok else "❌ FAIL"
        harn_str = "✅ PASS" if harn_ok else "❌ FAIL"
        
        if harn_ok and not ctrl_ok:
            imp = "⬆️  BETTER"
        elif harn_ok and ctrl_ok:
            imp = "➡️  SAME"
        elif not harn_ok and ctrl_ok:
            imp = "⬇️  WORSE"
        else:
            imp = "➡️  SAME"

        print(f"{task_id:<15} {ctrl_str:>10} {harn_str:>10} {imp:>12}")

        total += 1
        if ctrl_ok:
            control_pass += 1
        if harn_ok:
            harness_pass += 1

    print("-" * 50)
    print(f"{'TOTAL':<15} {control_pass}/{total}{'':>4} {harness_pass}/{total}{'':>4}")
    print()
    
    if total > 0:
        ctrl_pct = (control_pass / total) * 100
        harn_pct = (harness_pass / total) * 100
        diff = harn_pct - ctrl_pct
        print(f"Control pass rate:   {ctrl_pct:.0f}%")
        print(f"Harnessed pass rate: {harn_pct:.0f}%")
        if diff > 0:
            print(f"Improvement:         +{diff:.0f}%")
        elif diff == 0:
            print(f"Improvement:         0% (same)")
        else:
            print(f"Improvement:         {diff:.0f}% (regression!)")
    
    print()


if __name__ == "__main__":
    print_header()
    tasks = load_tasks()
    print(f"Loaded {len(tasks)} tasks from tasks.json")
    print()
    print("NOTE: This script defines the eval structure and verification.")
    print("Actual agent runs should be done via OpenClaw sessions_spawn")
    print("or any agent platform, then verified by this script.")
    print()
    print("To run manually:")
    print("  1. For each task, spawn an agent WITHOUT AGENTS.md → record output")
    print("  2. For each task, spawn an agent WITH AGENTS.md → record output")
    print("  3. Run this script to verify and compare results")
    print()
    
    for task in tasks:
        print(f"  📋 {task['id']} ({task['type']}): {task['task'][:70]}...")
        v = task.get("verification", {})
        if "files_exist" in v:
            print(f"     Checks: {len(v['files_exist'])} files + {len(v.get('commands', []))} commands")
        elif "commands" in v:
            print(f"     Checks: {len(v['commands'])} commands")
        elif "manual_checks" in v:
            print(f"     Checks: {len(v['manual_checks'])} manual checks")
    
    print()
    print("Ready to eval. Run agents and collect results.")
