#!/usr/bin/env python3
"""Analyze frozen natural financial records and explicit source-support probabilities.

No model calls, probability fitting, threshold selection, or label edits occur here.
The prior numerical Choice probability concerns a different event and is used only
as a historical ranking/replay proxy, never as a source-support proper score.
"""

import argparse
from collections import Counter, defaultdict
from decimal import Decimal, InvalidOperation
import hashlib
import json
import math
from pathlib import Path
import random

ROOT = Path(__file__).resolve().parents[1]
THRESHOLDS = tuple(Decimal(x) for x in ("0.5", "0.8", "0.9", "0.95"))
BINARY_LABELS = {"supported": 1, "unsupported": 0}
ALL_LABELS = set(BINARY_LABELS) | {"ambiguous", "unassessable"}
LABEL_BOUNDARY_QUESTION_IDS = {"finqa-test:576", "finqa-test:467", "finqa-test:991"}


def number(value):
    if value is None or isinstance(value, bool):
        return None
    try:
        result = Decimal(str(value))
    except (InvalidOperation, TypeError, ValueError):
        return None
    return result if result.is_finite() else None


def quantile(values, probability):
    values = sorted(values)
    if not values:
        return None
    position = (len(values) - 1) * probability
    lo = int(position)
    return values[lo] + (values[min(lo + 1, len(values) - 1)] - values[lo]) * (position - lo)


def auroc(pairs):
    """Tie-aware Mann--Whitney probability; larger scores predict support."""
    by_score = defaultdict(lambda: [0, 0])
    for score, truth in pairs:
        by_score[score][truth] += 1
    positives = sum(v[1] for v in by_score.values())
    negatives = sum(v[0] for v in by_score.values())
    if not positives or not negatives:
        return None
    negatives_below = 0
    credit = 0.0
    for score in sorted(by_score):
        negative, positive = by_score[score]
        credit += positive * (negatives_below + 0.5 * negative)
        negatives_below += negative
    return credit / (positives * negatives)


def probability_metrics(pairs):
    if not pairs:
        return {"n": 0, "brier": None, "auroc": None, "log_loss": None}
    brier = sum((p - y) ** 2 for p, y in pairs) / len(pairs)
    infinite = sum((p == 0 and y == 1) or (p == 1 and y == 0) for p, y in pairs)
    finite_loss = [-math.log(float(p if y else 1 - p)) for p, y in pairs
                   if (p if y else 1 - p) > 0]
    epsilon = 1e-6
    clipped_loss = [-math.log(max(epsilon, min(1 - epsilon, float(p if y else 1 - p)))) for p, y in pairs]
    return {"n": len(pairs), "supported": sum(y for _, y in pairs),
            "unsupported": sum(1 - y for _, y in pairs), "brier": float(brier),
            "auroc": auroc(pairs), "log_loss": None if infinite else sum(finite_loss) / len(pairs),
            "log_loss_status": "infinite" if infinite else "finite",
            "infinite_log_loss_records": infinite,
            "clipped_log_loss_sensitivity": {"epsilon": epsilon, "mean": sum(clipped_loss) / len(pairs)},
            "mean_probability": float(sum(p for p, _ in pairs) / len(pairs)),
            "observed_support_rate": sum(y for _, y in pairs) / len(pairs)}


def calibration_bins(pairs):
    rows = []
    for i in range(5):
        lo, hi = Decimal(i) / 5, Decimal(i + 1) / 5
        selected = [(p, y) for p, y in pairs if lo <= p and (p < hi or i == 4 and p <= hi)]
        rows.append({"lower_inclusive": str(lo), "upper": str(hi), "upper_inclusive": i == 4,
                     "records": len(selected),
                     "mean_probability": float(sum(p for p, _ in selected) / len(selected)) if selected else None,
                     "support_rate": sum(y for _, y in selected) / len(selected) if selected else None})
    ece = sum(r["records"] * abs(r["mean_probability"] - r["support_rate"]) for r in rows if r["records"]) / len(pairs) if pairs else None
    return {"definition": "Five fixed equal-width bins; descriptive and bin-dependent, with no fitting.",
            "ece": ece, "bins": rows}


