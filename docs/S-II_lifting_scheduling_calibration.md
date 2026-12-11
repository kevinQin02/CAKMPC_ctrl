# S-II. Lifted State, Normalization, and Calibration Strata

Table S3 lists the lifted coordinates of (4). Each coordinate $\xi_i$ is normalized by $s_i = \kappa_i\max_{k\in\mathcal{T}_{\mathrm{tr}}}|\xi_i(x_k)|$, $\kappa_i\in[1.5,3]$, over the training set $\mathcal{T}_{\mathrm{tr}}$; $\bar F_N$ uses $F_{N0} = 1000$ N, and $s_a$, $s_{\mathrm{vel}}$ are the $R_{c}$ reference peaks (448 mm/s$^2$, 135 mm/s). The load channel is stratified into low ($|F_{\mathrm{ext}}|\le F_{N0}$) and high. For the score of Lemma 4, the training set and both calibration halves are balanced over the four $(s_v,F_{N,\mathrm{reg}})$ strata and decimated in time, which reduces the serial dependence of the samples.

*Block calibration of $\mathcal{W}$ (Lemma 2):* The thirteen identification trajectories are cut into 0.37 s blocks, stratified by the activity within each block, and split 2:2:1 into disjoint scale, calibration, and held-out sets, which gives $n_b = 559$ calibration and 279 held-out blocks. The scale vector $\hat w$ is the coordinatewise supremum over the scale set, and $q_w = 1.0067$ is the largest calibration block score, so that the level is $1/(n_b+1) = 1.79\times10^{-3}$. Closed-loop residuals are serially correlated within a block; exchangeability is therefore assumed between blocks rather than between samples. Stratification and the disjoint split support this assumption but cannot guarantee it, and Assumption 2 is accordingly stated as a calibrated event. The half-widths $q_w\hat w_j$ (Table S5) are set by deterministic events, namely the load steps of the identification data and the start-up transients.

*Serial correlation:* The one-step residuals are strongly correlated in time; the error residual has a lag-one autocorrelation of 0.87 on $R_{c}$. Lemma 2 therefore assumes exchangeability between blocks of 0.37 s, about $20\tau_{\mathrm{sys}}$, rather than between samples, and the score set of Lemma 4 is decimated by 20 samples. The block scores have lag-one autocorrelations of 0.16 on the calibration data and of 0.16, 0.22, and 0.28 on the closed-loop logs of $R_{1}$/$R_{c}$, $R_{2}$, and $R_{3}$. The calibration value corresponds to $n_b(1-\rho_1)/(1+\rho_1) = 405$ effective blocks, i.e., a nominal level of 0.25% instead of 0.18%. Merging adjacent blocks into 0.74 s and 1.48 s and recalibrating $q_w$ (1.02 for 0.74 s) gives closed-loop violation rates of 0.26% and 0.53% against nominal levels of 0.36% and 0.71% (Table S16). Under non-exchangeable data, the coverage loss of split conformal prediction is bounded by the average total-variation distance between the data and its versions with the test point swapped for a calibration point [48]; blocks long compared with the correlation time keep this distance small. A two-sample test of the calibration and held-out block scores gives $p = 0.04$, so that exchangeability of the identification blocks holds only approximately.

*Fixed versus scheduled prediction (Fig. S1):* Against the 12-D fixed lift of the Koopman baselines, the scheduled realization reduces the open-loop error from 2.84 to 2.11 μm at one step, from 34.1 to 22.6 μm at $k = N_p$, and from 83.0 to 62.8 μm in the worst case: a fixed transition law absorbs the drift into a residual that compounds along the horizon, whereas the scheduled law carries the drift in its transition matrices.

*Held-out set of the score:* The held-out set of the score is built with the same decimation and stratification as the calibration set. Its flag rate at $\alpha = 0.05$ is 4.20% (95% interval 3.10%–5.54%), compatible with Lemma 4 (Table S8, Fig. S2).

*Admissible scheduling set:* Table S7 gives the bounds of $\Theta$ and the measured scheduling rates. In the $(\bar F_{\mathrm{ext}},\bar F_N)$ plane, the admissible pairs $\bar F_N = |\bar F_{\mathrm{ext}}|$ span a triangle. Using its convex hull instead of the box reduces the vertices from 16 to 12, leaves $\lambda$ at 0.9901, lowers the largest vertex spectral radius from 0.9802 to 0.9796 and $\sigma_{N_p-1}$ from 7.068 to 7.05 A, reduces the facets of $\mathcal{X}_f$ from 616 to 564, and lowers the replayed 99.9th-percentile solve time from 732.5 to 686.9 μs. Component-wise rate bounds $\bar\Delta_{\vartheta,j}$ at the measured rates reduce $\bar b_\Delta$ by 34%, $\kappa$ by 22%, and the facets of $\mathcal{X}_f$ to 463. The deployed controller uses the box and equal bounds, for which the experiments were run.

*Bound on $\psi$:* The left inequality $\|e\|\le\|\psi(e)\|$ holds because $e$ is a sub-vector of $\psi(e)$. By $|\tanh(s)|\le|s|$, coordinates 1–4 contribute at most $2\|e\|^2$ to $\|\psi(e)\|^2$, coordinates 5–6 at most $\|e\|^2/4$, coordinate 7 at most $(e_1e_2)^2\le\|e\|^4/4\le\bar e_{\mathrm{op}}^2\|e\|^2/4$, and coordinate 8 at most $(e_1+e_2)^2/4\le\|e\|^2/2$, which gives $L_\psi^2 = 2.75+\bar e_{\mathrm{op}}^2/4$.

**Table S3. Composition of the Physics-Guided Lifted State**

