#!/usr/bin/env python3
"""Reproduce the fixed prospective FinQA comparison without network or model calls."""

import argparse
from collections import Counter, defaultdict
from decimal import Decimal, InvalidOperation
import hashlib
import json
from pathlib import Path
import random
import sys

ROOT = Path(__file__).resolve().parent
import tool_trace

POLICIES = ("jev_only", "gate_stated", "gate_executed", "gate_executed_lexical_unit")
OUTCOMES = ("matched", "mismatched", "unavailable")
SUPPORT_LABELS = ("supported", "unsupported", "ambiguous", "unassessable")
THRESHOLD = Decimal("0.8")


def quantile(values, probability):
    """Linear order-statistic interpolation, matching the historical audit."""
    values = sorted(values)
    if not values:
        return None
    position = (len(values) - 1) * probability
    lower = int(position)
    return values[lower] + (values[min(lower + 1, len(values) - 1)] - values[lower]) * (position - lower)


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def write(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def number(value):
    if value is None or isinstance(value, bool):
        return None
    try:
        result = Decimal(str(value))
    except (InvalidOperation, ValueError, TypeError):
        return None
    return result if result.is_finite() else None


def outcome(value, gold):
    value = number(value)
    return "unavailable" if value is None else "matched" if value == number(gold) else "mismatched"


def report_group(item):
    parts = item["source_filename"].replace("\\", "/").split("/")
    if len(parts) < 3 or not all(parts[:2]):
        raise ValueError("Source filenames must identify company/year/page")
    return "/".join(parts[:2])


def validate_items(manifest):
    items = manifest["items"]
    if not items or len({item["id"] for item in items}) != len(items):
        raise ValueError("The manifest needs unique nonempty question IDs")
    for item in items:
        if (set(item["menu"]) != set("abcde") or item["expected_option"] not in item["menu"]
                or number(item["gold_answer"]) is None
                or any(number(value) is None for value in item["menu"].values())
                or len({number(value) for value in item["menu"].values()}) != 5
                or number(item["menu"][item["expected_option"]]) != number(item["gold_answer"])):
            raise ValueError("Invalid frozen menu/key mapping")
        if item.get("near_option") not in item["menu"] or item["near_option"] == item["expected_option"]:
            raise ValueError("The frozen near distractor must be a distinct incorrect option")
        report_group(item)
    return items


def index_records(items, records):
    allowed = {(item["id"], interface, repeat) for item in items
               for interface, repeat in (("jev", 0), ("trace", 0), ("trace", 1))}
    indexed = {}
    for record in records:
        key = record.get("item_id"), record.get("interface"), record.get("repeat")
        if key not in allowed or key in indexed:
            raise ValueError("Duplicate or unexpected response slot")
        if record.get("terminal_status") not in ("response", "transport_failure"):
            raise ValueError("Only retained terminal observations may enter the analysis")
        indexed[key] = record
    return indexed


def service_status(record):
    if record is None:
        return "not_collected"
    if record["terminal_status"] == "transport_failure":
        return "transport_failure"
    if record.get("identity_status") != "matched":
        return "identity_failure"
    return "response"


def jev_row(item, record):
    status = service_status(record)
    record = record or {}
    choice = record.get("choice") if status == "response" else None
    probabilities = record.get("probability_decimal_strings", {})
    parsed = {key: number(value) for key, value in probabilities.items()}
    valid = (status == "response" and choice in item["menu"] and set(parsed) == set("abcde")
             and all(value is not None and 0 <= value <= 1 for value in parsed.values()))
    answer = item["menu"][choice] if valid else None
    pmax = max(parsed.values()) if valid else None
    if status == "response" and not valid:
        status = "invalid_choice"
    near_gap = abs(number(item["menu"][item["near_option"]]) - number(item["gold_answer"]))
    relative_gap = near_gap / abs(number(item["gold_answer"])) if number(item["gold_answer"]) != 0 else None
    return {"item_id": item["id"], "source_filename": item["source_filename"], "report_group": report_group(item),
            "choice": choice, "expected_option": item["expected_option"], "near_option": item["near_option"],
            "near_value": item["menu"][item["near_option"]], "near_absolute_gap": str(near_gap),
            "near_relative_gap": str(relative_gap) if relative_gap is not None else None,
            "near_distractor_selected": valid and choice == item["near_option"],
            "answer": answer, "gold_answer": item["gold_answer"], "outcome": outcome(answer, item["gold_answer"]),
            "service_status": status, "maximum_probability": str(pmax) if pmax is not None else None,
            "gate_activated": pmax < THRESHOLD if pmax is not None else None,
            "probability_decimal_strings": probabilities,
            "request_sha256": record.get("request_sha256"), "response_sha256": record.get("response_sha256")}


def trace_row(item, record, repeat):
    status = service_status(record)
    record = record or {}
    content = (record.get("assistant_content") or "") if status == "response" else ""
    analysis = tool_trace.analyze_trace(
        content,
        item["source_evidence"], item["decimal_places"], item["unit"])
    stated, executed = analysis["model_numeric_answer"], analysis["executed_answer"]
    accepted = (executed is not None and analysis["source_alignment_status"] == "matched"
                and analysis["unit_check"]["status"] == "matches")
    stated_outcome, executed_outcome = outcome(stated, item["gold_answer"]), outcome(executed, item["gold_answer"])
    return {"item_id": item["id"], "repeat": repeat, "source_filename": item["source_filename"],
            "report_group": report_group(item), "gold_answer": item["gold_answer"], "service_status": status,
            "stated_answer": stated, "executed_answer": executed,
            "stated_outcome": stated_outcome, "executed_outcome": executed_outcome,
            "lexical_unit_accepted": accepted, "accepted_answer": executed if accepted else None,
            "accepted_outcome": outcome(executed if accepted else None, item["gold_answer"]),
            "format_status": analysis["format_status"], "schema_status": analysis["schema_status"],
            "execution_status": analysis["execution_status"],
            "source_alignment_status": analysis["source_alignment_status"], "unit_status": analysis["unit_check"]["status"],
            "jointly_numeric": stated is not None and executed is not None,
            "stated_only": stated is not None and executed is None,
            "executed_only": stated is None and executed is not None,
            "neither_numeric": stated is None and executed is None,
            "stated_executed_numerical_disagreement": stated is not None and executed is not None and number(stated) != number(executed),
            "execution_corrects": stated_outcome == "mismatched" and executed_outcome == "matched",
            "execution_regresses": stated_outcome == "matched" and executed_outcome == "mismatched",
            "execution_loses_correct_answer": stated_outcome == "matched" and executed_outcome == "unavailable",
            "analysis": analysis, "assistant_content": record.get("assistant_content"),
            "request_sha256": record.get("request_sha256"), "response_sha256": record.get("response_sha256")}


def apply_reviews(reviews, traces):
    indexed = {(row["item_id"], row["repeat"]): row for row in traces}
    seen = set()
    for review in [] if reviews is None else reviews.get("items", []):
        key = review.get("item_id"), review.get("repeat")
        if key not in indexed or key in seen:
            raise ValueError("Duplicate or foreign semantic review")
        seen.add(key)
        row = indexed[key]
        for field in ("full_source_support", "cited_role_support"):
            if review.get(field) not in SUPPORT_LABELS:
                raise ValueError("Review labels must explicitly distinguish supported, unsupported, ambiguous, and unassessable")
        if not isinstance(review.get("reason"), str) or not review["reason"].strip():
            raise ValueError("Every semantic review needs a reason")
        if any(field not in review or review[field] != row[field] for field in ("request_sha256", "response_sha256")):
            raise ValueError("Semantic review hashes do not match the retained trace")
        row.update(full_source_support=review["full_source_support"], cited_role_support=review["cited_role_support"], review_reason=review["reason"])
    for row in traces:
        row.setdefault("full_source_support", "not_assessed")
        row.setdefault("cited_role_support", "not_assessed")
        row.setdefault("review_reason", None)


def summarize(rows, field="outcome"):
    counts = Counter(row[field] for row in rows)
    n = len(rows)
    return {"scheduled_questions": n, **{name: counts[name] for name in OUTCOMES},
            "key_match_rate": counts["matched"] / n if n else None,
            "coverage": (n - counts["unavailable"]) / n if n else None}


def policy_row(primary, trace, policy):
    active = primary["gate_activated"] is True and policy != "jev_only"
    answer, reason = primary["answer"], None
    if primary["answer"] is None:
        reason = "primary_" + primary["service_status"]
    if active:
        field = {"gate_stated": "stated_answer", "gate_executed": "executed_answer",
                 "gate_executed_lexical_unit": "accepted_answer"}[policy]
        answer = trace[field]
        if answer is None:
            if trace["service_status"] != "response":
                reason = "fallback_" + trace["service_status"]
            elif policy == "gate_stated":
                reason = "stated_number_unavailable"
            elif trace["executed_answer"] is None:
                reason = "execution_unavailable"
            else:
                reason = "lexical_or_unit_rejected"
    return {"item_id": primary["item_id"], "repeat": trace["repeat"], "policy": policy,
            "report_group": primary["report_group"], "source_filename": primary["source_filename"],
            "answer": answer, "outcome": outcome(answer, primary["gold_answer"]),
            "primary_outcome": primary["outcome"], "primary_service_status": primary["service_status"],
            "maximum_probability": primary["maximum_probability"], "fallback_activated": active,
            "unavailable_reason": reason, "trace_service_status": trace["service_status"]}


def policy_summary(rows):
    return {**summarize(rows), "logical_primary_calls": len(rows),
            "logical_fallback_calls": sum(row["fallback_activated"] for row in rows),
            "corrections": sum(row["primary_outcome"] == "mismatched" and row["outcome"] == "matched" for row in rows),
            "regressions": sum(row["primary_outcome"] == "matched" and row["outcome"] == "mismatched" for row in rows),
            "correct_to_unavailable": sum(row["primary_outcome"] == "matched" and row["outcome"] == "unavailable" for row in rows),
            "unavailable_to_correct": sum(row["primary_outcome"] == "unavailable" and row["outcome"] == "matched" for row in rows),
            "net_key_matches": sum(int(row["outcome"] == "matched") - int(row["primary_outcome"] == "matched") for row in rows),
            "unavailable_reason_counts": dict(Counter(row["unavailable_reason"] for row in rows if row["outcome"] == "unavailable"))}


def paired_bootstrap(question_rows, group_field, replicates=20000, seed=50930):
    """Resample whole question/report clusters; keep both repeats paired within each question."""
    grouped = defaultdict(list)
    for row in question_rows:
        grouped[row[group_field]].append(row["executed_minus_primary_match"])
    groups = [(sum(values), len(values)) for _, values in sorted(grouped.items())]
    rng = random.Random(seed)
    samples = []
    for _ in range(replicates):
        numerator = denominator = 0
        for _ in groups:
            total, n = groups[rng.randrange(len(groups))]
            numerator += total
            denominator += n
        samples.append(numerator / denominator)
    estimate = sum(row["executed_minus_primary_match"] for row in question_rows) / len(question_rows)
    low, high = quantile(samples, 0.025), quantile(samples, 0.975)
    return {"cluster_unit": group_field, "clusters": len(groups), "questions": len(question_rows),
            "replicates": replicates, "seed": seed, "estimate": estimate,
            "percentile_95_interval": [low, high], "estimate_percentage_points": estimate * 100,
            "percentile_95_interval_percentage_points": [low * 100, high * 100],
            "estimand": "Question-weighted mean of the two executed-gate key-match indicators minus the shared primary indicator; unavailable is not a key match.",
            "limitation": "Sampling uncertainty for this eligible bank; no preregistration claim, significance gate, or proof of deployment improvement."}


def resource_summary(records, planned):
    costs = [number(record.get("usage_decimal_strings", {}).get("cost")) for record in records]
    if any(cost is not None and cost < 0 for cost in costs):
        raise ValueError("Negative reported usage cost")
    known = sum((cost for cost in costs if cost is not None), Decimal(0))
    failures = sum(len(record.get("prior_failures", [])) for record in records)
    response_records = [record for record in records if record["terminal_status"] == "response"]
    complete_billing = len(records) == planned and len(response_records) == planned and all(cost is not None for cost in costs) and not failures
    tokens = {}
    for field in ("input_tokens", "output_tokens", "prompt_tokens", "completion_tokens", "total_tokens"):
        vals = [number(record.get("usage_decimal_strings", {}).get(field)) for record in records]
        present = [value for value in vals if value is not None]
        if present:
            tokens[field] = {"total": str(sum(present, Decimal(0))), "fields_present": len(present)}
    intervals = [float(record["elapsed_request_seconds"]) for record in records if record.get("elapsed_request_seconds") is not None]
    return {"scheduled_calls": planned, "retained_slots": len(records), "not_collected": planned - len(records),
            "total_attempts": sum(record.get("attempt", 1) for record in records),
            "terminal_status_counts": dict(Counter(record["terminal_status"] for record in records)),
            "known_reported_cost_usd": str(known), "reported_cost_usd_if_complete": str(known) if complete_billing else None,
            "cost_fields_present": sum(cost is not None for cost in costs), "failed_attempts_with_unknown_billing": failures,
            "tokens": tokens, "timed_requests": len(intervals),
            "median_request_seconds": quantile(intervals, 0.5), "p90_request_seconds": quantile(intervals, 0.9),
            "summed_request_seconds": sum(intervals),
            "summed_analysis_seconds": sum(record.get("elapsed_analysis_seconds", 0) for record in records),
            "returned_model_provider_counts": dict(Counter(f"{record.get('model')} | {record.get('provider')}" for record in records)),
            "scope": "Saved response charges and historical request intervals; failed-attempt billing may be unknown. No deployment or architectural speed/cost claim."}


def analyze(manifest, records, reviews=None, bootstrap_replicates=20000, bootstrap_seed=50930):
    items = validate_items(manifest)
    indexed = index_records(items, records)
    primaries = [jev_row(item, indexed.get((item["id"], "jev", 0))) for item in items]
    traces = [trace_row(item, indexed.get((item["id"], "trace", repeat)), repeat) for item in items for repeat in (0, 1)]
    apply_reviews(reviews, traces)
    primary_index = {row["item_id"]: row for row in primaries}
    trace_index = {(row["item_id"], row["repeat"]): row for row in traces}
    policy_rows, policies = [], {}
    for policy in POLICIES:
        repeated, conditional_resources = {}, {}
        for repeat in (0, 1):
            selected = [policy_row(primary_index[item["id"]], trace_index[item["id"], repeat], policy) for item in items]
            policy_rows.extend(selected)
            repeated[str(repeat)] = policy_summary(selected)
            slots = [(row["item_id"], "jev", 0) for row in selected]
            slots += [(row["item_id"], "trace", repeat) for row in selected if row["fallback_activated"]]
            conditional_resources[str(repeat)] = resource_summary([indexed[key] for key in slots if key in indexed], len(slots))
        mean_fields = ("matched", "mismatched", "unavailable", "key_match_rate", "coverage", "corrections", "regressions",
                       "correct_to_unavailable", "unavailable_to_correct", "net_key_matches", "logical_primary_calls", "logical_fallback_calls")
        policies[policy] = {"by_trace_repeat": repeated,
                            "mean_over_repeats": {field: (repeated["0"][field] + repeated["1"][field]) / 2 for field in mean_fields},
                            "conditional_saved_bank_accounting": conditional_resources,
                            "independent_questions": len(items)}
    question_rows = []
    pr_index = {(row["item_id"], row["repeat"], row["policy"]): row for row in policy_rows}
    for item in items:
        primary = primary_index[item["id"]]
        executed = [pr_index[item["id"], repeat, "gate_executed"] for repeat in (0, 1)]
        question_rows.append({"item_id": item["id"], "source_filename": item["source_filename"], "report_group": report_group(item),
                              "primary_matched": int(primary["outcome"] == "matched"),
                              "executed_gate_mean_matched": sum(row["outcome"] == "matched" for row in executed) / 2,
                              "executed_minus_primary_match": sum(int(row["outcome"] == "matched") - int(primary["outcome"] == "matched") for row in executed) / 2,
                              "executed_gate_mean_available": sum(row["outcome"] != "unavailable" for row in executed) / 2})
    complete = len(indexed) == len(items) * 3
    bootstrap = {"status": "not_computed_during_partial_collection"}
    if complete:
        bootstrap = {"question_primary": paired_bootstrap(question_rows, "item_id", bootstrap_replicates, bootstrap_seed),
                     "report_cluster_sensitivity": paired_bootstrap(question_rows, "report_group", bootstrap_replicates, bootstrap_seed)}
    standalone = {}
    for repeat in (0, 1):
        rows = [row for row in traces if row["repeat"] == repeat]
        standalone[str(repeat)] = {"stated": summarize(rows, "stated_outcome"), "executed": summarize(rows, "executed_outcome"),
                                   "executed_lexical_unit": summarize(rows, "accepted_outcome"),
                                   "within_trace": {field: sum(row[field] for row in rows) for field in
                                       ("jointly_numeric", "stated_only", "executed_only", "neither_numeric", "stated_executed_numerical_disagreement", "execution_corrects", "execution_regresses", "execution_loses_correct_answer")},
                                   "stage_counts": {field: dict(Counter(row[field] for row in rows)) for field in
                                       ("service_status", "format_status", "schema_status", "execution_status", "source_alignment_status", "unit_status", "full_source_support", "cited_role_support")}}
    repeat_differences = {field: sum(trace_index[item["id"], 0][field] != trace_index[item["id"], 1][field] for item in items)
                          for field in ("stated_answer", "executed_answer", "source_alignment_status", "unit_status")}
    relative_gaps = [number(row["near_relative_gap"]) for row in primaries if row["near_relative_gap"] is not None]
    return {"status": "complete" if complete else "partial_collection_provisional", "independent_questions": len(items),
            "source_pages": len({item["source_filename"] for item in items}), "source_reports": len({report_group(item) for item in items}),
            "scheduled_requests": len(items) * 3, "retained_terminal_requests": len(records),
            "design": {"threshold": "0.8", "comparison": "strictly less than", "trace_repeats": 2,
                       "missing_primary": "unavailable in every policy; a missing probability is not an escalation trigger",
                       "mean_rule": "Average both trace outcomes within each source question; never choose the better repeat",
                       "lexical_unit_rule": "Execution is available, source_alignment_status is matched, and unit status is matches",
                       "primary_endpoint": "gate_executed minus jev_only, all-question key-match rate, averaged over two trace repeats"},
            "jev": summarize(primaries), "jev_service_status_counts": dict(Counter(row["service_status"] for row in primaries)),
            "near_distractor": {"selected_questions": sum(row["near_distractor_selected"] for row in primaries),
                                "all_questions": len(items), "choice_counts": dict(Counter(row["choice"] or "unavailable" for row in primaries)),
                                "expected_option_counts": dict(Counter(item["expected_option"] for item in items)),
                                "near_option_counts": dict(Counter(item["near_option"] for item in items)),
                                "minimum_relative_gap": str(min(relative_gaps)) if relative_gaps else None,
                                "maximum_relative_gap": str(max(relative_gaps)) if relative_gaps else None,
                                "definition": "The preassigned one_sided_near_numeric option; descriptive choice frequency, not a causal distance effect."},
            "policies": policies, "primary_uncertainty": bootstrap, "standalone_by_trace_repeat": standalone,
            "trace_repeat_differences": {"paired_questions": len(items), **repeat_differences,
                                         "note": "Unavailable states are retained; two repeats do not estimate future coverage guarantees."},
            "semantic_review": {"reviewed_traces": sum(row["full_source_support"] != "not_assessed" for row in traces),
                                "scheduled_traces": len(traces), "gate_input": False,
                                "reviewer_scope": "Offline assistant judgments, not expert certification or proof of internal reasoning."},
            "collection_accounting": resource_summary(records, len(items) * 3),
            "accounting_by_interface": {interface: resource_summary([record for record in records if record["interface"] == interface], len(items) * count)
                                         for interface, count in (("jev", 1), ("trace", 2))},
            "jev_rows": primaries, "trace_rows": traces, "policy_rows": policy_rows, "question_rows": question_rows}


def review_template(manifest, result):
    items = {item["id"]: item for item in manifest["items"]}
    rows = []
    for trace in result["trace_rows"]:
        item = items[trace["item_id"]]
        rows.append({key: trace[key] for key in ("item_id", "repeat", "request_sha256", "response_sha256")})
        rows[-1].update(original_question=item["original_question"], requested_unit=item["unit"],
                        gold_answer=item["gold_answer"], source_filename=item["source_filename"],
                        source_evidence=item["source_evidence"], assistant_content=trace["assistant_content"],
                        analysis=trace["analysis"], full_source_support="not_assessed", cited_role_support="not_assessed", reason="")
    return {"scope": "Inspect every trace. Full-source support asks whether the expressed derivation is justified anywhere in the supplied excerpt; cited-role support asks whether its actual pointers bind the requested metric, period and operand roles. Exact gold/pointer agreement is not required for a valid alternative derivation. This is an offline assistant audit, never a gate input.",
            "allowed_labels": list(SUPPORT_LABELS), "items": rows}


def markdown(result):
    n = result["independent_questions"]
    lines = ["# Prospective financial workflow validation", "", f"Status: {result['status']}. {n} independent question units; two trace draws per question, one shared Jev answer. Fixed strict threshold: pmax < 0.8.", "",
             "Missing/service-failed outputs remain in the denominator. Mean counts average the two repeats and are not an enlarged independent sample.", "",
             "| Policy | Repeat | Matches | Mismatches | Unavailable | Corrections | Regressions | Correct to unavailable | Fallback calls |",
             "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
    fields = ("matched", "mismatched", "unavailable", "corrections", "regressions", "correct_to_unavailable", "logical_fallback_calls")
    for policy, values in result["policies"].items():
        for label, row in [*values["by_trace_repeat"].items(), ("mean", values["mean_over_repeats"])]:
            lines.append(f"| {policy} | {label} | " + " | ".join(str(row[field]) for field in fields) + " |")
    lines += ["", "## Prespecified main paired endpoint", ""]
    for name, row in result["primary_uncertainty"].items():
        if isinstance(row, dict):
            lo, hi = row["percentile_95_interval_percentage_points"]
            lines.append(f"- {name}: {row['estimate_percentage_points']:.3f} percentage points; percentile 95% interval [{lo:.3f}, {hi:.3f}], {row['clusters']} clusters, {row['replicates']} resamples, seed {row['seed']}.")
        else:
            lines.append(f"- {row}")
    lines += ["", "## Same-trace execution and acceptance", "", "| Repeat | Output | Matches | Mismatches | Unavailable |", "| --- | --- | ---: | ---: | ---: |"]
    for repeat, values in result["standalone_by_trace_repeat"].items():
        for name in ("stated", "executed", "executed_lexical_unit"):
            lines.append(f"| {repeat} | {name} | " + " | ".join(str(values[name][field]) for field in OUTCOMES) + " |")
    usage = result["collection_accounting"]
    lines += ["", f"Known reported collection cost: USD {usage['known_reported_cost_usd']}; retained slots: {usage['retained_slots']}/{usage['scheduled_calls']}; transport attempts: {usage['total_attempts']}; failed-attempt billing unknown for {usage['failed_attempts_with_unknown_billing']} attempts.", "",
              "Policy cost readouts select saved calls separately for each trace repeat. Actual collection samples every fallback twice; these figures are not live deployment savings or matched architectural timing.", "",
              f"Semantic review: {result['semantic_review']['reviewed_traces']}/{result['semantic_review']['scheduled_traces']} traces reviewed. Semantic judgments never enter the fixed policies.", ""]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-dir", type=Path, default=ROOT / "runs/g1-prospective-v1")
    parser.add_argument("--manifest", type=Path)
    parser.add_argument("--review", type=Path)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    run_dir = args.run_dir.resolve()
    snapshot = read(run_dir / "run.json")
    manifest_path = args.manifest or ROOT / snapshot["source_manifest"]
    if digest(manifest_path) != snapshot["fingerprint"]["manifest_sha256"]:
        raise ValueError("Manifest differs from the frozen collection")
    if digest(tool_trace.__file__) != snapshot["fingerprint"]["trace_analyzer_sha256"]:
        raise ValueError("The historical trace analyzer changed after collection preparation")
    manifest = read(manifest_path)
    if len(manifest["items"]) != 96:
        raise ValueError("This fixed prospective study requires all 96 planned questions")
    response_path = run_dir / "responses.json"
    records = read(response_path) if response_path.exists() else []
    jobs = {job["id"]: job for job in snapshot["requests"]}
    for record in records:
        job = jobs.get(record.get("request_id"))
        if (job is None or record.get("request_sha256") != job["request_sha256"]
                or record.get("run_fingerprint") != snapshot["fingerprint"]
                or any(record.get(field) != job[field] for field in ("item_id", "interface", "repeat"))):
            raise ValueError("Response identity/provenance differs from the frozen scheduled request")
    reviews = read(args.review) if args.review else None
    result = analyze(manifest, records, reviews)
    result["provenance"] = {"manifest_sha256": digest(manifest_path), "run_snapshot_sha256": digest(run_dir / "run.json"),
                            "responses_sha256": digest(response_path) if response_path.exists() else None,
                            "script_sha256": digest(__file__), "trace_analyzer_sha256": digest(tool_trace.__file__),
                            "review_sha256": digest(args.review) if args.review else None}
    out = args.out or run_dir / "analysis"
    write(out / "summary.json", result)
    write(out / "trace-review-template.json", review_template(manifest, result))
    (out / "tables.md").write_text(markdown(result), encoding="utf-8")
    print(json.dumps({"status": result["status"], "questions": result["independent_questions"],
                      "terminal_requests": result["retained_terminal_requests"], "output": str(out),
                      "primary_uncertainty": result["primary_uncertainty"]}, indent=2))


if __name__ == "__main__":
    main()