def collect_rows(base_results, observations):
    originals = base_results["trace_rows"]
    keys = [(r["item_id"], r["repeat"]) for r in originals]
    if not originals or len(set(keys)) != len(keys):
        raise ValueError("Baseline trace rows must have unique nonempty item/draw slots")
    key_set = set(keys)
    indexed = {}
    for record in observations:
        key = record.get("item_id"), record.get("repeat")
        if key not in key_set or key in indexed:
            raise ValueError("Duplicate or foreign source-probability observation")
        if record.get("terminal_status") not in {"response", "transport_failure"}:
            raise ValueError("Only terminal source-probability observations are accepted")
        indexed[key] = record
    numerical = {r["item_id"]: r for r in base_results.get("jev_rows", [])}
    rows = []
    for old in originals:
        if old.get("cited_role_support") not in ALL_LABELS:
            raise ValueError("Every trace requires an explicit supported/unsupported/ambiguous/unassessable label")
        key = old["item_id"], old["repeat"]
        observed = indexed.get(key)
        status = "not_collected" if observed is None else observed["terminal_status"]
        p = None
        if status == "response":
            if observed.get("identity_status", "matched") != "matched":
                status = "identity_failure"
            else:
                p = number(observed.get("probability_decimal_string"))
                if p is None or not 0 <= p <= 1:
                    status, p = "invalid_probability", None
        old_probability = number(numerical.get(old["item_id"], {}).get("maximum_probability"))
        if old_probability is not None and not 0 <= old_probability <= 1:
            old_probability = None
        rows.append({"item_id": old["item_id"], "repeat": old["repeat"],
                     "record_id": (observed or {}).get("record_id"),
                     "report_group": old.get("report_group", old["item_id"]),
                     "source_probability_status": status,
                     "probability_decimal_string": str(p) if p is not None else None,
                     "source_probability": p,
                     "source_support_label": old["cited_role_support"],
                     "source_support_truth": BINARY_LABELS.get(old["cited_role_support"]),
                     "full_source_support": old.get("full_source_support"),
                     "executed_outcome": old["executed_outcome"],
                     "joint_key_match_and_cited_role": (old["executed_outcome"] == "matched" and old["cited_role_support"] == "supported") if old["cited_role_support"] in BINARY_LABELS else None,
                     "literal_unit_accepted": bool(old["lexical_unit_accepted"]),
                     "release_eligible": number(old.get("executed_answer")) is not None and old.get("unit_status") == "matches",
                     "unit_status": old.get("unit_status"),
                     "historical_numerical_choice_score": old_probability,
                     "trace_request_sha256": old.get("request_sha256"),
                     "trace_response_sha256": old.get("response_sha256"),
                     "verifier_request_sha256": (observed or {}).get("request_sha256"),
                     "verifier_response_sha256": (observed or {}).get("response_sha256")})
    return rows


def acceptance_summary(rows, accepted):
    chosen = [r for r, take in zip(rows, accepted) if take]
    binary = [r for r in chosen if r["source_support_truth"] is not None]
    bad = sum(r["source_support_truth"] == 0 for r in binary)
    joint_fail = sum(r["joint_key_match_and_cited_role"] is False for r in binary)
    rescued = [r for r in chosen if not r["literal_unit_accepted"]]
    return {"scheduled_records": len(rows), "accepted": len(chosen), "withheld": len(rows) - len(chosen),
            "coverage_full_denominator": len(chosen) / len(rows),
            "accepted_supported": sum(r["source_support_truth"] == 1 for r in chosen),
            "accepted_unsupported": bad,
            "accepted_unresolved": len(chosen) - len(binary),
            "unsupported_fraction_among_binary_accepted": bad / len(binary) if binary else None,
            "accepted_joint_key_match_and_role": sum(r["joint_key_match_and_cited_role"] is True for r in chosen),
            "accepted_joint_failures_on_binary_labels": joint_fail,
            "joint_failure_fraction_among_binary_accepted": joint_fail / len(binary) if binary else None,
            "rejected_supported": sum(not take and r["source_support_truth"] == 1 for r, take in zip(rows, accepted)),
            "rejected_joint_key_match_and_role": sum(not take and r["joint_key_match_and_cited_role"] is True for r, take in zip(rows, accepted)),
            "newly_accepted_over_literal_rule": len(rescued),
            "newly_accepted_supported": sum(r["source_support_truth"] == 1 for r in rescued),
            "newly_accepted_unsupported": sum(r["source_support_truth"] == 0 for r in rescued),
            "newly_accepted_unresolved": sum(r["source_support_truth"] is None for r in rescued),
            "newly_accepted_joint_key_match_and_role": sum(r["joint_key_match_and_cited_role"] is True for r in rescued),
            "literal_accepted_now_withheld": sum(r["literal_unit_accepted"] and not take for r, take in zip(rows, accepted))}


