# Paired policy disagreements

Post hoc recount of all 192 natural traces; inclusive Jev threshold 0.8. Both policies use available execution and the same emitted-unit-string guard. No label is newly adjudicated here.

| Group | Records | Supported | Unsupported | Unresolved | Joint passes |
| --- | ---: | ---: | ---: | ---: | ---: |
| both_accept | 144 | 143 | 1 | 0 | 140 |
| jev_only | 2 | 2 | 0 | 0 | 2 |
| rule_only | 10 | 8 | 1 | 1 | 1 |
| neither_accept | 36 | 0 | 35 | 1 | 0 |

| Exclusive acceptance | Question | Repeat | Probability | Support label | Executed outcome |
| --- | --- | ---: | ---: | --- | --- |
| jev_only | finqa-test:218 | 0 | 0.93 | supported | matched |
| jev_only | finqa-test:218 | 1 | 0.93 | supported | matched |
| rule_only | finqa-test:385 | 0 | 0.68 | supported | mismatched |
| rule_only | finqa-test:385 | 1 | 0.7 | supported | mismatched |
| rule_only | finqa-test:785 | 0 | 0.77 | ambiguous | mismatched |
| rule_only | finqa-test:173 | 0 | 0.71 | supported | mismatched |
| rule_only | finqa-test:173 | 1 | 0.72 | supported | mismatched |
| rule_only | finqa-test:583 | 0 | 0.35 | unsupported | mismatched |
| rule_only | finqa-test:583 | 1 | 0.73 | supported | matched |
| rule_only | finqa-test:1004 | 0 | 0.72 | supported | mismatched |
| rule_only | finqa-test:1004 | 1 | 0.76 | supported | mismatched |
| rule_only | finqa-test:991 | 1 | 0.35 | supported | mismatched |

Removing q218 leaves 190 records: Jev accepts 144 with 140 joint passes; the rule accepts 154 with 141. The original +1 joint-pass difference is two q218 recoveries minus one q583-repeat-1 rejection. Withholding seven supported-role numerical mismatches is an observed association, not proof that arithmetic defects caused the support probabilities. The full JSON preserves record-level reasons and traces.
