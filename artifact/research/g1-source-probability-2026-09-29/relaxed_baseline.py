#!/usr/bin/env python3
"""Post hoc exact-pointer numeric baseline; no model calls or parameter fitting.

Remove the old checker's exact-quote substring requirement. Every proposed
operand must instead match a complete signed numerical mention in its actual
resolved pointer text. Commas and accounting parentheses use the existing
frozen numeric parser. Do not search other locations, take absolute values,
perform unit conversion, inspect semantic labels, or use benchmark keys.
"""

from decimal import Decimal
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from jev_audit import tool_trace
from scripts.natural_source_analysis import THRESHOLDS, LABEL_BOUNDARY_QUESTION_IDS, acceptance_summary, collect_rows, probability_metrics

BASE = ROOT / "artifacts/reviewer-prospective-v1/results.json"
MATERIALS = ROOT / "artifacts/reviewer-prospective-v1/materials.json"
OBSERVATIONS = ROOT / "runs/g1-source-probability-v1/evaluation/responses.json"
MANIFEST = ROOT / "data/manifests/g1-source-probability-v1.json"


def operand_check(operand, evidence):
    result = {"source_pointer": operand.get("source_pointer"), "value": operand.get("value"),
              "pointer_resolves": False, "complete_signed_value_present": False}
    try:
        actual = tool_trace._source_string(evidence, operand.get("source_pointer"))
        result["pointer_resolves"] = True
        value = tool_trace._decimal(operand.get("value"))
    except (ValueError, TypeError):
        return result
    result["complete_signed_value_present"] = any(value == mention for _, _, mention in tool_trace._mentions(actual))
    return result


def relaxed_decision(old_record, evidence):
    parsed = old_record["analysis"]["parsed_trace"]
    operands = parsed.get("operands") if isinstance(parsed, dict) else None
    checks = [operand_check(x, evidence) for x in operands] if isinstance(operands, list) and all(isinstance(x, dict) for x in operands) else []
    accepted = (old_record["executed_answer"] is not None and old_record["unit_status"] == "matches"
                and len(checks) == 2 and all(x["complete_signed_value_present"] for x in checks))
    return {"accepted": accepted, "pointer_numeric_checks_pass": len(checks) == 2 and all(x["complete_signed_value_present"] for x in checks), "operand_checks": checks}


def summarize(rows, predicate):
    return acceptance_summary(rows, [predicate(r) for r in rows])


def comparison(rows, threshold):
    jev = lambda r: r["release_eligible"] and r["source_probability"] is not None and r["source_probability"] >= threshold
    relaxed = lambda r: r["relaxed_pointer_numeric_accepted"]
    groups = {
        "both_accept": [r for r in rows if jev(r) and relaxed(r)],
        "jev_only_accept": [r for r in rows if jev(r) and not relaxed(r)],
        "relaxed_only_accept": [r for r in rows if not jev(r) and relaxed(r)],
        "both_withhold": [r for r in rows if not jev(r) and not relaxed(r)],
    }
    return {"threshold_inclusive": str(threshold),
            "jev_source_gate": summarize(rows, jev),
            "literal_or_jev_rescue": summarize(rows, lambda r: r["literal_unit_accepted"] or jev(r)),
            "relaxed_or_jev_rescue": summarize(rows, lambda r: relaxed(r) or jev(r)),
            "paired_groups": {name: {"records": len(items),
                                     "supported": sum(r["source_support_truth"] == 1 for r in items),
                                     "unsupported": sum(r["source_support_truth"] == 0 for r in items),
                                     "unresolved": sum(r["source_support_truth"] is None for r in items),
                                     "joint_key_match_and_role": sum(r["joint_key_match_and_cited_role"] is True for r in items),
                                     "record_keys": [{"item_id": r["item_id"], "repeat": r["repeat"],
                                                      "probability": r["probability_decimal_string"]} for r in items]}
                              for name, items in groups.items() if name in {"jev_only_accept", "relaxed_only_accept"}}}


def self_test():
    evidence = {"text": "Revenue 1,200.50; tax benefit ($6.30); shares 10."}
    def accepted(value, quote="not a verbatim quote", pointer="/text"):
        return operand_check({"value": value, "source_pointer": pointer, "quote": quote}, evidence)["complete_signed_value_present"]
    assert accepted("1200.5")
    assert accepted("-6.3")
    assert not accepted("6.3")
    assert not accepted("1")
    assert accepted("10")
    assert not accepted("10", pointer="/missing")
    assert not accepted("not-a-number")
    old = {"analysis": {"parsed_trace": {"operands": [
        {"value": "1200.5", "source_pointer": "/text", "quote": "wrong quote"},
        {"value": "10", "source_pointer": "/text", "quote": "paraphrase"}]}},
           "executed_answer": "120.05", "unit_status": "matches"}
    assert relaxed_decision(old, evidence)["accepted"]
    old["unit_status"] = "differs"
    assert not relaxed_decision(old, evidence)["accepted"]
    old["unit_status"] = "matches"
    old["executed_answer"] = None
    assert not relaxed_decision(old, evidence)["accepted"]