def policy(rows, threshold, score="source_probability", rescue=False):
    return acceptance_summary(rows, [
        (r["literal_unit_accepted"] if rescue else False) or
        (r["release_eligible"] and r[score] is not None and r[score] >= threshold)
        for r in rows])


def score_curve(rows, score="source_probability"):
    """Only whole tied-score blocks; no arbitrary ordering within ties."""
    thresholds = sorted({r[score] for r in rows if r[score] is not None and r["release_eligible"]}, reverse=True)
    return [{"threshold_inclusive": None, **acceptance_summary(rows, [False] * len(rows))}] + [
        {"threshold_inclusive": str(t), **policy(rows, t, score=score)} for t in thresholds]


def bootstrap_probabilities(rows, replicates, seed=1729, cluster_field="item_id"):
    available = [r for r in rows if r["source_probability"] is not None and r["source_support_truth"] is not None]
    grouped = defaultdict(list)
    for row in available:
        grouped[row[cluster_field]].append((row["source_probability"], row["source_support_truth"]))
    keys = sorted(grouped)
    if not keys or replicates <= 0:
        return {"status": "not_computed", "clusters": len(keys), "replicates": replicates}
    rng = random.Random(seed)
    metrics = {"brier": [], "auroc": []}
    for _ in range(replicates):
        pairs = [pair for _ in keys for pair in grouped[rng.choice(keys)]]
        metrics["brier"].append(float(sum((p - y) ** 2 for p, y in pairs) / len(pairs)))
        auc = auroc(pairs)
        if auc is not None:
            metrics["auroc"].append(auc)
    return {"status": "descriptive_percentile_intervals", "cluster_field": cluster_field,
            "clusters": len(keys), "replicates": replicates, "seed": seed,
            "interval_probability": 0.95,
            "warning": "Conditional on retained assistant labels and scored records; no label-certainty or deployment guarantee.",
            **{name: {"lower": quantile(values, 0.025), "upper": quantile(values, 0.975),
                      "defined_replicates": len(values)} for name, values in metrics.items()}}


def label_boundary_sensitivity(rows):
    """Exclude the three whole questions identified before any verifier calls."""
    retained = [r for r in rows if r["item_id"] not in LABEL_BOUNDARY_QUESTION_IDS]
    clear = [r for r in retained if r["source_support_truth"] is not None]
    pairs = [(r["source_probability"], r["source_support_truth"]) for r in clear if r["source_probability"] is not None]
    return {"excluded_question_ids": sorted(LABEL_BOUNDARY_QUESTION_IDS),
            "reason": "Before collection, source review identified task-completeness versus strict-binding boundary labels on these three whole questions. No original label is changed.",
            "excluded_records": len(rows) - len(retained), "retained_scheduled_records": len(retained),
            "retained_binary_labels": len(clear), "retained_supported": sum(r["source_support_truth"] == 1 for r in clear),
            "retained_unsupported": sum(r["source_support_truth"] == 0 for r in clear),
            "source_probability": probability_metrics(pairs),
            "literal_unit_rule": acceptance_summary(retained, [r["literal_unit_accepted"] for r in retained]) if retained else None,
            "fixed_threshold_policies": [{"threshold_inclusive": str(t), "jev_source_gate": policy(retained, t),
                                          "literal_or_jev_rescue": policy(retained, t, rescue=True)} for t in THRESHOLDS] if retained else []}


def accounting(observations):
    cost = Decimal(0)
    known = True
    latencies = []
    models = Counter()
    token_sums = Counter()
    token_fields_present = Counter()
    failed_attempts = sum(len(r.get("prior_failures", [])) for r in observations)
    if failed_attempts:
        known = False
    for r in observations:
        if r.get("model"):
            models[r["model"]] += 1
        usage = r.get("usage_decimal_strings") or r.get("usage") or {}
        for token_field in ("input_tokens", "output_tokens", "prompt_tokens", "completion_tokens", "total_tokens"):
            token_value = number(usage.get(token_field))
            if token_value is not None and token_value >= 0:
                token_sums[token_field] += token_value
                token_fields_present[token_field] += 1
        item_cost = number(usage.get("cost"))
        if item_cost is None:
            known = False
        else:
            cost += item_cost
        latency = number(r.get("elapsed_request_seconds"))
        if latency is not None:
            latencies.append(float(latency))
    return {"terminal_requests": len(observations), "models": dict(models),
            "known_cost_sum_usd": str(cost), "cost_complete": known,
            "total_attempts": sum(r.get("attempt", 1) for r in observations),
            "failed_attempts_with_unknown_billing": failed_attempts,
            "usage_token_sums": {k: str(v) for k, v in token_sums.items()},
            "usage_token_fields_present": dict(token_fields_present),
            "total_cost_usd_if_complete": str(cost) if known else None,
            "latency_seconds": {"records": len(latencies), "median": quantile(latencies, 0.5),
                                "p95": quantile(latencies, 0.95), "maximum": max(latencies) if latencies else None,
                                "sum_request_latencies_not_wall_time": sum(latencies)}}