| \# | Coordinate | Role |
|---|---|---|
| 1–2 | $e_1$, $e_2$ | physical tracking output |
| 3–4 | $\tanh(e_1)$, $\tanh(e_2)$ | unit-scale saturation |
| 5–6 | $\tanh(e_1/2)$, $\tanh(e_2/2)$ | mid-regime nonlinearity |
| 7 | $\tanh(e_1e_2)$ | position–velocity coupling |
| 8 | $\tanh((e_1+e_2)/2)$ | combined nonlinear error |
| 9 | $\bar F_N$ | contact-force proxy |
| 10 | $s_v$ | direction indicator |
| 11 | $\bar a = a_{\mathrm{ref}}/s_a$ | commanded acceleration |
| 12 | $\bar v = v/s_{\mathrm{vel}}$ | carriage velocity |
| 13 | $\bar F_N\, e_1$ | load-correlated error |
| 14 | $s_v\tanh(e_2)$ | direction-dependent error |
| 15 | $\tanh(e_1\bar F_N)$ | saturated load–error |
| 16 | $\bar F_N\, s_v$ | load $\times$ direction |
| 17 | $\tanh(\bar F_N)$ | saturated load |

*† Removed in the ablation without physics-guided products (Section VI-G).*

**Table S7. Scheduling Set and Measured Scheduling Rates**

| Quantity | Value | Note |
|---|---|---|
| $\bar F_{\mathrm{ext}}$ range | $[-3.3,3.3]$ | $F_{N0} = 1$ kN |
| $\bar T$ range | $[-0.14,1.14]$ | 20–65 °C |
| $\bar F_N$ range | $[0,3.3]$ | $\vert F_{\mathrm{ext}}\vert /F_{N0}$ |
| $s_v$ range | $[-1,1]$ | 16 vertices |
| rate bound $\bar\Delta_{\vartheta,j}$ | 1.400 | equal for $j = 1,2,3$ |
| loading-axis command slew limit | 1.15 kN/ms | — |
| max. per-sample change of $\bar F_{\mathrm{ext}}$, $R_{2}$ | 1.34 | 6 kN reversal in about 10 ms |
| max. per-sample change of $\bar F_{\mathrm{ext}}$, spikes | 1.08 | Table S15 |
| max. per-sample change of $\bar T$ | below channel resolution | all regimes |
| cycles outside $\Theta$ | 0 | $R_{1}$–$R_{3}$ |
| triangular set: vertices / facets of $\mathcal{X}_f$ | 12 / 564 | box: 16 / 616 |
| triangular set: replayed p99.9 | 686.9 μs | box: 732.5 μs |
| component-wise rates: $\bar b_\Delta$ / $\kappa$ / facets | $-34\%$ / $-22\%$ / 463 | not deployed |

**Table S8. Statistics of the Confidence Score**

| Quantity | Value | Condition |
|---|---|---|
| level $\alpha$ / calibration size $n$ / $q_\nu$ | 0.05 / 48 866 / 1.4222 | — |
| held-out flag rate at $\alpha$ | 4.20% (3.10%–5.54%) | held-out set |
| $\Pr(\nu>0.9)$ | 3.4% / 4.1% / 22.7% | $R_{1}$ / $R_{c}$ / $R_{2}$ |
| $\Pr(\nu>0.9)$, 20 ms reversal windows | 48.7% / 13.5% | $R_{2}$ / $R_{c}$ |
| dwell overrides: admission failure / deadline | 0.59% / 0.0056% | $R_{1}$ cycles |
| $\Pr(\nu>1)$ / $\Pr(\nu>1.1)$ | 1.6% / 0.6% | $R_{1}$ |
| $\Pr(\nu>1)$ / $\Pr(\nu>1.1)$ | 2.9% / 1.4% | $R_{c}$ |
| $\Pr(\nu>1)$ / $\Pr(\nu>1.1)$ | 13.3% / 6.5% | $R_{2}$ |
| dominant term at $\nu>1$: distance / residual / spread | 52.7% / 29.4% / 17.9% | all regimes |
| held-out rate, single term recalibrated | 4.3% / 5.6% / 4.7% | distance / residual / spread |
| calibration strata (second half) | 12 217 / 12 217 / 12 216 / 12 216 | $(s_v,\bar F_N)$ strata |

**Table S16. Serial Correlation and Block Length**

| Data | lag-1 ACF of block scores | block length / $n_b$ | $q_w$ | blocks out of $\mathcal{W}$ |
|---|---|---|---|---|
| calibration blocks | 0.16 | 0.37 s / 559 | 1.0067 | — |
| closed loop $R_{1}$/$R_{c}$ | 0.16 | 0.37 s | 1.0067 | 1 / 1088 |
| closed loop $R_{2}$ | 0.22 | 0.37 s | 1.0067 | 5 / 2600 |
| closed loop $R_{3}$ | 0.28 | 0.37 s | 1.0067 | 2 / 1625 |
| all regimes | — | 0.74 s / 279 | 1.02 | 0.26% (nominal 0.36%) |
| all regimes | — | 1.48 s / 139 | — | 0.53% (nominal 0.71%) |

*Per-sample lag-one autocorrelation of the error residual: 0.87 ($R_{c}$). Effective number of calibration blocks $n_b(1-\rho_1)/(1+\rho_1) = 405$.*

![Fig. S1](../figures/TSMCfigs1.png)

**Fig. S1.** Prediction error of the position output versus prediction step for the fixed 12-D lift and the scheduled realization (mean and worst case over validation data; Section S-II).

![Fig. S2](../figures/TSMCfigs2.png)

**Fig. S2.** Calibration of the composite score. (a) Held-out score distribution with the thresholds 0.9, 1.0, 1.1; (b) held-out flag rate versus the nominal level $\alpha$; dashed: $y = \alpha$, the guarantee of Lemma 4 (Section VI-D).
