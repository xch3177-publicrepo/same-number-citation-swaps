# Source-verification reviewer inspection packet (v0.17)

**Status: local, unblinded evidence inspection; not independent human or financial-expert review.** Existing assistant labels, rationales and model outputs are deliberately visible. No new API calls, label changes or additional financial examples were generated for this packet. It is not a blinded annotation task and does not establish reviewer agreement. Creation does not publish or submit the packet.

## Read in this order

1. `common-prompt.md`: the exact UTF-8 Noul instruction shared by the included collections. The explicitly excluded arithmetic target is visible here.
2. `cases.md`: all 15 same-number contrasts across 14 questions, complete saved source text/tables, exact A/B trace/pointer states, inherited pre-inference assistant rationale, and every evaluation probability.
3. `paired-disagreements.md`: complete acceptance partition and exclusive natural-record decisions at inclusive 0.8, including the q218-removal sensitivity.
4. `evidence.json`: deduplicated complete frozen `model_input` objects and 112 per-call records: 54 swap calls, 56 contemporaneous column-rendering calls and two natural q218 calls. Each record links to an exact input hash. The two q218 states retain their original distinct justifications.
5. `paired-disagreements.json`: full 192-record group summaries and all exclusive records with inherited reasons. This is an exported offline recount, not another experiment.
6. `manifest.json`: relative source paths, source/output SHA-256 hashes and completed consistency checks.

The JSON is authoritative for exact states and decimal strings; Markdown only renders those values for inspection. `model_input` includes the full saved source evidence, question, requested unit, structured trace, executed value and citation lookups. Review labels, class annotations and probabilities are outside the original model input. Request hashes are reconstructed against frozen schedules and matched to saved response records. No HTTP headers, credentials, private environment files or raw network caches are copied.

## Units and repeated calls

The base swap run has 12 contrasts/12 questions and 42 calls; nine contrasts have two repeated calls per arm and three have one. The supplement adds three contrasts on three questions and 12 calls, with question 930 already present in the base run. Thus there are 15 contrasts on 14 questions, not 27 independent pair observations. Same-arm model inputs are verified identical. Column rendering uses seven contrasts on six questions and 56 calls (two arms, two representations, two technical repeats). Question 930 occurs in two contrasts with a shared financial source. These repeated calls do not enlarge the semantic sample size.

The explicit rendering adds only a selected `column_header` field next to each table citation. The source table and full header were already visible. The builder verifies that deleting those redundant fields restores the original state exactly. Original controls were recollected contemporaneously; older swap probabilities are displayed separately by run.

## Decision contract and known boundaries

- Preserve metric/entity, period, state, contextual sign/source unit and task-required quantity roles. Do not treat arithmetic, operand order, final rounding or output display-unit conversion as citation-role failures merely because the numerical result is wrong. The exact prompt includes this distinction.
- Keep harmless paraphrase and contextually equivalent facts separate from coincidental equal values. The assistant labels are inspectable hypotheses, not expert-certified truth.
- The underlying text is the saved FinQA transcription. This packet does not newly read or reconstruct original filing PDFs. Source filenames identify the existing source material but are not locally bundled PDFs.
- Question 785 has a malformed treasury-share token (`2014`) and a time-window ambiguity. Do not silently repair the token or claim an unambiguous wrong-metric negative.
- Questions 717 and 938 use common initial-investment assumptions, so their changed-index references remain unresolved boundaries.
- Question 218 involves a displayed negative tax benefit used as a positive magnitude in subtraction. Its two Jev-only passes share one sign interpretation; this packet does not certify a general sign rule.
- Equivalent purchase-set controls and opening/closing-balance identities retain their source-context rationale. Equality of two printed numbers alone is not proof of equivalence.
- The unit guard compares the emitted unit string with the requested one. It does not ensure that input operands were numerically converted to that scale.
- The original natural-record labels remain assistant assessments. FinQA key agreement and citation-role support are separate outcomes. The paired table does not identify what feature causally drove a probability.
- Format-check calls are excluded; every scheduled evaluation call in the three controlled runs is included. Natural records are included only for q218 states and the already computed full paired summaries/disagreements, not as a new representative review sample.

## Rebuild and verify

Within the source repository:

```sh
python3 scripts/build_source_review_packet.py
python3 scripts/build_source_review_packet.py --check
```

The builder uses an explicit source-file and field allowlist, verifies saved payload equality, request hashes, per-call probabilities, adjudication timing metadata, arm identity and the representation-only change, then writes deterministic JSON/Markdown outputs. `--check` recomputes expected output bytes without writing. The packet itself is portable for inspection without repository imports; rebuilding requires the source repository. No personal filesystem paths or contact details are included. The provenance includes hash references to original artifacts rather than claiming they are all bundled.