def validate_manifest(base_results, manifest, observations=None):
    expected = {(r["item_id"], r["repeat"]): r for r in base_results["trace_rows"]}
    entries = [r for r in manifest["items"] if r["phase"] == "evaluation"]
    actual = {(r["item_id"], r["repeat"]): r for r in entries}
    if len(entries) != len(actual) or set(actual) != set(expected):
        raise ValueError("Manifest must bind every original evaluation trace exactly once")
    for key, item in actual.items():
        old = expected[key]
        for stem in ("request", "response"):
            if item.get(f"original_trace_{stem}_sha256") != old.get(f"{stem}_sha256") or not old.get(f"{stem}_sha256"):
                raise ValueError("Manifest original trace hashes do not match the label-bound baseline")
    for observation in observations or []:
        item = actual[(observation["item_id"], observation["repeat"])]
        if item.get("id") is not None and observation.get("record_id") != item["id"]:
            raise ValueError("Observation record identity does not match its manifest input")
    if set(manifest["sensitivity_exclude_question_ids"]) != LABEL_BOUNDARY_QUESTION_IDS:
        raise ValueError("The manifest sensitivity questions differ from the saved analysis contract")
    return {"status": "matched", "bound_evaluation_records": len(entries),
            "bound_questions": len({key[0] for key in expected}),
            "input_note": manifest.get("input_note"), "target": manifest.get("target")}


