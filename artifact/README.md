# Same-Number Citation Swaps: CR8 experimental supplement

**Version 1.0.0. Release candidate with author-approved creator metadata and
component-specific licenses; not yet published.** This package contains existing observations supporting
the CR8 paper *Same-Number Citation Swaps: Stress-Testing Jev as a Financial
Evidence Judge*. It adds no model calls or labels. The accompanying paper is
identified by its SHA-256 digest in `provenance.json`; it is not bundled here.

## Offline verification

Use Python 3.10+ and its standard library, with no installation, credentials,
network access or source-repository checkout:

```sh
python3 -B verify_release.py
```

The verifier checks the complete file inventory and hashes, recomputes the
96-question prospective analysis including its saved bootstrap settings,
recomputes the 192-record natural source analysis and signed-number baseline,
and reproduces the paired decision decomposition. It also checks all 36-case
follow-up input/probability/label bindings and recomputes its continuous readouts
and all cutoff/exclusion summaries. Reproduction runs in a temporary copy and
leaves this archive unchanged. Hash equality identifies bytes; it is not proof
of financial correctness, calibration, reviewer expertise or future stability.

## Relation to the paper

| Paper result | Included material |
| --- | --- |
| Table 1; natural traces and source labels | `artifacts/reviewer-prospective-v1/` |
| Table 2; natural source probabilities and signed-number control | `runs/g1-source-probability-v1/evaluation/`, `data/manifests/g1-source-probability-v1.json`, `scripts/natural_source_analysis.py`, `research/g1-source-probability-2026-09-29/` |
| Paired Jev/rule decisions at 0.8 | `research/g1-review-gpt-v016-2026-09-30/` |
| Figures 1 and 2; earlier swaps and explicit-column rendering | `artifacts/reviewer-source-verification-v0.17/` |
| Figure 3 and follow-up sensitivities | `artifacts/reviewer-source-verification-v0.18.2/` |
| Table 3; original fixed-gate release endpoint | `artifacts/reviewer-prospective-v1/` |

The prospective package contains 96 source questions, 192 generated traces and
768 reused policy/repeat rows. The natural verifier adds 192 source-probability
readings. The earlier constructed studies contain 54 swap and 56 rendering
readings. The fresh-source study contains 36 questions and 288 technical
readings. Thus there are **590 unique source-verifier evaluation readings**.
The two natural question-218 readings displayed again in the v0.17 packet are
duplicates for inspection, not additional observations. The natural input
manifest also retains four preparation inputs, identified by `phase: smoke`;
these do not add evaluation observations. Format-check responses are outside
this focused results package.

## Provenance, privacy and interpretation

The three existing inspection/reproduction directories are copied byte for
byte. Their earlier status statements describe their historical preparation;
this outer README describes the consolidated deposit candidate. The natural
response view contains explicitly selected scientific fields. Serving IDs,
timestamps, endpoint/transport metadata and raw HTTP envelopes are omitted.
One absolute provenance path in the natural results is converted to its
repository-relative path. No score, input, label, rationale or numerical
result is changed. `provenance.json` records the original file hashes and
transformations; `SHA256SUMS.json` records the actual shipped bytes. Historical
source-hash fields can therefore differ from hashes of redacted exports.

The fresh-source packet is unblinded: returned judgments, original arm mappings
and model probabilities are visible. It must not be reused for blind relabeling.
The reviewer's alias and personal metadata are excluded. The label and blindness
declarations remain declarations, not authenticated credentials. Natural-record
labels remain unblinded assistant judgments. Both-unsupported pairs, label
disagreements and all original cutoffs are retained. Exclusions are descriptive
sensitivities and do not create replacement labels or a certified gold standard.

These records support offline replay of the reported analyses, not exact
re-creation of remote serving behavior. They do not include the full private
repository, raw network archives, private notes, Git history or unrelated
historical studies. The older v0.9.1 MMLU/32-question package is not part of this
CR8 financial evidence study.

`AUTHORS.json` contains the approved author names, order, affiliations and ORCIDs
as intentional public attribution. Author email addresses and private author
transcription notes are excluded, as are reviewer identity and private metadata.

## Materials and licenses

FinQA excerpts are fixed to revision
`0f16e2867befa6840783e58be38c9efb9229d742` of
[czyssrs/FinQA](https://github.com/czyssrs/FinQA/tree/0f16e2867befa6840783e58be38c9efb9229d742).
The upstream MIT notice is preserved in `FINQA_LICENSE.txt`; underlying
financial filings retain their respective rights. Original data and documentation
are licensed under CC BY 4.0; original code is licensed under MIT. These licenses
apply to different components, not as alternative choices for every file.
`LICENSE.md` states the boundaries and attribution, including third-party material
whose original licenses and rights remain in force. The earlier status statements
inside unchanged inspection packets are historical and do not supersede the
approved licenses for this release candidate.
