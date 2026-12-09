# Post hoc exact-pointer baseline for the natural-record extension

This is a zero-API fairness check specified after the Jev results were inspected. It does not alter the frozen collector, original labels or pre-inference threshold list. The reproducible script is `relaxed_baseline.py`; the complete output is `relaxed_baseline.json`.

## What the reference changes

The old literal/unit checker required the generated quote to be an exact substring of the cited source and the operand to be a complete numeric mention inside that quote. The new deterministic reference drops only the quote requirement. It resolves the actual pointer and checks whether the operand occurs as a complete signed numerical mention anywhere in that pointed string. It still requires an available externally executed answer and the matching output unit.

The script reuses the existing `_decimal`, `_source_string` and `_mentions` helpers. Thousands separators are normalized; accounting parentheses remain negative. It does not search other source locations, discard signs, convert units, inspect gold keys, or use semantic labels to make its decision. Jev also sees the wider source and table headers, so the deterministic check is a numerical binding reference rather than an equivalent semantic model.

Ten built-in assertions cover comma normalization, accounting-negative preservation, complete numeric spans rather than substring matches, ignored quote text, invalid pointers/numbers, unavailable execution and wrong units. A run-level assertion checks that removing the exact-quote requirement does not remove any former rule acceptance. Input and helper hashes are saved.

## Main fairness result

All rows below use 192 scheduled records. The supported/unsupported/unresolved columns refer to retained assistant task-aware cited-role labels. “Joint” additionally requires execution to match the frozen numerical key; it is not comprehensive financial validity.

| Policy | Accepted | Supported | Unsupported | Unresolved | Joint key match and support |
|---|---:|---:|---:|---:|---:|
| Original literal/unit rule | 122 | 120 | 2 | 0 | 117 |
| Relaxed pointer-number/unit rule | 154 | 151 | 2 | 1 | 141 |
| Jev source gate, p >= 0.8 | 146 | 145 | 1 | 0 | 142 |
| Original rule OR Jev p >= 0.8 | 151 | 149 | 2 | 0 | 143 |
| Relaxed rule OR Jev p >= 0.8 | 156 | 153 | 2 | 1 | 143 |

The last row is a post hoc replay, not a new confirmed policy. The threshold is one of the four already fixed thresholds, not selected by this script.

Dropping exact-quote matching alone recovers **31 of the 33 source-supported records** rejected by the old rule, including **24 of its 26 rejected joint passes**, with no additional unsupported acceptance. It additionally accepts the one ambiguous record. Consequently, the large recovery relative to the old literal checker cannot be attributed primarily to new semantic understanding by Jev.

At threshold 0.8, the Jev gate releases eight fewer records than the relaxed rule. It has one fewer unsupported release and one more joint pass, but six fewer supported releases. These are different tradeoffs, not uniform dominance.

## Probability-score comparison

On the same 190 binary labels, the relaxed rule interpreted as a deterministic 0/1 forecast has **Brier 0.0210526**, below Jev's **0.0337768**. Its four incorrect certain predictions give **infinite unmodified log loss**, whereas Jev's log loss is finite at **0.1487657**. This should not be hidden: the present data do not demonstrate that Jev improves every proper score over a simple deterministic reference. Brier for a deterministic 0/1 forecast equals its classification error, and the rule is not claimed calibrated.

For provenance, the old exact-quote rule's hard Brier is 35/190 = 0.1842105. Bare pointer-number matching without the execution/unit release checks has hard Brier 8/190 = 0.0421053. These are post hoc reference calculations, not fitted probabilities.

## Exact discordances at the fixed 0.8 threshold

Jev alone accepts two records: both generator draws of **finqa-test:218**, each at probability **0.93**. The source records compensation expense 18.1 and tax benefit as a negative contra-expense, while the trace uses the benefit magnitude 6.3 in subtraction. The retained annotation regards the financial convention as supported, but a strict signed-number-copy rule rejects it. This is **one financial question with two traces**, not two independent demonstrations.

The relaxed rule alone accepts ten records:

| Question | Draw | Jev probability | Retained cited-role label | Joint pass |
|---|---:|---:|---|---|
| finqa-test:385 | 0 | 0.68 | supported | no |
| finqa-test:385 | 1 | 0.70 | supported | no |
| finqa-test:785 | 0 | 0.77 | ambiguous | unresolved |
| finqa-test:173 | 0 | 0.71 | supported | no |
| finqa-test:173 | 1 | 0.72 | supported | no |
| finqa-test:583 | 0 | 0.35 | unsupported | no |
| finqa-test:583 | 1 | 0.73 | supported | yes |
| finqa-test:1004 | 0 | 0.72 | supported | no |
| finqa-test:1004 | 1 | 0.76 | supported | no |
| finqa-test:991 | 1 | 0.35 | supported | no |

The genuinely wrong-period record `finqa-test:583` draw 0 is rejected by Jev, but its supported counterpart at draw 1 is also below 0.8. The other unsupported record accepted by the relaxed rule, **finqa-test:267 draw 0**, receives **0.94** and remains accepted by the Jev gate: a 2014 row is treated as the next 12 months of a 2010 report. These cases prevent a blanket claim that semantic probabilities resolve period errors reliably.

## Conditional probability readouts

| Conditioning group | Scheduled | Binary labels | Supported / unsupported | Jev Brier | Jev support AUROC |
|---|---:|---:|---|---:|---:|
| Bare pointer-number checks pass | 158 | 157 | 151 / 6 | 0.018299 | 0.939294 |
| Bare pointer-number checks fail | 34 | 33 | 2 / 31 | 0.107415 | 1.000000 |
| Relaxed release rule accepts | 154 | 153 | 151 / 2 | 0.018016 | 0.817881 |
| Relaxed release rule withholds | 38 | 37 | 2 / 35 | 0.098951 | 1.000000 |

The first partition concerns the numeric source check alone; the second also includes execution/unit eligibility. Only two supported records occur in the withheld group, and they are the two draws of question 218. Only two unsupported records occur among relaxed-rule acceptances. The conditional AUROCs therefore cannot support population claims about resolving semantic residual errors. The full-bank AUROC primarily reflects a bank whose unsupported records are usually detectable by numerical binding or output-unit checks.

## Implication for the paper and possible next work

Retain the new source probability result as a measured task-specific behavior and a transparent coverage tradeoff. Foreground the stronger deterministic reference. Do not frame the 26 recovered joint passes over the original rule as an irreducible Jev contribution, do not claim a superior probability estimator from Brier, and do not call the post hoc union an independently validated agent algorithm.

The original arithmetic-by-source-role cross experiment would address whether arithmetic correctness changes a source judgment. It would not, by itself, eliminate the numerical-binding shortcut unless wrong-role records still contain the claimed operand values at their cited locations. A later same-value, wrong-role control would target that remaining ambiguity more directly. No additional collection is necessary to report the completed natural-record study honestly, and this fairness check does not authorize any new experiment.
