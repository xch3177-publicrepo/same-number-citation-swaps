#!/usr/bin/env python3
"""Verify bytes and reproduce saved paper results offline without editing this package."""
import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run(directory, script, *args):
    result = subprocess.run([sys.executable, "-B", script, *args], cwd=directory,
                            capture_output=True, text=True)
    if result.returncode:
        raise RuntimeError(result.stdout + result.stderr)


def scientific_result(path):
    result = read(path)
    # These identify the historical source bytes. Redacted exports have their
    # own byte identities in SHA256SUMS.json and provenance.json.
    result.pop("input_sha256", None)
    return result


def main():
    checks = read(ROOT / "SHA256SUMS.json")
    expected = {entry["path"] for entry in checks["files"]}
    actual = {str(p.relative_to(ROOT)) for p in ROOT.rglob("*") if p.is_file()
              and "__pycache__" not in p.parts}
    assert actual == expected | {"SHA256SUMS.json"}, "Unexpected or missing files"
    for entry in checks["files"]:
        data = (ROOT / entry["path"]).read_bytes()
        assert len(data) == entry["bytes"], entry["path"]
        assert hashlib.sha256(data).hexdigest() == entry["sha256"], entry["path"]
    run(ROOT / "artifacts/reviewer-prospective-v1", "verify.py")
    run(ROOT / "artifacts/reviewer-source-verification-v0.18.2", "verify_packet.py")
    older = ROOT / "artifacts/reviewer-source-verification-v0.17"
    for name, digest in read(older / "manifest.json")["output_files_sha256"].items():
        assert hashlib.sha256((older / name).read_bytes()).hexdigest() == digest

    # Run the unchanged historical analyzers in a throwaway copy so neither
    # the saved data nor the shipped expected results are rewritten.
    with tempfile.TemporaryDirectory(prefix="citation-swap-reproduction-") as temp:
        work = Path(temp) / "package"
        shutil.copytree(ROOT, work, ignore=shutil.ignore_patterns("__pycache__"))
        prospective = "artifacts/reviewer-prospective-v1"
        run(work / prospective, "reproduce.py")
        for name in ("results.json", "tables.md", "release-records.jsonl"):
            assert (work / prospective / name).read_bytes() == (ROOT / prospective / name).read_bytes(), name
        natural = "runs/g1-source-probability-v1/evaluation/results.json"
        run(work, "scripts/natural_source_analysis.py", "--baseline-results",
            prospective + "/results.json", "--observations",
            "runs/g1-source-probability-v1/evaluation/responses.json", "--manifest",
            "data/manifests/g1-source-probability-v1.json", "--output", natural)
        assert scientific_result(work / natural) == scientific_result(ROOT / natural), "Natural-record analysis differs"
        baseline = "research/g1-source-probability-2026-09-29/relaxed_baseline"
        run(work, baseline + ".py")
        assert scientific_result(work / (baseline + ".json")) == scientific_result(ROOT / (baseline + ".json")), "Relaxed rule differs"
        paired = "research/g1-review-gpt-v016-2026-09-30/paired-results.json"
        run(work, "research/g1-review-gpt-v016-2026-09-30/paired-analysis.py")
        assert scientific_result(work / paired) == scientific_result(ROOT / paired), "Paired decomposition differs"

    followup = read(ROOT / "artifacts/reviewer-source-verification-v0.18.2/analysis.json")
    analyzer = load("followup_analysis", ROOT / "research/g1-v0182-review-2026-09-30/analyze.py")
    assert analyzer.continuous_summary(followup["cases"]) == followup["continuous_summary"]
    for sensitivity in followup["sensitivities"].values():
        cases = [c for c in followup["cases"] if c["question_id"] not in sensitivity["excluded_question_ids"]]
        assert len(cases) == sensitivity["n"]
        assert analyzer.threshold_counts(cases) == sensitivity["threshold_counts"]
    print(json.dumps({"status": "verified", "files": len(actual),
        "prospective_questions": 96, "natural_traces": 192,
        "prospective_policy_rows": 768, "natural_verifier_readings": 192,
        "prior_swap_and_rendering_readings": 110,
        "followup_questions": 36, "followup_readings": 288,
        "unique_source_verifier_evaluation_readings": 590,
        "new_inference": False, "package_version": "1.0.0",
        "license_status": "author-approved component-specific licenses"}, indent=2))


if __name__ == "__main__":
    main()
