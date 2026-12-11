# S-VIII. Additional Experimental Results

*Plant-side perturbations:* Table S20 gives the plant-side tests of Section VI-E (protocol in Section S-III). CA-KMPC attains the lowest median RMSE at every perturbed level, from 4.0 to 79.8 μm, and at the two strongest levels ($n = 8$) the one-sided paired tests against each of $B_{4}$, $B_{6}$, $B_{7}$, $B_{8}$, and $B_{9}$ give $p_{\mathrm{adj}}\le 0.047$. Without perturbation, $B_{4}$ is the most accurate (2.6 against 3.6 μm), and the offset-free $B_{9}$ is the closest competitor at the viscous $+20\%$ and frictional $+40\%$ levels. No trial diverged. The emulated forces have RMS values of 0.7 and 1.4 N (inertia), 19.8 and 39.5 N (viscous damping), and 24.0 and 48.0 N (direction-dependent friction).

*Thermal ramp with a working temperature channel:* Table S21 gives the three configurations of Section VI-F. Adaptation lowers the error of CA-KMPC from 6.8 to 5.6 μm, by 18%, against 7.5 μm for $B_{8}$, a ratio of 0.75 compared with 0.72 in the frozen configuration; every accepted update keeps the largest vertex spectral radius at or below 0.9785.

*Separate-session baselines:* Table S22 gives the controller-side mismatch results of $B_{1}$, $B_{2}$, $B_{3}$, and $B_{5}$, measured in a separate session on the same bench and excluded from every ranking (cross-session anchors in Table S14).

*Cost of certification:* Fig. S6 shows the exceedance curves of the replayed QP solve times summarized in Table II.

**Table S20. Median RMSE () on $R_{c}$ Under Emulated Plant-Side Perturbations**

| Perturbation | $n$ | CA-KMPC | $B_{4}$ | $B_{6}$ | $B_{7}$ | $B_{8}$ | $B_{9}$ |
|---|---|---|---|---|---|---|---|
| none | 5 | 3.6 | **2.6** | 3.6 | 4.7 | 4.3 | 5.2 |
| inertia $+10\%$ | 5 | **4.0** | 4.3 | 4.1 | 5.6 | 5.9 | 6.8 |
| inertia $+20\%$ | 5 | **4.8** | 7.3 | 7.1 | 7.9 | 8.7 | 10.3 |
| viscous $+20\%$ | 5 | **43.1** | 91.6 | 60.7 | 97.3 | 121.4 | 57.3 |
| viscous $+40\%$ | 8 | **76.8** | 153.2 | 109.7 | 182.5 | 193.8 | 121.3 |
| friction $+20\%$ | 5 | **52.6** | 98.8 | 60.5 | 131.2 | 122.3 | 76.4 |
| friction $+40\%$ | 8 | **79.8** | 221.8 | 127.3 | 196.8 | 264.2 | 116.1 |

*Friction: direction-dependent friction. The loading axis adds the perturbation force, which is removed from the force signal of all controllers. One-sided paired Wilcoxon tests against CA-KMPC, Holm-corrected over the five comparisons of a level: viscous $+40\%$, $p_{\mathrm{adj}} = 0.039$ for every baseline; friction $+40\%$, $p_{\mathrm{adj}}\le 0.047$ for every baseline.*

**Table S21. Real Thermal Drift $R_{3}$ With a Working Temperature Channel ($n = 3$)**

| Method | RMSE mean (SD) () | max () | saturated cycles (%) |
|---|---|---|---|
| **CA-KMPC, adaptation on** | **5.6** (1.0) | **8.7** | 0.5 |
| CA-KMPC, adaptation off | 6.8 (1.5) | 9.1 | 1.7 |
| $B_{8}$ physics NMPC | 7.5 (1.9) | 10.8 | 2.1 |

*Feedforward and $B_{8}$ model temperature equal to the measured housing temperature; means without significance test.*

**Table S22. Separate-Session Baselines Under Controller-Side Model Mismatch (Mean RMSE, , on $R_{c}$)**

| Method | 0% | 4% | 8% | 12% | 16% | 20% | Slope | Div. (%) |
|---|---|---|---|---|---|---|---|---|
| $B_{5}$ deep KMPC | 4.7 | 24.3 | 48.2 | 70.7 | 95.0 | 145.9 | 672 | 0 |
| $B_{2}$ tube MPC | 5.0 | 95.0 | 214.0 | 315.9 | 444.5 | 549.7 | 2767 | 0 |
| $B_{1}$ adaptive PID | 2.9 | 85.7 | 196.3 | 302.6 | 410.5 | 504.1 | 2562 | 4.2 |
| $B_{3}$ online KMPC | 1.6 | 48.1 | 65.7 | 84.4 | 206.3 | 182.4 | — | up to 95 |

*Separate session on the same bench; reference values, not ranked. $B_{3}$: mean over surviving trials, with its divergence rate as the primary figure. Slope as in Table III.*

![Fig. S6](../figures/TSMCfig06.png)

**Fig. S6.** Cost of certification. Exceedance curves of the QP solve time (a) without and (b) with the terminal set; (c) 99.9th-percentile time as a share of the 1 ms period. Markers: measured 99th and 99.9th percentiles (Section S-VIII).
