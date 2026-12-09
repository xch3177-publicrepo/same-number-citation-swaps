"""Offline prospective recount: Python 3.10+ standard library only."""
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import analysis_core

def read(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))

def release_records(result):
    traces = {(row["item_id"], row["repeat"]): row for row in result["trace_rows"]}
    records = []
    for row in result["policy_rows"]:
        trace = traces[row["item_id"], row["repeat"]]
        before, after = row["primary_outcome"], row["outcome"]
        adopted = row["fallback_activated"] and after != "unavailable"
        transition = ("correction" if before == "mismatched" and after == "matched"
                      else "regression" if before == "matched" and after != "matched" else "other")
        records.append({"record_id": f"prospective:{row['item_id']}:{row['policy']}:{row['repeat']}",
            "question_id": row["item_id"], "policy_id": row["policy"],
            "condition": f"original_trace_repeat_{row['repeat']}",
            "primary_outcome": before, "released_outcome": after, "transition": transition,
            "consulted": row["fallback_activated"], "numerical_available": after != "unavailable",
            "cited_identity": trace["cited_role_support"] if adopted else "not_assessed",
            "full_source_support": trace["full_source_support"] if adopted else "not_assessed",
            "evaluation_use": "fresh_sample_fixed_design_offline_replay",
            "annotation_origin": "saved_reference_and_offline_assistant_review"})
    return records

def main():
    settings = read("reproduction-settings.json")
    result = analysis_core.analyze(read("materials.json"), read("observations.json"),
        read("semantic-reviews.json"), bootstrap_replicates=settings["bootstrap_replicates"],
        bootstrap_seed=settings["bootstrap_seed"])
    if result["status"] != "complete":
        raise ValueError("Portable final package requires every scheduled terminal slot")
    (ROOT / "results.json").write_text(json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf-8")
    (ROOT / "tables.md").write_text(analysis_core.markdown(result), encoding="utf-8")
    records = release_records(result)
    (ROOT / "release-records.jsonl").write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in records), encoding="utf-8")
    print(json.dumps({"status": result["status"], "independent_questions": result["independent_questions"],
        "retained_terminal_requests": result["retained_terminal_requests"],
        "policy_repeat_records": len(records),
        "results_sha256": hashlib.sha256((ROOT / "results.json").read_bytes()).hexdigest()}, indent=2))

if __name__ == "__main__":
    main()
