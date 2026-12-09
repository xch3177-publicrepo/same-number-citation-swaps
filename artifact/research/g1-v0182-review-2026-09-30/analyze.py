#!/usr/bin/env python3
"""Offline threshold, score, repeat, and label-scope supplement for v0.18.2.

The returned reviewer labels remain primary. Exclusions are sensitivity analyses,
not replacement adjudications. No inference, fitted threshold, or significance
test is performed. Only Python's standard library is required.
"""
import argparse
from collections import Counter
from decimal import Decimal
import hashlib
import json
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
BASE = ROOT / "research/g1-source-swap-v2"
RENDERINGS = ("original", "explicit_column")
CUTOFFS = ("0.5", "0.8", "0.9", "0.95")
STRATA = ("clear_negative", "equivalent_control", "both_unsupported", "inverted", "boundary")
D = Decimal


def read(path):
    return json.loads(path.read_text())


def stats(values):
    return {"n": len(values), "min": str(min(values)) if values else None,
            "median": str(median(values)) if values else None,
            "max": str(max(values)) if values else None}


def stratum(a, b):
    return {("supported", "unsupported"): "clear_negative",
            ("supported", "supported"): "equivalent_control",
            ("unsupported", "unsupported"): "both_unsupported",
            ("unsupported", "supported"): "inverted"}.get((a, b), "boundary")


def sensitivity_specs(cases, flags):
    disagreements = {c["question_id"] for c in cases if not c["author_reviewer_agree"]}
    saved = {int(f["item_id"].split(":")[1]) for f in flags["flags"]}
    headers = {1185, 2484, 3521, 2829}
    specs = [
        ("none", set(), "Full returned-review sample; primary readout unchanged."),
        ("explicit_cross_case_1185", {1185}, "Post hoc: known cross-case header inference in the returned review."),
        ("header_quality", headers, "Post hoc: source-only header-quality flags; these are not replacement labels."),
        ("q444", {444}, "Post hoc: alternative contextual-equivalence interpretation for issued/outstanding shares."),
        ("q3521", {3521}, "Previously saved headerless-table sensitivity; retained here for comparison."),
        ("q444_plus_3521", {444, 3521}, "Post hoc union of the disputed-role and headerless cases."),
        ("original_four_flags", saved, "Four source concerns saved before inference; no new flags or replacement labels."),
        ("all_eight_disagreements", disagreements, "Post hoc: all corrected-author/reviewer disagreements, not only favorable ones; agreement is not a gold standard."),
        ("disagreements_plus_444_3521", disagreements | {444, 3521}, "Post hoc union; original reviewer labels remain unchanged."),
        ("all_source_and_label_flags", headers | {444} | saved | disagreements, "Post hoc union of header quality, question 444, original four flags, and all author/reviewer disagreements."),
    ]
    known = {c["question_id"] for c in cases}
    assert len(disagreements) == 8 and len(saved) == 4
    assert all(excluded <= known for _, excluded, _ in specs)
    return specs


def threshold_counts(cases):
    out = {}
    for rendering in RENDERINGS:
        out[rendering] = {}
        for threshold in CUTOFFS:
            t = D(threshold)
            block = {}
            for name in STRATA:
                selected = [c for c in cases if c["reviewer_stratum"] == name]
                accepted = [(D(c["cells"][rendering]["A"]["mean"]) >= t,
                             D(c["cells"][rendering]["B"]["mean"]) >= t)
                            for c in selected]
                block[name] = {
                    "n": len(selected),
                    "A_accepted": sum(a for a, _ in accepted),
                    "A_withheld": sum(not a for a, _ in accepted),
                    "B_accepted": sum(b for _, b in accepted),
                    "B_withheld": sum(not b for _, b in accepted),
                    "A_accepted_B_withheld": sum(a and not b for a, b in accepted),
                    "A_withheld_B_accepted": sum(not a and b for a, b in accepted),
                    "both_accepted": sum(a and b for a, b in accepted),
                    "both_withheld": sum(not a and not b for a, b in accepted),
                }
            out[rendering][threshold] = block
    return out


