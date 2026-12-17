#!/usr/bin/env python3
"""Run lightweight validation smoke tests for harness validators."""

from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TESTS = ROOT.parents[1] / "tests" / ROOT.name  # fixtures live outside the distributed plugin
PY = sys.executable
MANIFEST_FILENAME = ".coding-agent-orchestration-harness-install.json"
EXPECTED_INSTALL_FILES = [
    "harness_researcher.toml",
    "harness_worker.toml",
    "harness_reviewer.toml",
    "harness_auditor.toml",
    "references/codex-app-connector-policy.md",
]


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def run(cmd: list[str], expect: int = 0) -> bool:
    print("+ " + " ".join(cmd))
    result = subprocess.run(cmd, cwd=ROOT.parent.parent)
    if result.returncode != expect:
        print(f"Expected exit {expect}, got {result.returncode}", file=sys.stderr)
        return False
    return True


def assert_condition(condition: bool, message: str) -> bool:
    if condition:
        return True
    print(message, file=sys.stderr)
    return False


def run_bootstrap_smoke() -> bool:
    script = ROOT / "skills" / "codex-harness-bootstrap" / "scripts" / "install_codex_harness.py"
    ok = True
    with tempfile.TemporaryDirectory() as tmp:
        codex_home = Path(tmp) / "codex-home"
        ok &= run([PY, str(script), "--scope", "user", "--codex-home", str(codex_home), "--user-instructions", "skip", "--dry-run"], 0)
        if (codex_home / "agents").exists():
            print("dry-run unexpectedly created agents directory", file=sys.stderr)
            ok = False
        ok &= run([PY, str(script), "--scope", "user", "--codex-home", str(codex_home), "--user-instructions", "skip"], 0)
        manifest = codex_home / "agents" / MANIFEST_FILENAME
        try:
            manifest_data = json.loads(manifest.read_text(encoding="utf-8"))
            manifest_files = {item["path"]: item["sha256"] for item in manifest_data["files"]}
            ok &= assert_condition(
                manifest_data["plugin_name"] == "coding-agent-orchestration-harness",
                f"manifest plugin_name mismatch: {manifest_data.get('plugin_name')!r}",
            )
            ok &= assert_condition(
                manifest_data["scope"] == "user",
                f"manifest scope mismatch: {manifest_data.get('scope')!r}",
            )
            ok &= assert_condition(
                sorted(manifest_files) == sorted(EXPECTED_INSTALL_FILES),
                f"manifest files mismatch: {sorted(manifest_files)!r}",
            )
            for rel in EXPECTED_INSTALL_FILES:
                ok &= assert_condition(
                    manifest_files[rel] == sha256(codex_home / "agents" / rel),
                    f"manifest sha256 mismatch for {rel}",
                )
        except Exception as exc:
            print(f"manifest verification failed: {exc}", file=sys.stderr)
            ok = False
        ok &= run([PY, str(script), "--scope", "user", "--codex-home", str(codex_home), "--user-instructions", "skip", "--check"], 0)
        ok &= run([PY, str(script), "--scope", "user", "--codex-home", str(codex_home), "--user-instructions", "skip", "--verify"], 0)
        worker = codex_home / "agents" / "harness_worker.toml"
        worker.write_text(worker.read_text(encoding="utf-8") + "\n# stale\n", encoding="utf-8")
        ok &= run([PY, str(script), "--scope", "user", "--codex-home", str(codex_home), "--user-instructions", "skip", "--check"], 3)
    with tempfile.TemporaryDirectory() as tmp:
        codex_home = Path(tmp) / "codex-home"
        ok &= run([PY, str(script), "--scope", "user", "--codex-home", str(codex_home), "--user-instructions", "skip", "--no-write-manifest"], 0)
        manifest = codex_home / "agents" / MANIFEST_FILENAME
        if manifest.exists():
            print("--no-write-manifest unexpectedly wrote manifest", file=sys.stderr)
            ok = False
        ok &= run([PY, str(script), "--scope", "user", "--codex-home", str(codex_home), "--user-instructions", "skip", "--check"], 3)
    with tempfile.TemporaryDirectory() as tmp:
        codex_home = Path(tmp) / "codex-home"
        ok &= run([PY, str(script), "--scope", "user", "--codex-home", str(codex_home), "--user-instructions", "skip"], 0)
        worker = codex_home / "agents" / "harness_worker.toml"
        worker.unlink()
        worker.mkdir()
        ok &= run([PY, str(script), "--scope", "user", "--codex-home", str(codex_home), "--user-instructions", "skip", "--verify"], 3)
    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp) / "repo"
        (repo / ".git").mkdir(parents=True)
        ok &= run([PY, str(script), "--scope", "repo", "--repo-root", str(repo), "--user-instructions", "skip"], 0)
        ok &= run([PY, str(script), "--scope", "repo", "--repo-root", str(repo), "--user-instructions", "skip", "--verify"], 0)
    return ok


