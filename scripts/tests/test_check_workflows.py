"""Tests für scripts/check-workflows.py (WS-12 T3; A-5, A-6, AK-2).

Geprüft wird: wiederverwendbare Workflows deklarieren `on: workflow_call`,
jede Action ist auf eine feste Version gepinnt (kein @main), keine Klartext-Geheimnisse.
"""
import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = Path(__file__).resolve().parents[1] / "check-workflows.py"
WORKFLOWS = ROOT / ".github" / "workflows"

SECURITY_OK = """\
on:
  workflow_call:
    inputs:
      scan-path:
        required: true
        type: string
jobs:
  a:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
"""


def load():
    spec = importlib.util.spec_from_file_location("check_workflows", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


class CheckWorkflowsTest(unittest.TestCase):
    def setUp(self):
        self.mod = load()
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, name, text):
        path = self.root / name
        path.write_text(text, encoding="utf-8")
        return path

    # Echte Dateien dieses Repos

    def test_security_workflow_is_reusable_with_documented_inputs(self):
        doc = self.mod.parse_yaml((WORKFLOWS / "security.yml").read_text(encoding="utf-8"))
        self.assertIn("workflow_call", doc["on"])
        inputs = doc["on"]["workflow_call"]["inputs"]
        self.assertTrue(inputs["scan-path"]["required"])
        self.assertEqual(inputs["trivy-severity"]["default"], "CRITICAL")

    def test_real_workflows_pass_all_checks(self):
        self.assertEqual(self.mod.check_directory(WORKFLOWS), [])

    def test_main_exits_zero_on_real_workflows(self):
        self.assertEqual(self.mod.main(["--dir", str(WORKFLOWS)]), 0)

    def test_workflow_checks_run_for_workflow_pull_requests(self):
        doc = self.mod.parse_yaml((WORKFLOWS / "workflow-checks.yml").read_text(encoding="utf-8"))
        self.assertIn(".github/workflows/**", doc["on"]["pull_request"]["paths"])
        commands = "\n".join(step.get("run", "") for step in doc["jobs"]["check"]["steps"])
        self.assertIn("python scripts/check-workflows.py", commands)
        self.assertIn("test_check_workflows.py", commands)

    # Synthetische Fälle

    def test_reusable_file_without_workflow_call_is_reported(self):
        self.write("security.yml", "on:\n  push:\n    branches: [main]\njobs: {}\n")
        problems = self.mod.check_directory(self.root)
        self.assertTrue(any("workflow_call" in p for p in problems), problems)

    def test_unpinned_actions_are_reported_and_pinned_ones_pass(self):
        self.write(
            "security.yml",
            SECURITY_OK
            + "      - uses: actions/setup-python@main\n"
            + "      - uses: actions/upload-artifact\n"
            + "      - uses: actions/download-artifact@v4\n"
            + "      - uses: owner/tool@" + "b" * 40 + "\n"
            + "      - uses: ./local-action\n",
        )
        problems = self.mod.check_directory(self.root)
        self.assertEqual(len(problems), 2, problems)
        self.assertTrue(any("actions/setup-python@main" in p for p in problems), problems)
        self.assertTrue(any("actions/upload-artifact" in p for p in problems), problems)

    def test_plaintext_token_in_value_is_reported(self):
        self.write(
            "security.yml",
            SECURITY_OK.replace(
                "      - uses: actions/checkout@v4\n",
                "      - uses: actions/checkout@v4\n"
                "        env:\n"
                "          TOKEN_VALUE: ghp_abcdefghijklmnopqrstuvwxyzABCDEFGHIJ\n",
            ),
        )
        problems = self.mod.check_directory(self.root)
        self.assertEqual(len(problems), 1, problems)
        self.assertIn("Klartext", problems[0])

    def test_literal_password_key_is_reported_but_secret_reference_is_not(self):
        self.write(
            "security.yml",
            SECURITY_OK.replace(
                "      - uses: actions/checkout@v4\n",
                "      - uses: actions/checkout@v4\n"
                "        with:\n"
                "          password: hunter2hunter2\n"
                "          token: ${{ secrets.GH_MULTI_REPO_TOKEN }}\n",
            ),
        )
        problems = self.mod.check_directory(self.root)
        self.assertEqual(len(problems), 1, problems)
        self.assertIn("password", problems[0])

    def test_main_exit_code_follows_findings(self):
        self.write("security.yml", SECURITY_OK)
        self.assertEqual(self.mod.main(["--dir", str(self.root)]), 0)
        self.write("security.yml", SECURITY_OK.replace("@v4", "@main"))
        self.assertEqual(self.mod.main(["--dir", str(self.root)]), 1)

    # WS-12 A-5: Umfang des Sicherheits-Workflows (security.yml)

    def security_jobs(self):
        doc = self.mod.parse_yaml((WORKFLOWS / "security.yml").read_text(encoding="utf-8"))
        return doc["jobs"]

    def steps_of(self, job):
        return self.security_jobs()[job]["steps"]

    def step_runs(self, job):
        return "\n".join(step["run"] for step in self.steps_of(job) if "run" in step)

    def step_with(self, job, uses_prefix):
        for step in self.steps_of(job):
            if str(step.get("uses", "")).startswith(uses_prefix):
                return step.get("with", {})
        self.fail(f"Job {job}: kein Schritt mit uses: {uses_prefix}")

    def test_security_workflow_has_all_required_jobs(self):
        self.assertTrue(
            {"gitleaks", "trivy", "semgrep", "sbom", "bandit", "osv-scanner"}
            <= set(self.security_jobs()),
            sorted(self.security_jobs()),
        )

    def test_semgrep_runs_java_typescript_python_and_default_rulesets(self):
        runs = self.step_runs("semgrep")
        for config in ("p/java", "p/typescript", "p/python", "p/default"):
            self.assertIn(f"--config {config}", runs)

    def test_semgrep_keeps_error_threshold(self):
        runs = self.step_runs("semgrep")
        self.assertIn("--severity ERROR", runs)
        self.assertIn("--error", runs)

    def test_trivy_keeps_critical_threshold_with_fix(self):
        self.assertEqual(
            self.security_jobs()["trivy"]["steps"][-1]["with"]["severity"],
            "${{ inputs.trivy-severity }}",
        )
        with_ = self.step_with("trivy", "aquasecurity/trivy-action@")
        self.assertIs(with_.get("ignore-unfixed"), True)
        self.assertEqual(str(with_.get("exit-code")), "1")

    def test_bandit_scans_scan_path_and_fails_on_high_severity(self):
        runs = self.step_runs("bandit")
        self.assertIn("bandit -r", runs)
        self.assertIn("-lll", runs)

    def test_bandit_uploads_report_as_artifact(self):
        uploads = [s for s in self.steps_of("bandit") if str(s.get("uses", "")).startswith("actions/upload-artifact@")]
        self.assertEqual(len(uploads), 1, "bandit-Job braucht genau einen Artefakt-Upload")

    def test_osv_scanner_uses_action_and_fails_on_findings(self):
        with_ = self.step_with("osv-scanner", "google/osv-scanner-action/")
        self.assertEqual(str(with_.get("fail-on-vuln")).lower(), "true")

    # WS-21 T6, WS-22 T4: Ereignisse, die die Workflows senden

    def test_real_workflows_send_required_events(self):
        for name, events in self.mod.REQUIRED_EVENTS.items():
            doc = self.mod.parse_yaml((WORKFLOWS / name).read_text(encoding="utf-8"))
            self.assertEqual(self.mod.event_problems(doc, name, events), [], name)

    def test_deploy_commit_from_requires_full_lowercase_sha(self):
        text = (WORKFLOWS / "deploy.yml").read_text(encoding="utf-8")
        self.assertIn("Vollständige 40-stellige SHA-1 in Kleinbuchstaben", text)
        self.assertIn('if [[ ! "$COMMIT_FROM" =~ ^[0-9a-f]{40}$ ]]; then', text)

    def test_prod_gate3_uses_spec_lab_reference_separate_from_semver(self):
        workflow = self.mod.parse_yaml((WORKFLOWS / "deploy.yml").read_text(encoding="utf-8"))
        inputs = workflow["on"]["workflow_call"]["inputs"]
        self.assertEqual(inputs["gate3-ref"]["default"], "")
        gate_step = next(step for step in workflow["jobs"]["deploy"]["steps"]
                         if step.get("name") == "Gate 3 - Freigabe in SpecLab (nur prod)")
        self.assertEqual(gate_step["env"]["GATE3_REF"], "${{ inputs.gate3-ref }}")
        self.assertIn("/releases/${encoded_ref}/gates/3", gate_step["run"])
        self.assertNotIn("/releases/${VERSION}/gates/3", gate_step["run"])
        self.assertIn(".version // empty", gate_step["run"])
        self.assertIn(".gate // empty", gate_step["run"])

    def test_prod_requires_pinned_foundry_attestations_before_release_steps(self):
        workflow = self.mod.parse_yaml((WORKFLOWS / "deploy.yml").read_text(encoding="utf-8"))
        inputs = workflow["on"]["workflow_call"]["inputs"]
        self.assertFalse(inputs["artifact-digest"]["required"])
        self.assertEqual(inputs["artifact-digest"]["default"], "")
        self.assertEqual(workflow["permissions"]["attestations"], "read")

        steps = workflow["jobs"]["deploy"]["steps"]
        build = next(step for step in steps if step.get("id") == "build")
        self.assertEqual(build["if"], "${{ inputs.artifact-digest == '' }}")
        artifact = next(step for step in steps if step.get("id") == "artifact")
        self.assertEqual(artifact["env"]["BUILT_DIGEST"], "${{ steps.build.outputs.digest }}")

        validate = next(step for step in steps if step.get("name") == "Image und Artefakt-Digest prüfen")
        self.assertIn('"$ENVIRONMENT" = "prod"', validate["run"])
        self.assertIn('sha256:[0-9a-f]{64}', validate["run"])

        verify = next(step for step in steps if step.get("name") == "Foundry-Provenance und SBOM verifizieren")
        self.assertEqual(verify["if"], "${{ inputs.artifact-digest != '' }}")
        for policy in (
            "--repo \"$SOURCE_REPOSITORY\"",
            "--signer-workflow Arnold1307/Foundry/.github/workflows/build-attest.yml",
            "--signer-digest 4daf377823b2491154482db8442fee47e1884b9b",
            '--source-ref "$SOURCE_REF"',
            '--source-digest "$SOURCE_DIGEST"',
            "--predicate-type https://slsa.dev/provenance/v1",
            "--predicate-type https://cyclonedx.org/bom",
        ):
            self.assertIn(policy, verify["run"])

        names = [step.get("name") for step in steps]
        self.assertLess(names.index("Image-Digest bestimmen"), names.index(verify["name"]))
        self.assertLess(names.index(verify["name"]), names.index("Signatur (cosign, Schlüssel aus Secret)"))
        self.assertLess(names.index(verify["name"]), names.index("Smoke-Test"))
        self.assertLess(names.index(verify["name"]), names.index("Deploy"))

    def test_missing_event_is_reported(self):
        self.write(
            "deploy.yml",
            "on:\n  workflow_call: {}\njobs:\n  a:\n    runs-on: ubuntu-latest\n    steps:\n"
            "      - name: senden\n"
            "        run: |\n"
            "          jq -n '{event_type: \"release.deployed\"}'\n",
        )
        problems = self.mod.check_file(self.root / "deploy.yml", self.mod.REQUIRED_REUSABLE)
        self.assertEqual(len(problems), 1, problems)
        self.assertIn("release.rolled_back", problems[0])

    def test_event_only_in_comment_is_not_counted(self):
        self.write(
            "test-stages.yml",
            "# event_type: \"test.completed\"\non:\n  workflow_call: {}\njobs: {}\n",
        )
        problems = self.mod.check_file(self.root / "test-stages.yml", ())
        self.assertEqual(len(problems), 1, problems)
        self.assertIn("test.completed", problems[0])


if __name__ == "__main__":
    unittest.main()