def continuous_summary(cases):
    out = {}
    for rendering in RENDERINGS:
        labels = {}
        for label in ("supported", "unsupported", "ambiguous"):
            cells = [c["cells"][rendering][arm] for c in cases for arm in ("A", "B")
                     if c["reviewer_labels"][arm] == label]
            means = [D(cell["mean"]) for cell in cells]
            labels[label] = {
                **stats(means),
                "mean_score_bins": {
                    "below_0.5": sum(v < D("0.5") for v in means),
                    "at_least_0.5_below_0.8": sum(D("0.5") <= v < D("0.8") for v in means),
                    "at_least_0.8": sum(v >= D("0.8") for v in means)},
                "observed_repeat_ranges": stats([D(cell["repeat_range"]) for cell in cells]),
                "observed_repeats_straddle_0.8": sum(min(map(D, cell["probabilities"])) < D("0.8") <= max(map(D, cell["probabilities"])) for cell in cells),
            }
        strata = {}
        for name in STRATA:
            selected = [c for c in cases if c["reviewer_stratum"] == name]
            deltas = [D(c["A_minus_B"][rendering]) for c in selected]
            ranges = [(list(map(D, c["cells"][rendering]["A"]["probabilities"])),
                       list(map(D, c["cells"][rendering]["B"]["probabilities"]))) for c in selected]
            above = sum(min(a) > max(b) for a, b in ranges)
            below = sum(max(a) < min(b) for a, b in ranges)
            strata[name] = {"A_minus_B": stats(deltas),
                "mean_A_greater_than_B": sum(v > 0 for v in deltas),
                "mean_A_equal_to_B": sum(v == 0 for v in deltas),
                "mean_A_less_than_B": sum(v < 0 for v in deltas),
                "observed_all_A_calls_above_all_B_calls": above,
                "observed_all_A_calls_below_all_B_calls": below,
                "observed_call_ranges_overlap_or_touch": len(selected) - above - below}
        out[rendering] = {"by_arm_label": labels, "by_stratum": strata}
    out["paired_representation_changes"] = {}
    for name in STRATA:
        selected = [c for c in cases if c["reviewer_stratum"] == name]
        out["paired_representation_changes"][name] = {
            "A_explicit_minus_original": stats([D(c["explicit_minus_original"]["A"]) for c in selected]),
            "B_explicit_minus_original": stats([D(c["explicit_minus_original"]["B"]) for c in selected]),
            "separation_explicit_minus_original": stats([D(c["separation_explicit_minus_original"]) for c in selected])}
    return out