def analyze(base_results, observations, bootstrap_replicates=2000, manifest=None):
    rows = collect_rows(base_results, observations)
    pairs = [(r["source_probability"], r["source_support_truth"]) for r in rows
             if r["source_probability"] is not None and r["source_support_truth"] is not None]
    clear = [r for r in rows if r["source_support_truth"] is not None]
    partial = any(r["source_probability_status"] == "not_collected" for r in rows)
    baseline = acceptance_summary(rows, [r["literal_unit_accepted"] for r in rows])
    supported = sum(r["source_support_truth"] == 1 for r in clear)
    prevalence = Decimal(supported) / len(clear) if clear else None
    fixed = [{"threshold_inclusive": str(t), "jev_source_gate": policy(rows, t),
              "literal_or_jev_rescue": policy(rows, t, rescue=True)} for t in THRESHOLDS]
    old_pairs = [(r["historical_numerical_choice_score"], r["source_support_truth"]) for r in rows
                 if r["historical_numerical_choice_score"] is not None and r["source_support_truth"] is not None]
    # Comparable-row ranking avoids interpreting score availability as prediction quality.
    common_rows = [r for r in rows if r["source_probability"] is not None and r["historical_numerical_choice_score"] is not None and r["source_support_truth"] is not None]
    result = {
        "status": "partial_collection_provisional" if partial else "complete_terminal_collection",
        "event": "Task-aware cited-role support: cited values and financial roles are adequate for the requested financial quantity, separately from arithmetic execution.",
        "design": {"no_fitting": True, "fixed_thresholds": [str(t) for t in THRESHOLDS],
                   "trace_repeat_means": "Original generator draws; these are NOT repeated Jev verifier measurements.",
                   "annotation": "Retained unblinded assistant source reviews, not independent financial-expert certification.",
                   "label_contract_limitation": "Historical cited-role labels partly assess task-aware operand completeness, not only literal value/metric/period/unit binding. They are not a perfect objective calibration target, and are not uniformly independent of calculation semantics.",
                   "release_eligibility": "Externally executed answer available AND output-unit check matches; numerical gold keys are never policy inputs.",
                   "joint_endpoint": "Executed answer matches the frozen benchmark key AND cited-role label is supported; not comprehensive financial validity.",
                   "calibration_scope": "Descriptive proper scores and fixed bins; no calibration model fitted.",
                   "curve_scope": "All attained whole-score-block operating points, not an optimized or selected deployment threshold."},
        "population": {"scheduled_records": len(rows), "questions": len({r["item_id"] for r in rows}),
                       "reports": len({r["report_group"] for r in rows}),
                       "source_label_counts": dict(Counter(r["source_support_label"] for r in rows)),
                       "primary_binary_labels": len(clear), "scored_binary_records": len(pairs),
                       "source_probability_status_counts": dict(Counter(r["source_probability_status"] for r in rows)),
                       "release_eligible": sum(r["release_eligible"] for r in rows),
                       "rule_rejected_eligible_supported": sum(not r["literal_unit_accepted"] and r["release_eligible"] and r["source_support_truth"] == 1 for r in rows),
                       "rule_rejected_eligible_joint_key_match_and_role": sum(not r["literal_unit_accepted"] and r["release_eligible"] and r["joint_key_match_and_cited_role"] is True for r in rows),
                       "joint_key_match_and_role_passes": sum(r["joint_key_match_and_cited_role"] is True for r in clear),
                       "joint_key_match_and_role_failures": sum(r["joint_key_match_and_cited_role"] is False for r in clear)},
        "primary_source_probability": probability_metrics(pairs),
        "fixed_probability_bins": calibration_bins(pairs),
        "pre_inference_label_boundary_sensitivity": label_boundary_sensitivity(rows),
        "descriptive_constant_references": {"always_supported_brier_on_scored_records": sum(1 - y for _, y in pairs) / len(pairs) if pairs else None,
            "full_binary_label_prevalence": str(prevalence) if prevalence is not None else None,
            "in_sample_prevalence_brier_on_scored_records": float(sum((prevalence - y) ** 2 for _, y in pairs) / len(pairs)) if pairs else None,
            "caution": "The prevalence constant uses evaluation labels and is only an in-sample descriptive reference, not a deployable fitted baseline."},
        "literal_unit_rule": baseline,
        "fixed_threshold_policies": fixed,
        "jev_source_tied_score_curve": score_curve(rows),
        "historical_numerical_choice_proxy": {"different_event_warning": "Original numeric-answer Choice maximum probability is not a source-support probability; proper scoring against source labels is intentionally omitted.",
            "ranking_rows": len(old_pairs), "source_support_auroc": auroc(old_pairs),
            "common_scored_rows": len(common_rows),
            "common_rows_old_score_auroc": auroc([(r["historical_numerical_choice_score"], r["source_support_truth"]) for r in common_rows]),
            "common_rows_source_probability_auroc": auroc([(r["source_probability"], r["source_support_truth"]) for r in common_rows]),
            "fixed_threshold_policies": [{"threshold_inclusive": str(t), **policy(rows, t, "historical_numerical_choice_score")} for t in THRESHOLDS]},
        "question_cluster_uncertainty": {"status": "not_computed_during_partial_collection"} if partial else bootstrap_probabilities(rows, bootstrap_replicates),
        "report_cluster_sensitivity": {"status": "not_computed_during_partial_collection"} if partial else bootstrap_probabilities(rows, bootstrap_replicates, cluster_field="report_group"),
        "collection_accounting": accounting(observations),
        "material_trace_binding": validate_manifest(base_results, manifest, observations) if manifest is not None else {"status": "manifest_not_provided"},
        "rows": [{k: (str(v) if isinstance(v, Decimal) else v) for k, v in row.items()} for row in rows],
    }
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline-results", type=Path, default=ROOT / "artifacts/reviewer-prospective-v1/results.json")
    parser.add_argument("--manifest", type=Path, help="Optional prepared manifest; verifies original trace hashes and sensitivity population")
    parser.add_argument("--observations", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--bootstrap-replicates", type=int, default=2000)
    args = parser.parse_args()
    result = analyze(json.loads(args.baseline_results.read_text()), json.loads(args.observations.read_text()), args.bootstrap_replicates,
                     manifest=json.loads(args.manifest.read_text()) if args.manifest else None)
    input_paths = [args.baseline_results, args.observations] + ([args.manifest] if args.manifest else [])
    result["input_sha256"] = {str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in input_paths}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False) + "\n")
    print(json.dumps({"status": result["status"], "population": result["population"], "primary_source_probability": result["primary_source_probability"]}, indent=2))


if __name__ == "__main__":
    main()
