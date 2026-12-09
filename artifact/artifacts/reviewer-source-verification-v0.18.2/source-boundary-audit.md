# Source-only review of the reviewer/verifier input boundary

Date: 2026-09-30. This is an assistant assessment of existing source records and returned rationales. No model response files or probabilities were read. No labels or frozen records were changed, and no reviewer was contacted. It is not a new human review, a same-input independent adjudication, or evidence that unobserved reviewer behavior has been authenticated.

## Local-source equality

The returned review packet and the frozen per-question model inputs contain exactly the same **question, table, pre-text, and post-text** for all **36 cases**. Equality was checked across all **288 evaluation input records**, covering both citation arms, both renderings, and both technical repeats. The JSON companion records each case and the hashes of the inspected files.

This comparison does not make the protocols identical: the reviewer could inspect both citation sets and the entire packet, while each verifier request contained one question and one proposed citation set. The material observed asymmetry is the explicitly documented cross-case inference below, not an omission of that case's own source text from the model input.

## Source-only classification

| Case / question | Finding | Sensitivity treatment |
| --- | --- | --- |
| 25 / 1185 | The rationale explicitly says “Following the same current-year-left layout as the related JPMorgan table.” Its local structured table has two exposure/percentage blocks without year labels, and the local prose does not assign the two years to those blocks. | Exclude in the narrow input-boundary sensitivity and the broader header-quality sensitivity. The original packet did not prohibit cross-case reading; this is not evidence of unblinding. |
| 34 / 2484 | Both structured table blocks are labeled 2015; local pre-text says 2015 and 2014. The reviewer reconstructs their order from that same-case prose. | Include in the broader header-quality sensitivity. This is local inference, not cross-case or unavailable external evidence. |
| 09 / 3521 | The first table row is an observation, `customer relationships / 25 / years`, rather than a header; the explicit header field repeats `25`. | Include in the broader header-quality sensitivity. Preserve the earlier 3521-only sensitivity as historical, rather than replacing it. |
| 18 / 2829 | The first row contains the United States jurisdiction and its 2007–2014 tax-period data; fields such as `jurisdiction 2007` become explicit column headers. This is the same data-first-table issue as 3521. | Include under the same broad rule. This additional case was newly identified post hoc in this source-only review. It is not a cross-case dependency. |
| 17 / 4296 | The structured table lacks year labels, but its own `pre_text[9]` explicitly orders `2016 2015`. The model received that exact text. | Retain. Unlike 1185, the necessary year ordering is available locally. |

The JSON companion gives exact source-file keys and JSON pointers for these observations. In particular, the cross-case rationale is `/cases/24/rationale` in the returned answers; the year-order evidence retaining 4296 is `/16/pre_text/9` in the reviewer cases.

## Recommended reporting

Keep the complete 36-case analysis primary and add two distinctly named, post-hoc exclusion sensitivities:

1. **Explicit cross-case reliance:** exclude only 1185.
2. **Broader header quality:** exclude 1185, 2484, 3521, and 2829. Apply the uniform rule: unresolved or contradictory local year-block assignment, or a data-first table whose observations are reused as explicit column headers. Do not describe all four as cross-case reliance.

The broader union supplements the historical 3521-only analysis. Its newly identified member 2829 must not be described as a pre-inference exclusion. All membership decisions above were made from source text and returned rationales without reading probabilities or selecting for favorable outcome changes.

Cases 444, 4440, 1960, 4033, 528, 3921, 2569, 2064, and 3003 involve locally available semantic, period, aggregation, or malformed-cell interpretations. No explicit reliance on other cases or unavailable external materials was identified in those rationales. For example, the claim that treasury is empty in 444 is an inference over a malformed local cell, not an observed empty cell. Keep the 444 equivalence sensitivity, the saved semantic flags, and the eight author–reviewer disagreements separate from the input-boundary question.

## Checksums

- `research/g1-source-swap-v2/reviewer/cases.json`: `2c03ed162b932266f991e7702626cd11e52183823ebe45b3c716f0bc848890b8`
- `research/g1-source-swap-v2/returned-review/answers.json`: `833184f56fd30e21b8f2a75dfcf36d6c2b8987ab883c6bf15afa49d5f738e066`
- `research/g1-source-swap-v2/reviewer-blinding-key.json`: `1880bd7d4a15681d0b95a609d0a7f8fe0f5a4e182d9d80d176f67f2816fde8c5`
- `data/manifests/g1-source-swap-v2.json`: `5016ab2db75659f6d71cb121e15394f9b1337d283554bff85af2522f383df396`
- `docs/Agenthon_returned-review-semantic-check_2026-09-30.md`: `19609a27ffde08fb0a22f71b975176bd2aa436c2d0084e9e5f362367d526dcf0`