def run_adr_supersession_smoke() -> bool:
    """The validator must reject a live ADR with supersession_scope: partial and accept it once archived."""
    fixture = TESTS / "fixtures" / "invalid-adr-partial-supersession.md"
    validator = ROOT / "scripts" / "validate_harness_package.py"
    ok = True
    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp) / "repo"
        shutil.copytree(ROOT.parent.parent / "docs", repo / "docs")
        shutil.copytree(ROOT, repo / "plugins" / ROOT.name)
        script = repo / "plugins" / ROOT.name / "scripts" / validator.name
        live = repo / "docs" / "smoke" / "decisions" / fixture.name
        live.parent.mkdir(parents=True)
        shutil.copy(fixture, live)
        ok &= run([PY, str(script)], 3)
        archived = live.parent / "superseded" / fixture.name
        archived.parent.mkdir()
        live.rename(archived)
        ok &= run([PY, str(script)], 0)
    return ok


def run_latent_risk_snippet_smoke() -> bool:
    ok = True
    with tempfile.TemporaryDirectory() as tmp:
        plugin = Path(tmp).resolve() / "repo" / "plugins" / ROOT.name
        shutil.copytree(ROOT, plugin)
        script = plugin / "scripts" / "validate_harness_package.py"
        snippets = plugin / "skills" / "subagent-strategy" / "references" / "prompt-snippets.md"
        heading = "## Reviewer snippet (latent-risk routing)"
        topic = "runtime model compatibility"
        cases = [
            ("unchanged", heading, topic, None),
            ("reworded topic", heading, "compatibility with the runtime model", topic),
            ("reworded heading", "## Reviewer guidance for latent risks", topic, "Reviewer latent-risk snippet"),
        ]
        for name, case_heading, case_topic, expected_warning in cases:
            snippets.write_text(
                f"{case_heading}\n\n"
                f"- {case_topic}\n"
                "- public API compatibility\n"
                "- diagnostics\n"
                "- entrypoint intent\n"
                "- collection semantics\n"
                "- build cfg/features\n",
                encoding="utf-8",
            )
            cmd = [PY, str(script)]
            print(f"+ {' '.join(cmd)} ({name})", flush=True)
            result = subprocess.run(cmd, cwd=ROOT.parent.parent, capture_output=True, text=True)
            print(result.stdout, end="")
            print(result.stderr, end="", file=sys.stderr)
            print(f"{name}: exit {result.returncode}", flush=True)
            ok &= assert_condition(result.returncode == 0, f"{name}: expected exit 0")
            snippet_warnings = [
                line for line in result.stderr.splitlines() if line.startswith(f"WARNING: {snippets}:")
            ]
            if expected_warning is None:
                ok &= assert_condition(not snippet_warnings, f"{name}: unexpected snippet warning")
            else:
                ok &= assert_condition(
                    any(expected_warning in line for line in snippet_warnings),
                    f"{name}: expected a snippet warning naming {expected_warning}",
                )
    return ok


