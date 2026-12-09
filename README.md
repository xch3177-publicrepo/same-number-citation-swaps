# Same-Number Citation Swaps

This repository mirrors version 1.0.0 of the experimental supplement for *Same-Number Citation Swaps: Stress-Testing Jev as a Financial Evidence Judge*. It contains the saved model outputs, source judgments and analysis scripts used to evaluate citations in financial calculations. [Paper on arXiv](https://arxiv.org/abs/2610.08675) · [Published supplement on Zenodo](https://doi.org/10.5281/zenodo.23178217)

[Browse the extracted supplement](artifact/README.md) for the mapping from the paper's tables and figures to their source files. The [original ZIP](downloads/Agenthon_same-number-citation-swaps_CR8_experiment-package.zip) preserves the published bytes. Preparation notes in the extracted supplement reflect its status before the Zenodo deposit.

## Browse the code and data

| Paper result | Files |
| --- | --- |
| Tables 1 and 3 | [FinQA records, model traces and policy outcomes](artifact/artifacts/reviewer-prospective-v1/) |
| Table 2 | [Saved source judgments](artifact/runs/g1-source-probability-v1/evaluation/) and [analysis code](artifact/scripts/natural_source_analysis.py) |
| Figures 1 and 2 | [Same-number citation swaps and column-header experiments](artifact/artifacts/reviewer-source-verification-v0.17/) |
| Figure 3 | [36-page follow-up, reviewer labels and sensitivity analysis](artifact/artifacts/reviewer-source-verification-v0.18.2/) |

[Verification script](artifact/verify_release.py) · [Offline Git bundle](same-number-citation-swaps.bundle)

## Verify the results offline

From the repository root, run the bundled verifier with Python 3.10 or later. It uses the standard library to check the file inventory and checksums and reproduce the saved analyses.

```sh
python3 -B artifact/verify_release.py
```

The published ZIP has SHA-256 `aa25ae2423c503477e4beb9fd71ddc99706727689121648c8268fa917accdbb2`.

The supplement includes the authors' attribution and the licensing terms for code, data, documentation and third-party material. [Authors](artifact/AUTHORS.json) · [Licenses](artifact/LICENSE.md)
