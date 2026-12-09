# Prospective financial workflow validation

Status: complete. 96 independent question units; two trace draws per question, one shared Jev answer. Fixed strict threshold: pmax < 0.8.

Missing/service-failed outputs remain in the denominator. Mean counts average the two repeats and are not an enlarged independent sample.

| Policy | Repeat | Matches | Mismatches | Unavailable | Corrections | Regressions | Correct to unavailable | Fallback calls |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| jev_only | 0 | 95 | 1 | 0 | 0 | 0 | 0 | 0 |
| jev_only | 1 | 95 | 1 | 0 | 0 | 0 | 0 | 0 |
| jev_only | mean | 95.0 | 1.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| gate_stated | 0 | 93 | 3 | 0 | 0 | 2 | 0 | 12 |
| gate_stated | 1 | 94 | 2 | 0 | 0 | 1 | 0 | 12 |
| gate_stated | mean | 93.5 | 2.5 | 0.0 | 0.0 | 1.5 | 0.0 | 12.0 |
| gate_executed | 0 | 93 | 3 | 0 | 0 | 2 | 0 | 12 |
| gate_executed | 1 | 94 | 2 | 0 | 0 | 1 | 0 | 12 |
| gate_executed | mean | 93.5 | 2.5 | 0.0 | 0.0 | 1.5 | 0.0 | 12.0 |
| gate_executed_lexical_unit | 0 | 88 | 1 | 7 | 0 | 0 | 7 | 12 |
| gate_executed_lexical_unit | 1 | 87 | 1 | 8 | 0 | 0 | 8 | 12 |
| gate_executed_lexical_unit | mean | 87.5 | 1.0 | 7.5 | 0.0 | 0.0 | 7.5 | 12.0 |

## Prespecified main paired endpoint

- question_primary: -1.562 percentage points; percentile 95% interval [-4.167, 0.000], 96 clusters, 20000 resamples, seed 50930.
- report_cluster_sensitivity: -1.562 percentage points; percentile 95% interval [-4.211, 0.000], 88 clusters, 20000 resamples, seed 50930.

## Same-trace execution and acceptance

| Repeat | Output | Matches | Mismatches | Unavailable |
| --- | --- | ---: | ---: | ---: |
| 0 | stated | 79 | 16 | 1 |
| 0 | executed | 84 | 11 | 1 |
| 0 | executed_lexical_unit | 58 | 3 | 35 |
| 1 | stated | 80 | 16 | 0 |
| 1 | executed | 86 | 10 | 0 |
| 1 | executed_lexical_unit | 59 | 2 | 35 |

Known reported collection cost: USD 0.147813306; retained slots: 288/288; transport attempts: 288; failed-attempt billing unknown for 0 attempts.

Policy cost readouts select saved calls separately for each trace repeat. Actual collection samples every fallback twice; these figures are not live deployment savings or matched architectural timing.

Semantic review: 192/192 traces reviewed. Semantic judgments never enter the fixed policies.