def run_clean_split_prose_smoke() -> bool:
    cases = [
        (
            "Orchestrator prose",
            ["agents/Orchestrator.md", "claude/agents/harness-orchestrator.md"],
            "Stage cross-repository improvements for review.\n",
            1,
        ),
        (
            "improvement-loop prose",
            ["skills/improvement-loop/SKILL.md"],
            "---\nname: improvement-loop\n---\n\n"
            "first-party skills and references (update the owning skill directly\n"
            "an update to a first-party skill or reference when that skill is the durable owner\n",
            2,
        ),
        (
            "promotion-guidelines prose",
            ["skills/improvement-loop/references/promotion-guidelines.md"],
            "# Promotion\n\nStage changes for human review.\n",
            1,
        ),
        (
            "rule-template heading",
            ["skills/rulebook/references/rule-suite-templates.md"],
            "# Rule suite templates\n\n## Global Migration Candidates\n",
            1,
        ),
    ]
    ok = True
    for name, paths, text, expected_warnings in cases:
        with tempfile.TemporaryDirectory() as tmp:
            plugin = Path(tmp).resolve() / "repo" / "plugins" / ROOT.name
            shutil.copytree(ROOT, plugin)
            for relative in paths:
                (plugin / relative).write_text(text, encoding="utf-8")
            cmd = [PY, str(plugin / "scripts" / "validate_harness_package.py")]
            print(f"+ {' '.join(cmd)} ({name})", flush=True)
            result = subprocess.run(cmd, cwd=ROOT.parent.parent, capture_output=True, text=True)
            print(result.stdout, end="")
            print(result.stderr, end="", file=sys.stderr)
            print(f"{name}: exit {result.returncode}", flush=True)
            ok &= assert_condition(result.returncode == 0, f"{name}: expected exit 0")
            for relative in paths:
                warnings = [
                    line for line in result.stderr.splitlines() if line.startswith(f"WARNING: {plugin / relative}:")
                ]
                ok &= assert_condition(
                    len(warnings) == expected_warnings,
                    f"{name}: expected {expected_warnings} warnings for {relative}, got {len(warnings)}",
                )
    return ok


def run_design_routing_smoke() -> bool:
    with tempfile.TemporaryDirectory() as tmp:
        plugin = Path(tmp) / "repo" / "plugins" / ROOT.name
        shutil.copytree(ROOT, plugin)
        cmd = [PY, str(plugin / "scripts" / "validate_harness_package.py")]
        ok = run(cmd, 0)
        for adapter in (
            plugin / "agents" / "Researcher.md",
            plugin / "claude" / "agents" / "harness-reviewer.md",
            plugin / "codex" / "agent-templates" / "harness_researcher.toml",
        ):
            original = adapter.read_text(encoding="utf-8")
            adapter.write_text(original.replace("references/design-cycle.md", "wrong/design-cycle.md"), encoding="utf-8")
            ok &= run(cmd, 3)
            adapter.write_text(original, encoding="utf-8")
        (plugin / "skills" / "orchestration-harness" / "references" / "design-cycle.md").unlink()
        return run(cmd, 3) and ok


def run_claude_default_agent_smoke() -> bool:
    cases = [
        ("missing settings", None),
        ("invalid JSON", "{"),
        ("non-object settings", "[]"),
        ("missing agent", "{}"),
        ("non-string agent", '{"agent": []}'),
        ("empty agent", '{"agent": ""}'),
        ("unknown agent", '{"agent": "unknown-agent"}'),
    ]
    ok = True
    with tempfile.TemporaryDirectory() as tmp:
        plugin = Path(tmp).resolve() / "repo" / "plugins" / ROOT.name
        shutil.copytree(ROOT, plugin)
        settings = plugin / "settings.json"
        script = plugin / "scripts" / "validate_harness_package.py"
        for name, text in cases:
            if text is None:
                settings.unlink()
            else:
                settings.write_text(text, encoding="utf-8")
            print(f"Claude default agent: {name}", flush=True)
            ok &= run([PY, str(script)], 3)
    return ok


