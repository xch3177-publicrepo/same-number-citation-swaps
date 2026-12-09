# Prospective financial workflow review extension

This is a separate package for 96 fresh FinQA test questions, one shared Jev selection and two independently collected trace draws per question. It does not replace or rewrite the historical `reviewer-v0.9.1` package or its 504 release records. This ZIP is prepared inside the private project; it has not been publicly published.

## Reproduce offline

Use Python 3.10+ and its standard library. No API key, network, Git, installation, repository checkout, or fixed filesystem path is required:

```sh
python3 verify.py
python3 reproduce.py
python3 verify.py
```

`reproduce.py` rewrites `results.json`, `tables.md`, and `release-records.jsonl` deterministically from the retained scientific inputs. There are 768 policy/repeat rows (four policies times two trace draws). These are **96 question units**, not 768 independent samples. The Jev answer is shared by both draws. Question and report bootstrap settings are in `reproduction-settings.json`.

## Included evidence and limits

`materials.json` includes full supplied source excerpts, unchanged questions, units/rounding, menus, offline reference keys and candidate provenance. `observations.json` preserves exact reported probability strings and emitted trace content, with resource measurements where available. These are allowlisted scientific views, **not original HTTP bytes**. Request/response hashes link to the private raw record without including serving IDs, wall-clock timestamps, error bodies, or local paths.

`analysis_core.py` copies the repository analyzer with only local import/root adaptation; `tool_trace.py` is an unchanged copy of the deterministic executor. The exporter checks exact equality of the complete results against analysis on the original source objects. `provenance.json` records source-file hashes and the adaptation. `SHA256SUMS.json` identifies package bytes, not correctness or calibration.

The threshold remains strictly below 0.8. Both trace draws remain in all paired averages; missing outputs are not removed or automatically escalated. Arithmetic execution, literal citation correspondence, literal unit agreement, numerical reference matches, and semantic support remain separate. The lexical/unit acceptance branch is not a semantic verifier. Policy accounting replays saved calls; it is not measured live deployment latency or an architecture comparison.

Offline semantic reviews cover 192 of 192 traces. If incomplete, unreviewed fields remain `not_assessed`; they are not treated as supported. These are assistant judgments, not expert certification, and never determine the fixed policies. An unadopted fallback does not certify a released Jev answer.

This new sample was selected and its question-level policies fixed before new inference, informed by earlier exploratory work. It does not retroactively make historical studies prospective and is not a preregistration claim. The menu is a deliberately transformed numeric-choice task, while traces receive no candidate menu; this is not an equal-format benchmark comparison.

Materials derive from [FinQA](https://github.com/czyssrs/FinQA/tree/0f16e2867befa6840783e58be38c9efb9229d742), test split. The upstream repository carries an MIT license; underlying financial filings retain their respective rights. No blanket new license over those excerpts is asserted.
