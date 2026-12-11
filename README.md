# CA-KMPC: Supplementary Material

Repository: https://github.com/kevinQin02/CAKMPC_ctrl

Supplementary material of the article

> **Confidence-Triggered Koopman Predictive Control With Certified Feasibility for Humanoid Joints Under Operating-Condition Drift**, *IEEE Transactions on Systems, Man, and Cybernetics: Systems*.

The repository holds the LaTeX source of the supplementary material, its sections as Markdown documents, every supplementary table (S1–S22) and every table of the article (I–IV) as CSV, the scripts of the supplementary figures, the split-conformal routines of Lemmas 1, 2, and 4, and a script that recomputes the arithmetic relations reported in the supplement and the article. Numbers without the prefix "S" refer to the article.

## Contents

| Section | Document | Tables | Figures |
|---|---|---|---|
| Nomenclature and positioning | [`S0_nomenclature_and_positioning.md`](docs/S0_nomenclature_and_positioning.md) | S1 | |
| S-I. Joint parameters | [`S-I_joint_parameters.md`](docs/S-I_joint_parameters.md) | S2, S6 | |
| S-II. Lifted state, normalization, and calibration strata | [`S-II_lifting_scheduling_calibration.md`](docs/S-II_lifting_scheduling_calibration.md) | S3, S7, S8, S16 | S1, S2 |
| S-III. Baselines and test protocol | [`S-III_baselines_and_protocol.md`](docs/S-III_baselines_and_protocol.md) | S4, S9, S14, S15 | S3 |
| S-IV. Offline design and certificate constants | [`S-IV_certificate.md`](docs/S-IV_certificate.md) | S5, S12, S19; Algorithm S1 | S4 |
| S-V. Closed-loop audit of the residual set | [`S-V_closed_loop_audit.md`](docs/S-V_closed_loop_audit.md) | S10 | |
| S-VI. Computation and timing | [`S-VI_computation_and_timing.md`](docs/S-VI_computation_and_timing.md) | S11, S18 | S5 |
| S-VII. Supervisor statistics and ablations | [`S-VII_supervisor_statistics.md`](docs/S-VII_supervisor_statistics.md) | S13, S17 | |
| S-VIII. Additional experimental results | [`S-VIII_additional_results.md`](docs/S-VIII_additional_results.md) | S20, S21, S22 | S6 |
| S-IX. Proofs | [`S-IX_proofs.md`](docs/S-IX_proofs.md) | | |

`CA-KMPC_supplementary.pdf` is the typeset supplement, built from `tex/` by `scripts/build_pdf.sh`.

## Quick start

```bash
pip install -r requirements.txt
python scripts/run_checks.py            # recompute the reported relations (169 checks)
python -m pytest tests                  # split-conformal routines and table export
python scripts/calibration_example.py   # Lemma 2 and (18)-(19) end to end on synthetic data
python scripts/tex_to_docs.py           # regenerate docs/ and tables/ from tex/ (needs pandoc)
bash scripts/build_pdf.sh               # figure previews and the PDF (needs pdflatex)
```

`scripts/run_checks.py` locates every input in the table that reports it and recomputes, among others: the input budgets and margins of the certificate, the terminal term of $\gamma_f$ and the bounds (24) and (25) in position units, the probabilities of Lemma 2-ii), the Clopper–Pearson intervals of Tables S8, S10, and S15, the effective number of blocks and the nominal levels of Table S16, the deadline-discard and fallback shares of Table S11, the overhead decomposition and the hard-deadline condition of Corollary 1, the memory footprint of Table S18, the error-growth slopes and reductions of Table III, the thermal-drift ratios of Tables IV and S21, the anchor coefficients of variation of Table S14, and the Holm-adjusted tests of Table S20.

## Figures

| Figure | File | Source |
|---|---|---|
| S1. Prediction error, fixed versus scheduled lift | `figures/TSMCfigs1.pdf` | article source |
| S2. Calibration of the composite score | `figures/TSMCfigs2.pdf` | article source |
| S3. Electrical and signal topology of the bench | `figures/TSMCfigs0.pdf` | article source |
| S4. Horizon sensitivity | `figures/TSMCfigs3.pdf` | `matlab/make_TSMCfigs3.m` |
| S5. Non-computational overhead | `figures/TSMCfigs4.pdf` | `matlab/make_TSMCfigs4.m` |
| S6. Cost of certification | `figures/TSMCfig06.pdf` | article source |

The MATLAB scripts write a full and a text-free version of each figure; see [`matlab/README.md`](matlab/README.md) for the data they use.

## Structure

```
tex/                    LaTeX source of the supplement (single source of docs/ and tables/)
docs/                   sections of the supplement as Markdown
tables/                 tableS01-S22.csv, article_tableI-IV.csv, captions.csv (captions and notes)
figures/                Figs. S1-S6 (PDF) and their PNG previews
matlab/                 scripts of Figs. S4 and S5
cakmpc_supp/
  conformal.py          split-conformal quantile (Lemma 1), block calibration (Lemma 2), composite
                        score (18)-(19) and Lemma 4, Lemma 2-ii), Clopper-Pearson, Holm correction
  bounds.py             closed-form relations of Lemma 2-ii), Theorems 1 and 2, and Section S-II
  tables.py             read access to tables/
scripts/                tex_to_docs.py, run_checks.py, calibration_example.py, build_pdf.sh
tests/                  unit tests
data/humanoid_gait/     joint-level gait data underlying the test reference
```

## Correspondence with the article

| Article | Repository |
|---|---|
| Lemma 1, Lemma 2, (9) | `cakmpc_supp/conformal.py`: `conformal_quantile`, `block_scores`, `residual_set` |
| Lemma 2-ii) | `cakmpc_supp/bounds.py`: `event_probability`; `cakmpc_supp/conformal.py`: `event_probability` |
| (18)–(19), Lemma 4 | `cakmpc_supp/conformal.py`: `raw_score`, `calibrate_composite`, `mahalanobis`, `ensemble_spread` |
| (11)–(14), Algorithm S1, Theorems 1 and 2 | Section S-IV, Table S5; `cakmpc_supp/bounds.py` |
| Table II, Section VI-D | Section S-VI, Tables S11, S12, S18; `tables/article_tableII.csv` |
| Tables I, III, IV | `tables/article_tableI.csv`, `article_tableIII.csv`, `article_tableIV.csv`; Tables S13, S20–S22 |

## Data

The repository contains the quantities reported in the article and the supplement, together with the humanoid gait data in `data/humanoid_gait/`. The raw bench logs are not included.

## Citation

See [`CITATION.cff`](CITATION.cff).

## License

Code: MIT License ([`LICENSE`](LICENSE)). Documents, tables, figures, and data: CC BY 4.0 ([`LICENSE-docs`](LICENSE-docs)).
