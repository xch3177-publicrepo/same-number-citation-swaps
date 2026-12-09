# Existing-data sensitivity and probability readouts

This offline supplement adds no model calls and changes no labels. All 36 cases remain the primary sample. Every arrow below is original → explicit column. Call repeats are technical observations; ranges do not certify stability. Acceptance uses the inclusive threshold on the mean of two calls.

## Reproduction of Table V at 0.8

| Readout | Original | Explicit column |
|---|---:|---:|
| Negative: accept A, withhold B | 8/15 | 9/15 |
| Negative: accept unsupported B | 2/15 | 0/15 |
| Negative: withhold supported A | 5/15 | 6/15 |
| Equivalent: withhold supported B | 11/19 | 10/19 |
| Equivalent: accept both | 5/19 | 6/19 |
| Both unsupported: withhold both | 2/2 | 2/2 |

## All originally specified thresholds, full sample

| Threshold | Negative separation /15 | Unsupported B accepted /15 | Supported A withheld /15 | Equivalent B withheld /19 | Equivalent both accepted /19 |
|---|---:|---:|---:|---:|---:|
| 0.5 | 8 → 9 | 4 → 4 | 3 → 2 | 3 → 4 | 13 → 12 |
| 0.8 | 8 → 9 | 2 → 0 | 5 → 6 | 11 → 10 | 5 → 6 |
| 0.9 | 6 → 7 | 0 → 0 | 9 → 8 | 17 → 15 | 0 → 1 |
| 0.95 | 2 → 3 | 0 → 0 | 13 → 12 | 19 → 19 | 0 → 0 |

## Label and source-scope sensitivities at 0.8

The original four flags were recorded before inference; the 3521 headerless sensitivity was already saved. Other exclusion sets are post hoc. None supplies corrected labels or proves that the retained subset is a gold standard. The final union deliberately includes overlapping concerns once.

| Set | Retained | Negative separation | Unsupported B accepted | Supported A withheld | Equivalent both accepted |
|---|---:|---:|---:|---:|---:|
| none | 36 | 8/15 → 9/15 | 2/15 → 0/15 | 5/15 → 6/15 | 5/19 → 6/19 |
| explicit_cross_case_1185 | 35 | 8/14 → 9/14 | 2/14 → 0/14 | 4/14 → 5/14 | 5/19 → 6/19 |
| header_quality | 32 | 6/12 → 9/12 | 2/12 → 0/12 | 4/12 → 3/12 | 5/18 → 6/18 |
| q444 | 35 | 8/14 → 8/14 | 1/14 → 0/14 | 5/14 → 6/14 | 5/19 → 6/19 |
| q3521 | 35 | 7/14 → 9/14 | 2/14 → 0/14 | 5/14 → 5/14 | 5/19 → 6/19 |
| q444_plus_3521 | 34 | 7/13 → 8/13 | 1/13 → 0/13 | 5/13 → 5/13 | 5/19 → 6/19 |
| original_four_flags | 32 | 8/15 → 9/15 | 2/15 → 0/15 | 5/15 → 6/15 | 4/15 → 5/15 |
| all_eight_disagreements | 28 | 8/14 → 8/14 | 2/14 → 0/14 | 4/14 → 6/14 | 3/12 → 4/12 |
| disagreements_plus_444_3521 | 26 | 7/12 → 7/12 | 1/12 → 0/12 | 4/12 → 5/12 | 3/12 → 4/12 |
| all_source_and_label_flags | 23 | 6/10 → 7/10 | 1/10 → 0/10 | 3/10 → 3/10 | 3/11 → 4/11 |

- **none**: excluded []. Full returned-review sample; primary readout unchanged.

- **explicit_cross_case_1185**: excluded [1185]. Post hoc: known cross-case header inference in the returned review.

- **header_quality**: excluded [1185, 2484, 2829, 3521]. Post hoc: source-only header-quality flags; these are not replacement labels.

- **q444**: excluded [444]. Post hoc: alternative contextual-equivalence interpretation for issued/outstanding shares.

- **q3521**: excluded [3521]. Previously saved headerless-table sensitivity; retained here for comparison.

- **q444_plus_3521**: excluded [444, 3521]. Post hoc union of the disputed-role and headerless cases.

- **original_four_flags**: excluded [1960, 3003, 4033, 4440]. Four source concerns saved before inference; no new flags or replacement labels.

- **all_eight_disagreements**: excluded [528, 2064, 2484, 2569, 3003, 3921, 4033, 4440]. Post hoc: all corrected-author/reviewer disagreements, not only favorable ones; agreement is not a gold standard.

- **disagreements_plus_444_3521**: excluded [444, 528, 2064, 2484, 2569, 3003, 3521, 3921, 4033, 4440]. Post hoc union; original reviewer labels remain unchanged.

- **all_source_and_label_flags**: excluded [444, 528, 1185, 1960, 2064, 2484, 2569, 2829, 3003, 3521, 3921, 4033, 4440]. Post hoc union of header quality, question 444, original four flags, and all author/reviewer disagreements.

## Scores versus acceptance policy

| Rendering | Returned arm label | Arms | Mean-score median | Below 0.5 | At least 0.5, below 0.8 | At least 0.8 | Two calls straddle 0.8 |
|---|---|---:|---:|---:|---:|---:|---:|
| original | supported | 53 | 0.805 | 9 | 16 | 28 | 1 |
| original | unsupported | 19 | 0.305 | 15 | 2 | 2 | 0 |
| explicit_column | supported | 53 | 0.85 | 11 | 13 | 29 | 2 |
| explicit_column | unsupported | 19 | 0.23 | 15 | 4 | 0 | 0 |

At 0.8, 25 supported arms are withheld under the original rendering; 16 still have a mean score at least 0.5. Under explicit columns, these counts are 24 and 13. These are acceptance-policy coverage readouts, not evidence that every withheld arm is judged more likely unsupported. Descriptive score medians are not a calibration test.

## Paired scores and observed repeat ordering

| Rendering | Stratum | Pairs | A−B min / median / max | Mean A>B / = / < | All observed A calls above B / below B / overlapping |
|---|---|---:|---|---|---|
| original | clear_negative | 15 | -0.01 / 0.500 / 0.84 | 11 / 1 / 3 | 11 / 0 / 4 |
| original | equivalent_control | 19 | -0.72 / 0.065 / 0.455 | 11 / 0 / 8 | 11 / 6 / 2 |
| original | both_unsupported | 2 | -0.205 / -0.0925 / 0.02 | 1 / 0 / 1 | 1 / 1 / 0 |
| explicit_column | clear_negative | 15 | -0.005 / 0.440 / 0.86 | 14 / 0 / 1 | 13 / 0 / 2 |
| explicit_column | equivalent_control | 19 | -0.615 / 0.035 / 0.540 | 12 / 0 / 7 | 11 / 6 / 2 |
| explicit_column | both_unsupported | 2 | -0.145 / -0.050 / 0.045 | 1 / 0 / 1 | 1 / 1 / 0 |

Ordering and score separation answer different questions: the negative-case mean ordering improves, while median separation does not. Two observed calls cannot establish population stability, a confidence interval, or absence of noise. Equivalent controls need both citations retained; a positive A−B difference is not their success criterion.

## Reproduction

```sh
python3 research/g1-v0182-review-2026-09-30/analyze.py --check
```

The script independently maps returned X/Y labels, cross-checks all 288 raw response strings and 144 Decimal means, and reproduces all previously saved threshold counts and all six Table V rows. It writes only the three supplement outputs beside this script. Original analyses, labels, and raw responses are preserved.