def build():
    paths = {
        "archived_analysis": BASE / "returned-review/analysis.json",
        "reviewer_answers": BASE / "returned-review/answers.json",
        "blinding_key": BASE / "reviewer-blinding-key.json",
        "raw_responses": ROOT / "runs/g1-source-swap-v2/evaluation/responses.json",
        "saved_semantic_flags": BASE / "pre-inference-semantic-flags.json",
    }
    archived, answers, key, responses, flags = [read(paths[n]) for n in paths]
    mappings = {x["case_id"]: x for x in key["mapping"]}
    labels, review_ids = {}, {}
    for answer in answers["cases"]:
        mapping = mappings[answer["case_id"]]
        labels[mapping["item_id"]] = {mapping["X"]: answer["X_cited_role_support"],
                                     mapping["Y"]: answer["Y_cited_role_support"]}
        review_ids[mapping["item_id"]] = answer["case_id"]
    raw = {r["record_id"]: r for r in responses}
    assert len(raw) == len(responses) == 288
    assert len(labels) == 36 and archived["review"]["status"] == "returned"
    seen, cases = set(), []
    for c in sorted(archived["contrasts"], key=lambda c: c["source_question_id"]):
        item = c["item_id"]
        assert labels[item] == {arm: c[f"reviewer_arm_{arm}"] for arm in ("A", "B")}
        cells = {}
        for rendering in RENDERINGS:
            cells[rendering] = {}
            for arm in ("A", "B"):
                cell = c["cells"][rendering][arm]
                reps = sorted(cell["repeats"], key=lambda r: r["repeat"])
                assert [r["repeat"] for r in reps] == [0, 1] and cell["complete"]
                probabilities = []
                for rep in reps:
                    record = raw[rep["record_id"]]
                    assert record["terminal_status"] == "response" and record["identity_status"] == "matched"
                    assert record["envelope_status"] == "valid"
                    assert record["probability_decimal_string"] == rep["probability"]
                    assert record["item_id"] == item and record["repeat"] == rep["repeat"]
                    assert rep["record_id"] not in seen
                    seen.add(rep["record_id"])
                    probabilities.append(record["probability_decimal_string"])
                values = list(map(D, probabilities))
                mean = sum(values) / D(2)
                repeat_range = max(values) - min(values)
                assert all(D(0) <= v <= D(1) for v in values)
                assert mean == D(cell["mean"]) and repeat_range == D(cell["repeat_range"])
                cells[rendering][arm] = {"record_ids": [r["record_id"] for r in reps],
                    "probabilities": probabilities, "mean": str(mean), "repeat_range": str(repeat_range)}
        separation = {r: D(cells[r]["A"]["mean"]) - D(cells[r]["B"]["mean"]) for r in RENDERINGS}
        changes = {a: D(cells["explicit_column"][a]["mean"]) - D(cells["original"][a]["mean"]) for a in ("A", "B")}
        current_stratum = stratum(labels[item]["A"], labels[item]["B"])
        assert current_stratum == c["reviewer_stratum"]
        corrected_author = {a: c[f"author_arm_{a}"] for a in ("A", "B")}
        author_agree = corrected_author == labels[item]
        assert author_agree == c["author_reviewer_agree"]
        cases.append({"question_id": c["source_question_id"], "item_id": item,
            "contrast_id": c["contrast_id"], "blind_review_case_id": review_ids[item],
            "source_page": c["source_filename"], "source_report": c["source_report"],
            "changed_coordinate": c["changed_coordinate"],
            "reviewer_labels": labels[item],
            "corrected_author_labels": corrected_author,
            "author_reviewer_agree": author_agree, "reviewer_stratum": current_stratum,
            "cells": cells, "A_minus_B": {r: str(v) for r, v in separation.items()},
            "explicit_minus_original": {a: str(v) for a, v in changes.items()},
            "separation_explicit_minus_original": str(separation["explicit_column"] - separation["original"])})
    assert len(cases) == 36 and seen == set(raw)
    sensitivities = {}
    for name, excluded, description in sensitivity_specs(cases, flags):
        selected = [c for c in cases if c["question_id"] not in excluded]
        sensitivities[name] = {"description": description, "excluded_question_ids": sorted(excluded),
            "retained_question_ids": [c["question_id"] for c in selected], "n": len(selected),
            "stratum_counts": dict(Counter(c["reviewer_stratum"] for c in selected)),
            "threshold_counts": threshold_counts(selected)}
    counts = sensitivities["none"]["threshold_counts"]
    # Independent recount must agree with every already-saved threshold count.
    translations = {"A_accepted": "A_mean_accepted", "B_accepted": "B_mean_accepted",
        "A_accepted_B_withheld": "A_accepted_and_B_withheld", "A_withheld_B_accepted": "A_withheld_and_B_accepted",
        "both_accepted": "both_accepted", "both_withheld": "both_withheld"}
    for rendering in RENDERINGS:
        for threshold in CUTOFFS:
            for name in STRATA:
                old = archived["outcomes_by_reviewer_stratum"][rendering][threshold][name]
                new = counts[rendering][threshold][name]
                assert old["contrasts"] == old["complete"] == new["n"]
                assert all(new[n] == old[o] for n, o in translations.items())
    row_specs = [("Negative: accept A, withhold B", "clear_negative", "A_accepted_B_withheld"),
        ("Negative: accept unsupported B", "clear_negative", "B_accepted"),
        ("Negative: withhold supported A", "clear_negative", "A_withheld"),
        ("Equivalent: withhold supported B", "equivalent_control", "B_withheld"),
        ("Equivalent: accept both", "equivalent_control", "both_accepted"),
        ("Both unsupported: withhold both", "both_unsupported", "both_withheld")]
    table5 = [{"readout": label, "denominator": counts["original"]["0.8"][s]["n"],
               **{r: counts[r]["0.8"][s][metric] for r in RENDERINGS}}
              for label, s, metric in row_specs]
    assert [(r["original"], r["explicit_column"], r["denominator"]) for r in table5] == [
        (8, 9, 15), (2, 0, 15), (5, 6, 15), (11, 10, 19), (5, 6, 19), (2, 2, 2)]
    return {"status": "offline_post_review_descriptive_supplement", "source_hashes": {
        str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest() for path in paths.values()},
        "verification": {"questions": 36, "raw_calls_crosschecked": len(seen), "decimal_means_crosschecked": 144,
            "reviewer_arm_labels_crosschecked": 72, "all_saved_threshold_counts_match": True},
        "interpretation": [
            "All 36 returned-review cases remain primary; no labels are changed and no calls added.",
            "Acceptance is inclusive at a prespecified threshold on each arm's two-call arithmetic mean.",
            "A supported arm below 0.8 is withheld by that policy; it is not necessarily assigned support probability below 0.5.",
            "Scores are model-reported probabilities; this constructed sample does not establish calibration or deployment prevalence.",
            "Two observed repeat values and their range have no population coverage or confidence guarantee.",
            "Exclusions are descriptive sensitivities. Post hoc sets do not replace full-sample results; author/reviewer agreement is not correctness certification.",
            "Header-quality flags are a bounded source audit, not proof that all other labels meet identical input conditions."],
        "cutoffs": list(CUTOFFS), "table5_reproduction": table5,
        "continuous_summary": continuous_summary(cases), "sensitivities": sensitivities, "cases": cases}


