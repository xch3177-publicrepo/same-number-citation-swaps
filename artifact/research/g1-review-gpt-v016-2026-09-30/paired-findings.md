# Paired acceptance decomposition for the v0.16 external review

This post hoc, offline recount uses the frozen natural-record inputs and the existing signed-number-at-pointer implementation. It makes no model calls, changes no labels, and recomputes each rule decision rather than merely copying its aggregate table. Both policies apply the same available-execution and matching-output-unit guards. Jev uses the inherited inclusive probability threshold of 0.8. The unit guard checks the emitted unit string; it does not establish that the operands were rescaled correctly.

Reproduce with `python3 research/g1-review-gpt-v016-2026-09-30/paired-analysis.py`. Full record-level details, source hashes and assertions are in `paired-results.json`.

## Full paired table

The denominator is 192 traces from 96 questions. A joint pass means both a matched executed number and the retained `supported` source-role label. Technical repeats are not independent source questions. Question counts in separate acceptance groups can overlap.

| Acceptance | Records | Supported | Unsupported | Unresolved | Number matched | Number mismatched | Number unavailable | Joint passes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Both | 144 | 143 | 1 | 0 | 140 | 4 | 0 | 140 |
| Jev only | 2 | 2 | 0 | 0 | 2 | 0 | 0 | 2 |
| Rule only | 10 | 8 | 1 | 1 | 1 | 9 | 0 | 1 |
| Neither | 36 | 0 | 35 | 1 | 27 | 8 | 1 | 0 |

Consequently, Jev accepts 146 records with 142 joint passes; the rule accepts 154 with 141. The difference in joint-pass counts is two recovered passes on question 218 minus one withheld pass on question 583, repeat 1. Rejecting nonpasses can improve accepted quality but does not itself increase the number of joint passes.

## All exclusive decisions

| Question | Repeat | Jev probability | Exclusive acceptance | Retained support label | Executed number |
| --- | ---: | ---: | --- | --- | --- |
| 218 | 0 | 0.93 | Jev | Supported | Matched |
| 218 | 1 | 0.93 | Jev | Supported | Matched |
| 385 | 0 | 0.68 | Rule | Supported | Mismatched |
| 385 | 1 | 0.70 | Rule | Supported | Mismatched |
| 785 | 0 | 0.77 | Rule | Ambiguous | Mismatched |
| 173 | 0 | 0.71 | Rule | Supported | Mismatched |
| 173 | 1 | 0.72 | Rule | Supported | Mismatched |
| 583 | 0 | 0.35 | Rule | Unsupported | Mismatched |
| 583 | 1 | 0.73 | Rule | Supported | Matched |
| 1004 | 0 | 0.72 | Rule | Supported | Mismatched |
| 1004 | 1 | 0.76 | Rule | Supported | Mismatched |
| 991 | 1 | 0.35 | Rule | Supported | Mismatched |

The two Jev-only passes share the same sign-convention case: a tax benefit displayed as a negative contra-expense is used as its positive magnitude in a subtraction. This fails strict signed copying, while the retained assistant adjudication treats the cited financial role as supported. This recount does not independently adjudicate that interpretation or test a stronger contextual-sign rule.

Of the ten rule-only acceptances, seven are supported-role numerical mismatches on four questions: 385 (two traces, missing millions-to-billions conversion), 173 (two traces, receivable decrease interpreted with the wrong cash-flow direction), 1004 (two traces, subtracting where the task asks for a total), and 991 (one trace, an incomplete roll-forward conclusion). These descriptions reproduce the existing record-level adjudications. The remaining three are the ambiguous time-window case 785, wrong fiscal period 583 repeat 0, and valid citation/calculation 583 repeat 1.

## What the arithmetic-related alternative does and does not establish

The review's subtraction is correct: among accepted records, supported roles with unmatched numbers occur 151 - 141 = 10 times for the rule and 145 - 142 = 3 times for Jev. The seven-record difference is exactly the supported/mismatched part of the rule-only group. Thus accepted-quality differences are not a pure measure of better citation-role recognition. Some withheld records have valid retained citation roles but erroneous calculations or task conclusions.

However, the decomposition does not establish *why* Jev assigned lower probabilities. Arithmetic, explanation, source layout and other visible features vary together in these natural traces. It is evidence consistent with response to broader calculation/task defects, not a causal demonstration of arithmetic filtering, target leakage, or a measured contribution of any particular input field. Neither acceptance policy uses the gold key or source-role labels. Determining the verifier's causal sensitivity would require a controlled target/input intervention; this offline table does not supply one.

This distinction also matters for the positive count difference: withholding these seven numerical mismatches does not produce the +1 joint pass. That increment comes entirely from the two q218 recoveries offset by the q583 repeat-1 false rejection.

## Removing question 218

Excluding both q218 traces leaves 190 records from 95 questions. Jev then accepts 144 with 140 joint passes; the rule remains at 154 acceptances and 141 joint passes. The joint-pass difference reverses from +1 to -1. The sole observed positive count increment is therefore concentrated in one sign-convention question. This sensitivity is not a validated contextual-sign baseline and does not prove that every such case can be handled by a simple rule.

## Scope

The external review is right to request paired disagreement analysis and to reject a blanket superiority interpretation. These results substantiate that concern without establishing a fatal measurement error. They support the manuscript's bounded diagnostic claim and expose the concentration of its small positive increment. All labels remain assistant adjudications; this analysis neither replaces independent financial review nor estimates deployment effects.