def main():
    self_test()
    base = json.loads(BASE.read_text())
    materials = {r["id"]: r for r in json.loads(MATERIALS.read_text())["items"]}
    observations = json.loads(OBSERVATIONS.read_text())
    rows = collect_rows(base, observations)
    for row, old in zip(rows, base["trace_rows"]):
        if (row["item_id"], row["repeat"]) != (old["item_id"], old["repeat"]):
            raise ValueError("Record order changed")
        checked = relaxed_decision(old, materials[row["item_id"]]["source_evidence"])
        row["relaxed_pointer_numeric_accepted"] = checked["accepted"]
        row["pointer_numeric_checks_pass"] = checked["pointer_numeric_checks_pass"]
        row["relaxed_pointer_checks"] = checked["operand_checks"]
        row["retained_assistant_review_reason"] = old["review_reason"]
        if row["literal_unit_accepted"] and not checked["accepted"]:
            raise ValueError("Removing only exact-quote matching must not lose a former acceptance")
    sensitivity = [r for r in rows if r["item_id"] not in LABEL_BOUNDARY_QUESTION_IDS]
    result = {
        "status": "post_hoc_offline_fairness_reference",
        "timing": "Specified after examining Jev results; no result-selected parameters or new model calls.",
        "policy": "Available execution and matching output unit, plus every operand value found as a complete signed numerical mention inside its actual resolved source-pointer text. Generated quote is ignored.",
        "numeric_normalization": "Reuse tool_trace._decimal and _mentions: thousands separators removed, accounting parentheses preserved as a negative sign; no absolute-value repair, rescaling, unit conversion, or search outside the pointed string.",
        "limitations": "This is a deterministic numeric-binding reference, not semantic proof of financial metric/period/task-role support. It uses exact pointer text; Jev also sees contextual source text and table headers. Assistant labels are not expert-certified truth.",
        "scheduled_records": len(rows), "questions": len({r["item_id"] for r in rows}),
        "literal_rule": summarize(rows, lambda r: r["literal_unit_accepted"]),
        "relaxed_pointer_numeric_rule": summarize(rows, lambda r: r["relaxed_pointer_numeric_accepted"]),
        "fixed_threshold_comparisons": [comparison(rows, t) for t in THRESHOLDS],
        "hard_decision_probability_references": {
            "warning": "Post hoc deterministic 0/1 forecasts; Brier equals classification error on binary labels. Their wrong certain predictions have infinite log loss. They are not fitted or claimed calibrated models.",
            **{field: probability_metrics([(Decimal(int(r[field])), r["source_support_truth"]) for r in rows if r["source_support_truth"] is not None])
               for field in ("literal_unit_accepted", "pointer_numeric_checks_pass", "relaxed_pointer_numeric_accepted")}},
        "conditional_probability_readouts": {
            "warning": "Post hoc conditional subsets; tiny negative counts preclude a population superiority claim. These are descriptive source-label scores, not fitted subgroup models.",
            "groups": {field: {name: {"scheduled_records": sum(bool(r[field]) == flag for r in rows),
                                      "source_probability": probability_metrics([(r["source_probability"], r["source_support_truth"]) for r in rows if bool(r[field]) == flag and r["source_probability"] is not None and r["source_support_truth"] is not None])}
                               for name, flag in (("pass", True), ("fail", False))}
                       for field in ("pointer_numeric_checks_pass", "relaxed_pointer_numeric_accepted")}},
        "pre_inference_label_boundary_sensitivity": {
            "excluded_question_ids": sorted(LABEL_BOUNDARY_QUESTION_IDS),
            "scheduled_records": len(sensitivity),
            "relaxed_pointer_numeric_rule": summarize(sensitivity, lambda r: r["relaxed_pointer_numeric_accepted"]),
            "fixed_threshold_comparisons": [comparison(sensitivity, t) for t in THRESHOLDS]},
        "input_sha256": {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                         for p in (BASE, MATERIALS, OBSERVATIONS, MANIFEST, Path(tool_trace.__file__), Path(__file__))},
        "rows": [{k: str(v) if isinstance(v, Decimal) else v for k, v in r.items()} for r in rows],
    }
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False) + "\n")
    print(json.dumps({k: result[k] for k in ("status", "scheduled_records", "literal_rule", "relaxed_pointer_numeric_rule")}, indent=2))
    for row in result["fixed_threshold_comparisons"]:
        print(json.dumps({"threshold": row["threshold_inclusive"], "paired_groups": row["paired_groups"]}, indent=2))


if __name__ == "__main__":
    main()