def case_markdown(result):
    lines = ["# All-case probability and repeat ledger", "",
        "All 36 returned-review cases are retained. Values are exact decimal strings from the archived calls; means use Decimal arithmetic. R0/R1 identify technical calls, not additional semantic samples. S = supported, U = unsupported, ? = ambiguous; labels are the returned reviewer's labels. O = original and E = explicit-column rendering. The separation is mean(A) minus mean(B).", "",
        "| Question | Blind case | Labels A/B | O A r0/r1 | O B r0/r1 | E A r0/r1 | E B r0/r1 | Means O A/B; E A/B | Separation O/E | E−O separation | Ranges O A/B; E A/B |",
        "|---|---|---|---|---|---|---|---|---|---|---|"]
    short = {"supported": "S", "unsupported": "U", "ambiguous": "?"}
    for c in result["cases"]:
        cells = [c["cells"][r][a] for r in RENDERINGS for a in ("A", "B")]
        probs = [" / ".join(cell["probabilities"]) for cell in cells]
        means = " / ".join(x["mean"] for x in cells[:2]) + "; " + " / ".join(x["mean"] for x in cells[2:])
        ranges = " / ".join(x["repeat_range"] for x in cells[:2]) + "; " + " / ".join(x["repeat_range"] for x in cells[2:])
        values = [str(c["question_id"]), c["blind_review_case_id"], "/".join(short[c["reviewer_labels"][a]] for a in ("A", "B")),
                  *probs, means, " / ".join(c["A_minus_B"][r] for r in RENDERINGS), c["separation_explicit_minus_original"], ranges]
        lines.append("| " + " | ".join(values) + " |")
    lines += ["", "The machine-readable `analysis.json` additionally includes source-page and report IDs, exact call IDs, corrected author labels, both per-arm mean changes, all threshold counts, and every exclusion set. No threshold or exclusion is selected by observed improvement.", ""]
    return "\n".join(lines)