def main() -> int:
    fixtures = TESTS / "fixtures"
    checks: list[tuple[list[str], int]] = [
        ([PY, "-m", "py_compile", str(ROOT / "scripts" / "validate_harness_package.py")], 0),
        ([PY, "-m", "py_compile", str(ROOT / "scripts" / "run_validation_smoke_tests.py")], 0),
        ([PY, "-m", "py_compile", str(ROOT / "skills" / "plan-format" / "scripts" / "validate_plan.py")], 0),
        ([PY, "-m", "py_compile", str(ROOT / "skills" / "subagent-report-contract" / "scripts" / "validate_worker_report.py")], 0),
        ([PY, "-m", "py_compile", str(ROOT / "skills" / "wave-integration" / "scripts" / "validate_closeout.py")], 0),
        ([PY, str(ROOT / "scripts" / "validate_harness_package.py")], 0),
        ([PY, str(ROOT / "skills" / "plan-format" / "scripts" / "validate_plan.py"), "--file", str(fixtures / "valid-plan.md"), "--mode", "balanced"], 0),
        ([PY, str(ROOT / "skills" / "plan-format" / "scripts" / "validate_plan.py"), "--file", str(fixtures / "valid-plan-canonical-ui-waiver.md"), "--mode", "balanced"], 0),
        ([PY, str(ROOT / "skills" / "plan-format" / "scripts" / "validate_plan.py"), "--file", str(fixtures / "invalid-plan-missing-validation-owner.md"), "--mode", "balanced"], 3),
        ([PY, str(ROOT / "skills" / "plan-format" / "scripts" / "validate_plan.py"), "--file", str(fixtures / "invalid-plan-ui-waiver-prose.md"), "--mode", "balanced"], 3),
        ([PY, str(ROOT / "skills" / "plan-format" / "scripts" / "validate_plan.py"), "--file", str(fixtures / "invalid-plan-unrelated-canonical-waiver.md"), "--mode", "balanced"], 3),
        ([PY, str(ROOT / "skills" / "wave-integration" / "scripts" / "validate_closeout.py"), "--plan", str(fixtures / "valid-closeout-plan.md"), "--summary", str(fixtures / "valid-closeout-summary.yaml")], 0),
        ([PY, str(ROOT / "skills" / "wave-integration" / "scripts" / "validate_closeout.py"), "--plan", str(fixtures / "valid-closeout-plan.md"), "--summary", str(fixtures / "valid-closeout-summary-with-governance.yaml")], 0),
        ([PY, str(ROOT / "skills" / "wave-integration" / "scripts" / "validate_closeout.py"), "--plan", str(fixtures / "valid-closeout-plan.md"), "--summary", str(fixtures / "invalid-closeout-governance-shape.yaml")], 3),
        ([PY, str(ROOT / "skills" / "subagent-report-contract" / "scripts" / "validate_worker_report.py"), "--file", str(fixtures / "valid-worker-report.yaml")], 0),
        ([PY, str(ROOT / "skills" / "subagent-report-contract" / "scripts" / "validate_worker_report.py"), "--file", str(fixtures / "valid-worker-report-no-legacy-keys.yaml")], 0),
        ([PY, str(ROOT / "skills" / "subagent-report-contract" / "scripts" / "validate_worker_report.py"), "--file", str(fixtures / "invalid-worker-report-malformed-commands-run.yaml")], 3),
        ([PY, str(ROOT / "skills" / "subagent-report-contract" / "scripts" / "validate_worker_report.py"), "--file", str(fixtures / "valid-worker-report-reviewer-candidate.yaml")], 0),
        ([PY, str(ROOT / "skills" / "subagent-report-contract" / "scripts" / "validate_worker_report.py"), "--file", str(fixtures / "valid-worker-report-lesson-candidate.yaml")], 0),
        ([PY, str(ROOT / "skills" / "subagent-report-contract" / "scripts" / "validate_worker_report.py"), "--message-file", str(fixtures / "valid-worker-message.md")], 0),
        ([PY, str(ROOT / "skills" / "subagent-report-contract" / "scripts" / "validate_worker_report.py"), "--file", str(fixtures / "valid-ui-worker-report-with-probes.yaml")], 0),
        ([PY, str(ROOT / "skills" / "subagent-report-contract" / "scripts" / "validate_worker_report.py"), "--file", str(fixtures / "invalid-worker-report-missing-validation.yaml"), "--task-contract", str(fixtures / "task-contract-required-worker-validation.yaml")], 3),
        ([PY, str(ROOT / "skills" / "subagent-report-contract" / "scripts" / "validate_worker_report.py"), "--file", str(fixtures / "invalid-worker-report-done-with-failed-required-validation.yaml")], 3),
        ([PY, str(ROOT / "skills" / "subagent-report-contract" / "scripts" / "validate_worker_report.py"), "--file", str(fixtures / "invalid-worker-report-intended-home.yaml")], 3),
        ([PY, str(ROOT / "skills" / "subagent-report-contract" / "scripts" / "validate_worker_report.py"), "--file", str(fixtures / "invalid-worker-report-lesson-target.yaml")], 3),
        ([PY, str(ROOT / "skills" / "subagent-report-contract" / "scripts" / "validate_worker_report.py"), "--file", str(fixtures / "invalid-worker-report-migration-category.yaml")], 3),
    ]
    ok = True
    for cmd, expected in checks:
        ok &= run(cmd, expected)
    ok &= run_bootstrap_smoke()
    ok &= run_adr_supersession_smoke()
    ok &= run_latent_risk_snippet_smoke()
    ok &= run_clean_split_prose_smoke()
    ok &= run_design_routing_smoke()
    ok &= run_claude_default_agent_smoke()
    return 0 if ok else 3


if __name__ == "__main__":
    raise SystemExit(main())
