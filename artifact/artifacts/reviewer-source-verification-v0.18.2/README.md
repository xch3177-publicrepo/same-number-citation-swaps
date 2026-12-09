# Source-verification follow-up inspection packet (v0.18.2)

**Status: prepared, not externally reviewed.** This is an unblinded inspection packet for checking the existing 36-case follow-up. It is not a complete submission package and has not been uploaded or submitted.

## Start here

- [Cases with full local sources, A/B records, returned judgments, and scores](cases.md).
- [All-case decimal probabilities and repeats](all-case-probabilities.md).
- [Full-denominator threshold and exclusion sensitivities](sensitivity-tables.md).
- [Source-input boundary assessment](source-boundary-audit.md).
- [Exact common Noul instruction](common-instruction.md).

**Do not use this packet for blind relabeling.** Model outputs, returned labels, and the original X/Y-to-A/B mapping are visible. The existing single reviewer reported non-author human status and no prior access to model outputs or author labels; that declaration does not authenticate identity, expertise, or label correctness. Alias and personal metadata are omitted. The archived original answer form remains unchanged outside this packet.

## Contents and interpretation

`cases.json` preserves the 36 source cases from the original review packet. `case-records.json` gives each local question/source and the constructed A/B calculation records. `reviewer-labels.json` maps all 72 judgments and original rationales to A/B; rationale X/Y terms use the supplied mapping. A/B are citation arms, not a correctness guarantee. Both-unsupported cases are retained.

`model-input-index.json` indexes all 144 question x rendering x arm cells. Each linked file under `model-inputs/` contains the exact UTF-8 JSON state string used in both archived requests, including the full source, proposed record, executed release value, and citation locations. Only identical technical repeats are deduplicated. No cases or rendering/arm cells are deduplicated merely because their values resemble one another. The common instruction is extracted from the frozen configuration and verified against all 288 request payloads; no replacement prompt was written.

`probabilities.json` contains all 288 observed decimal readings plus all 144 two-call Decimal means. These are allowlisted scientific fields from the saved response records, not full HTTP envelopes. `analysis.json` contains continuous readouts, threshold counts, and every exclusion set. Technical repeats describe observed variation; they do not provide a population stability guarantee. Withholding a supported arm at threshold 0.8 does not necessarily mean the model assigned it probability below 0.5.

All 36 cases remain primary. The source-only assessment identified one explicit cross-case rationale (1185) and a broader header-quality set (1185, 2484, 2829, 3521). The latter is not four cross-case dependencies. The new identification of 2829 is post hoc; the prior 3521-only sensitivity remains historical. No sensitivity relabels a case or establishes a new independently reviewed gold standard.

`provenance.json` gives repository-relative source paths and checksums for reproducibility. Paths identify source artifacts; the source repository is not required to inspect this packet. In the copied boundary audit, source-file keys refer to that provenance: reviewer cases are packaged as `cases.json`; returned rationales appear under the same `/cases/<index>/rationale` pointers in `reviewer-labels.json`, with aliases omitted. The original archived answer hash refers to the unmodified original, not the redacted mapped file. `FINQA_LICENSE.txt` accompanies the included dataset excerpts; the pinned dataset revision is recorded in provenance.

## Validation and reproduction

From this packet directory, run `python3 verify_packet.py` using only the Python standard library. It verifies every listed file checksum, all 144 exact-state hashes, all 288 unique reading IDs, mapped labels, and Decimal means.

In the source repository, regenerate this packet offline with:

```
python3 research/g1-v0182-review-2026-09-30/build_inspection_packet.py
python3 research/g1-v0182-review-2026-09-30/build_inspection_packet.py --check
```

No credentials, environment settings, HTTP headers, private absolute paths, reviewer alias, or network calls are needed or included. No new inference or human adjudication is represented here.