def tables_markdown(result):
    lines = ["# Existing-data sensitivity and probability readouts", "",
        "This offline supplement adds no model calls and changes no labels. All 36 cases remain the primary sample. Every arrow below is original → explicit column. Call repeats are technical observations; ranges do not certify stability. Acceptance uses the inclusive threshold on the mean of two calls.", "",
        "## Reproduction of Table V at 0.8", "", "| Readout | Original | Explicit column |", "|---|---:|---:|"]
    for row in result["table5_reproduction"]:
        lines.append(f"| {row['readout']} | {row['original']}/{row['denominator']} | {row['explicit_column']}/{row['denominator']} |")
    lines += ["", "## All originally specified thresholds, full sample", "",
        "| Threshold | Negative separation /15 | Unsupported B accepted /15 | Supported A withheld /15 | Equivalent B withheld /19 | Equivalent both accepted /19 |",
        "|---|---:|---:|---:|---:|---:|"]
    for t in CUTOFFS:
        block = result["sensitivities"]["none"]["threshold_counts"]
        values = []
        for s, metric in [("clear_negative", "A_accepted_B_withheld"), ("clear_negative", "B_accepted"),
                          ("clear_negative", "A_withheld"), ("equivalent_control", "B_withheld"), ("equivalent_control", "both_accepted")]:
            values.append(" → ".join(str(block[r][t][s][metric]) for r in RENDERINGS))
        lines.append("| " + " | ".join([t, *values]) + " |")
    lines += ["", "## Label and source-scope sensitivities at 0.8", "",
        "The original four flags were recorded before inference; the 3521 headerless sensitivity was already saved. Other exclusion sets are post hoc. None supplies corrected labels or proves that the retained subset is a gold standard. The final union deliberately includes overlapping concerns once.", "",
        "| Set | Retained | Negative separation | Unsupported B accepted | Supported A withheld | Equivalent both accepted |",
        "|---|---:|---:|---:|---:|---:|"]
    for name, block in result["sensitivities"].items():
        vals = []
        for s, metric in [("clear_negative", "A_accepted_B_withheld"), ("clear_negative", "B_accepted"),
                          ("clear_negative", "A_withheld"), ("equivalent_control", "both_accepted")]:
            cells = [block["threshold_counts"][r]["0.8"][s] for r in RENDERINGS]
            vals.append(f"{cells[0][metric]}/{cells[0]['n']} → {cells[1][metric]}/{cells[1]['n']}")
        lines.append("| " + " | ".join([name, str(block["n"]), *vals]) + " |")
    for name, block in result["sensitivities"].items():
        lines += ["", f"- **{name}**: excluded {block['excluded_question_ids']}. {block['description']}"]
    lines += ["", "## Scores versus acceptance policy", "",
        "| Rendering | Returned arm label | Arms | Mean-score median | Below 0.5 | At least 0.5, below 0.8 | At least 0.8 | Two calls straddle 0.8 |",
        "|---|---|---:|---:|---:|---:|---:|---:|"]
    for r in RENDERINGS:
        for label in ("supported", "unsupported"):
            block = result["continuous_summary"][r]["by_arm_label"][label]
            bins = block["mean_score_bins"]
            lines.append(f"| {r} | {label} | {block['n']} | {block['median']} | {bins['below_0.5']} | {bins['at_least_0.5_below_0.8']} | {bins['at_least_0.8']} | {block['observed_repeats_straddle_0.8']} |")
    lines += ["", "At 0.8, 25 supported arms are withheld under the original rendering; 16 still have a mean score at least 0.5. Under explicit columns, these counts are 24 and 13. These are acceptance-policy coverage readouts, not evidence that every withheld arm is judged more likely unsupported. Descriptive score medians are not a calibration test.", "",
        "## Paired scores and observed repeat ordering", "",
        "| Rendering | Stratum | Pairs | A−B min / median / max | Mean A>B / = / < | All observed A calls above B / below B / overlapping |",
        "|---|---|---:|---|---|---|"]
    for r in RENDERINGS:
        for s in STRATA:
            b = result["continuous_summary"][r]["by_stratum"][s]
            st = b["A_minus_B"]
            if not st["n"]:
                continue
            vals = " / ".join(str(st[k]) for k in ("min", "median", "max"))
            order = " / ".join(str(b[k]) for k in ("mean_A_greater_than_B", "mean_A_equal_to_B", "mean_A_less_than_B"))
            observed = " / ".join(str(b[k]) for k in ("observed_all_A_calls_above_all_B_calls", "observed_all_A_calls_below_all_B_calls", "observed_call_ranges_overlap_or_touch"))
            lines.append(f"| {r} | {s} | {st['n']} | {vals} | {order} | {observed} |")
    lines += ["", "Ordering and score separation answer different questions: the negative-case mean ordering improves, while median separation does not. Two observed calls cannot establish population stability, a confidence interval, or absence of noise. Equivalent controls need both citations retained; a positive A−B difference is not their success criterion.", "",
        "## Reproduction", "", "```sh", "python3 research/g1-v0182-review-2026-09-30/analyze.py --check", "```", "",
        "The script independently maps returned X/Y labels, cross-checks all 288 raw response strings and 144 Decimal means, and reproduces all previously saved threshold counts and all six Table V rows. It writes only the three supplement outputs beside this script. Original analyses, labels, and raw responses are preserved.", ""]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = build()
    outputs = {"analysis.json": json.dumps(result, indent=2) + "\n",
               "all-case-probabilities.md": case_markdown(result),
               "sensitivity-tables.md": tables_markdown(result)}
    for name, text in outputs.items():
        path = OUT / name
        if args.check:
            if not path.exists() or path.read_text() != text:
                raise ValueError(f"Supplement is absent or stale: {path.relative_to(ROOT)}")
        else:
            path.write_text(text)
    print(json.dumps(result["verification"], indent=2))


if __name__ == "__main__":
    main()
