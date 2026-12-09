#!/usr/bin/env python3
"""Recount paired verifier/rule decisions from frozen records; no model calls.

This is a post hoc descriptive decomposition, not a new policy, label review,
target-intervention experiment, or independent financial adjudication.
"""

from collections import Counter
from decimal import Decimal
import hashlib
import importlib.util
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from scripts.natural_source_analysis import collect_rows

BASELINE_SCRIPT = ROOT / "research/g1-source-probability-2026-09-29/relaxed_baseline.py"
spec = importlib.util.spec_from_file_location("frozen_relaxed_baseline", BASELINE_SCRIPT)
baseline = importlib.util.module_from_spec(spec)
spec.loader.exec_module(baseline)
THRESHOLD = Decimal("0.8")
OUT = Path(__file__).with_name("paired-results.json")


def group_name(row):
    if row["jev_accept"]:
        return "both_accept" if row["rule_accept"] else "jev_only"
    return "rule_only" if row["rule_accept"] else "neither_accept"


def summarize(rows):
    labels = Counter(r["source_support_label"] for r in rows)
    outcomes = Counter(r["executed_outcome"] for r in rows)
    cells = Counter((r["source_support_label"], r["executed_outcome"]) for r in rows)
    return {
        "records": len(rows),
        "questions": len({r["item_id"] for r in rows}),
        "source_labels": dict(sorted(labels.items())),
        "numerical_outcomes": dict(sorted(outcomes.items())),
        "joint_passes": sum(r["joint_key_match_and_cited_role"] is True for r in rows),
        "source_by_numerical_outcome": [
            {"source_label": label, "numerical_outcome": outcome, "records": count}
            for (label, outcome), count in sorted(cells.items())
        ],
    }


def compare(rows):
    groups = {name: [r for r in rows if group_name(r) == name]
              for name in ("both_accept", "jev_only", "rule_only", "neither_accept")}
    assert sum(len(v) for v in groups.values()) == len(rows)
    jev = summarize([r for r in rows if r["jev_accept"]])
    rule = summarize([r for r in rows if r["rule_accept"]])
    return {
        "scheduled_records": len(rows),
        "questions": len({r["item_id"] for r in rows}),
        "jev": jev,
        "rule": rule,
        "jev_minus_rule": {
            "accepted_records": jev["records"] - rule["records"],
            "joint_passes": jev["joint_passes"] - rule["joint_passes"],
        },
        "groups": {name: summarize(items) for name, items in groups.items()},
        "exclusive_records": {name: items for name, items in groups.items()
                              if name in ("jev_only", "rule_only")},
    }


def main():
    base = json.loads(baseline.BASE.read_text())
    observations = json.loads(baseline.OBSERVATIONS.read_text())
    materials = {r["id"]: r for r in json.loads(baseline.MATERIALS.read_text())["items"]}
    historical = json.loads(BASELINE_SCRIPT.with_suffix(".json").read_text())
    historical_rows = {(r["item_id"], r["repeat"]): r for r in historical["rows"]}
    rows = collect_rows(base, observations)
    for row, old in zip(rows, base["trace_rows"]):
        key = row["item_id"], row["repeat"]
        assert key == (old["item_id"], old["repeat"])
        checked = baseline.relaxed_decision(old, materials[row["item_id"]]["source_evidence"])
        row["rule_accept"] = checked["accepted"]
        row["jev_accept"] = bool(row["release_eligible"]
                                 and row["source_probability"] is not None
                                 and row["source_probability"] >= THRESHOLD)
        assert checked["accepted"] == (row["release_eligible"] and checked["pointer_numeric_checks_pass"])
        assert checked["accepted"] == historical_rows[key]["relaxed_pointer_numeric_accepted"]
        assert row["probability_decimal_string"] == historical_rows[key]["probability_decimal_string"]
        row["source_probability"] = str(row["source_probability"])
        row["historical_numerical_choice_score"] = str(row["historical_numerical_choice_score"])
        row["retained_review_reason"] = old["review_reason"]
        row["executed_answer"] = old["executed_answer"]
        row["frozen_key"] = old["gold_answer"]
        row["parsed_trace"] = old["analysis"]["parsed_trace"]
        row["pointer_checks"] = checked["operand_checks"]
    full = compare(rows)
    dropped = [r for r in rows if r["item_id"] != "finqa-test:218"]
    removal = compare(dropped)
    supported_mismatch_rule_only = [r for r in rows if group_name(r) == "rule_only"
                                   and r["source_support_truth"] == 1
                                   and r["executed_outcome"] == "mismatched"]
    assert (full["jev"]["records"], full["jev"]["joint_passes"]) == (146, 142)
    assert (full["rule"]["records"], full["rule"]["joint_passes"]) == (154, 141)
    assert len(supported_mismatch_rule_only) == 7
    assert removal["jev_minus_rule"]["joint_passes"] == -1
    source_files = [baseline.BASE, baseline.MATERIALS, baseline.OBSERVATIONS,
                    BASELINE_SCRIPT, BASELINE_SCRIPT.with_suffix(".json"),
                    ROOT / "scripts/natural_source_analysis.py", Path(__file__)]
    result = {
        "status": "post_hoc_offline_paired_description",
        "threshold_inclusive": str(THRESHOLD),
        "common_guard": "Execution yields a finite number and emitted output unit matches requested unit; no key or source-support label enters either acceptance policy.",
        "guard_limitation": "The unit guard checks the emitted unit string, not whether the operand scale was converted correctly.",
        "full": full,
        "exclude_question_218": removal,
        "supported_numerical_mismatches_rejected_by_jev_only": {
            "records": len(supported_mismatch_rule_only),
            "questions": sorted({r["item_id"] for r in supported_mismatch_rule_only}),
            "record_keys": [{"item_id": r["item_id"], "repeat": r["repeat"]}
                            for r in supported_mismatch_rule_only],
        },
        "interpretation": [
            "The accepted supported-but-numerically-mismatched totals are 10 for the rule and 3 for Jev; their difference is the seven rule-only records with those two labels.",
            "This is consistent with an arithmetic/task-conclusion-related association, but neither arithmetic sensitivity nor causal contamination of the source-support target is identified by this table.",
            "No gold/key/retained label enters either policy. A verifier may use correlations in its visible trace; distinguishing which feature caused its response requires a controlled intervention or a justified conditional analysis.",
            "Jev's net +1 joint pass consists of two recovered q218 passes minus one withheld q583 repeat-1 pass. Rejecting bad records improves accepted quality but does not create additional joint passes.",
            "Removing q218 reverses the joint-pass difference to -1 while Jev still rejects more records. This demonstrates concentration of the observed positive count increment, not a counterfactual stronger-rule result.",
            "All support labels and numerical keys are inherited, not independently adjudicated here. No causal or population effect, calibration guarantee, new sample, or generalized method superiority is claimed.",
        ],
        "input_sha256": {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                         for p in source_files},
    }
    OUT.write_text(json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False) + "\n")
    print(json.dumps({"full": {k: full[k] for k in ("scheduled_records", "jev", "rule", "groups")},
                      "without_218": {k: removal[k] for k in ("scheduled_records", "jev", "rule", "jev_minus_rule")}}, indent=2))


if __name__ == "__main__":
    main()
