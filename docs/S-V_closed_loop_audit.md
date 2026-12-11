# S-V. Closed-Loop Audit of the Residual Set

The closed-loop one-step residuals are recomputed from the bench logs by evaluating the lifting on the logged signals with the deployed model (in $R_{3}$, with the model valid at each instant). Table S10 reports, per regime and separately for the error coordinates 1–8 and the context coordinates 9–17, the cycles and the 0.37 s blocks with residuals outside $\mathcal{W}$, with Clopper–Pearson intervals. At the 20% grade of the controller-side sweep, which lies outside the certified regime, 1 of 1360 blocks left $\mathcal{W}$. The 279 held-out blocks of Lemma 2 cannot by themselves distinguish a violation rate of $1.79\times10^{-3}$ from one of order $10^{-2}$; the closed-loop audit, with 5313 blocks, provides this resolution.

**Table S10. Closed-Loop Audit of the Residual Set**

| Regime | blocks out / blocks | share (95% CI) (%) | cycles out, error | cycles out, context |
|---|---|---|---|---|
| $R_{1}$ | 0 / 544 | 0 (0–0.68) | 0 | 0 |
| $R_{c}$ | 1 / 544 | 0.18 (0.005–1.02) | 26 | 0 |
| $R_{2}$ | 5 / 2600 | 0.19 (0.06–0.45) | 524 | 622 |
| $R_{3}$ | 2 / 1625 | 0.12 (0.015–0.44) | 334 | 465 |
| all regimes | 8 / 5313 | 0.15 (0.07–0.30) | — | — |
| mismatch 20%<sup>\*</sup> | 1 / 1360 | 0.07 (0.002–0.41) | 65 | 227 |

*Calibrated level $1/(n_b+1) = 0.18\%$. Clopper–Pearson 95% intervals. \*Controller-side sweep, outside the certified regime.*
