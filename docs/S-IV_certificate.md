# S-IV. Offline Design and Certificate Constants

Algorithm S1 summarizes the offline design, and Table S5 lists the constants of the deployed model.

*Certificate checks:* (i) Coverage: all 279 held-out blocks lie in $\mathcal{W}$. (ii) Positivity of the tightened bounds: $\bar u_{\mathrm{fb}}-\sigma_{N_p-1} = 10.93$ A and $\bar\rho-\sigma_{N_p}-\sigma_{N_p-1} = 4.12$ A, so that (13d), (13e), (14b), and (14c) leave nonempty admissible ranges. (iii) Coupling: $A_{ce}$ and $B_c$ enter the certificate through $\bar\delta_c$ in (22c) alone. (iv) Current budget: $\bar u_{\mathrm{ff}}+\bar u_{\mathrm{fb}} = 57.21$ A $\le\bar u = 60$ A, so that the transmitted current never saturates.

*Margins:* Each $\mathcal{E}_i$ is a symmetric polytope obtained from the images of $\mathcal{E}_{i-1}$ under the 16 vertex closed-loop matrices and from the box $\mathcal{B}_\Delta$; each increment $\sigma_{i+1}-\sigma_i = h_{\mathcal{E}_i}(K_b^{\top})$ is the value of one linear program over the vertices of $\mathcal{E}_i$. Because $\mathcal{W}^e$ is a box, $\sigma_1 = h_{\mathcal{W}^e}(K_b^{\top}) = \sum_{j=1}^{8}|K_{b,j}|\,q_w\hat w_j$, the same quantity that tightens the admission test (20)(iii).

*Coupling bound:* $\bar d$ is attained at a pair of vertices of $\Theta$ and $\mathcal{Z}^c$ ($16\times 2^9$ evaluations), because $\|A_{ec}(\vartheta)c\|_P$ is convex in each argument.

*Context-prediction change $\bar\delta_c$:* $\eta_i := \tilde z^c_{i|k+1}-z^c_{i+1|k}$ obeys $\eta_0 = w^c_k$ and $\eta_{i+1} = A_{cc}(\hat\vartheta')\eta_i+(A_{ce}(\hat\vartheta')+B_c(\hat\vartheta')K_b)\epsilon_i+\Delta^c_i$. The vector $\bar\delta_c$ is the elementwise smaller of the extent of $\mathcal{Z}^c$ and the bound obtained by propagating this recursion over $N_p$ steps with $\epsilon_i\in\mathcal{E}_i$; the context feedback $A_{ce}$, $B_c$ (Table S5) enters the certificate through this bound alone.

*Lipschitz constant $L_J$:* With predictions and inputs stacked in $y$, (13a) is $y^{\top}Hy$ and $|q(y+\delta)-q(y)|\le\|H\|(2\bar y+\|\delta\|)\|\delta\|$ for $\|y\|\le\bar y$; $\|\delta\|$ is bounded through $\epsilon_i\in\mathcal{E}_i$ and $|K_b\epsilon_i|\le\sigma_{i+1}-\sigma_i$.

*Constants $a_2$ and $c_0$:* With $J_{\max}$ the largest value of (13a) over the feasible set and $e_s>0$, $J^{\star}_k\le J_{\max}\le(J_{\max}/(\lambda_{\min}(Q_e)e_s^2))\|e_k\|^2_{Q_e}$ if $\|e_k\|\ge e_s$, and $J^{\star}_k\le c_0(e_s)$ otherwise; hence $a_2 := \max\{1,J_{\max}/(\lambda_{\min}(Q_e)e_s^2)\}$, $c_0 := c_0(e_s)$, with $e_s$ minimizing (24). Using $\|z^e_{i|k}\|_P\le\lambda^i\|x\|_P+\bar d(1-\lambda^i)/(1-\lambda)$ and $Q_b\preceq P$, $c_0$ is of order $N_p\bar d^{\,2}/(1-\lambda)^2$ and vanishes as $\bar d\to 0$. $J_b$ is the maximum of (13a) under the backup sequence over $\Omega_b$, the previews, and $\mathcal{Z}^c$, attained at vertices.

*Constants of the bounds:* With the terminal slew bound of (14c), the terminal term of $\gamma_f$ is 33.9. Table S5 gives $\kappa = 3.1\times10^4$, $a_2 = 1$, $c_0 = 5.1\times10^4$, and $J_b = 3.4\times10^4$. In position units, (24) corresponds to $|e_1|\le889\,\mu\mathrm{m}$. With $a_2 = 1$, $\bar J_m = c_0+\kappa+2m\kappa$, so that (25) gives 1.41, 1.78, and 2.71 mm for the longest observed runs $m = 2$, 4, and 11 and 5.54 mm for $m = m_{\max} = 50$ ($\bar J_{50} = 3.18\times10^6$); the stop threshold of 16.5 mm would be reached only at $m = 454$.

*Previewed context:* The coordinates $s_v$ and $\bar a$ of the predicted context are taken from the reference preview at every prediction step rather than propagated by $A_{cc}$, so that $\bar\delta_c$ vanishes in these coordinates.

*Estimated load:* Test (20)(ii) evaluates $d_k = A_{ec}(\vartheta_k)z^c_k$ at the measured $\vartheta_k$. Evaluating the coupling at the 16 vertices, $A_{ec,v}z^c_k$, covers a load known only within $\Theta$ at 1152 additional multiply–accumulate operations; the deployed test uses the measured value.

*Prediction horizon:* $N_p = 12$ (12 ms) is shorter than the time constant of the joint (18.9 ms). For $N_p\in\{8,12,16,20\}$, the tightening, $\mathcal{X}_f$, and the QP were recomputed (Table S12, Fig. S4): $N_p = 20$ leaves a negative amplitude margin; $N_p = 16$ reduces the margin to 3.4 A and raises the 99.9th-percentile solve time to 849.6 μs; $N_p = 8$ solves fastest but tracks worse in simulation (4.1 μm); among the feasible horizons, $N_p = 12$ gives the lowest simulated error (3.6 μm).

*Vertex-dependent terminal ingredients:* Vertex matrices $P_v$ that satisfy the conditions of [49] for all ordered pairs of vertices, valid under arbitrary switching, give with the same $K_b$ a contraction factor of 0.9828 instead of 0.9901 and a $\kappa$ lower by 11.8%. The terminal weight in (13a) then becomes $P(\hat\vartheta_{N_p|k})$, fixed during each solve, so that (13) remains a QP, whereas the terminal set and the stored slacks become vertex-dependent. For $p$ affine scheduling channels, the common-$P$ condition comprises $2^p$ LMIs and the pairwise conditions $4^p$. With synthetic channels of the size of the identified ones (five realizations per $p$), the common-$P$ SDP took 6.7, 68.8, and 249.3 s for $p = 4$, 6, and 8; a common $P$ existed for every realization at $p = 6$ but not for the worst realization at $p = 8$, and for the deployed model it ceases to exist when $\Theta$ is enlarged by a factor of 1.72 (Table S19). The pairwise conditions were not evaluated at $p = 8$, where they comprise $4^8 = 65\,536$ LMIs.

**Algorithm S1. Offline Design of the Certified Predictive Layer**

1. Identify $G$ by (7)–(8); apply the spectral scaling.
2. Calibrate $\mathcal{W}$ by Lemma 2 on 0.37 s blocks; compute $\mathcal{D}$ and $\bar d$.
3. Solve (11) for $P$, $K_b$, $Q_b$; compute $\lambda$ by (12a).
4. Compute $\mathcal{B}_\Delta$ (Lemma 3) and $\mathcal{E}_i$, $\mathcal{C}_i$, $\sigma_i$ by (12b); verify that the bounds in (13d)–(13e) and (14b)–(14c) are positive.
5. Compute $\mathcal{X}_f$ satisfying (14) by backward recursion on the 16 vertex models.
6. Compute $\Omega_{\mathrm{in}}\subset\Omega_2\subset\Omega_b$, verify Condition 1, and compute $J_b$.
7. Store the slacks of (14), $\mathcal{W}$, $\bar d$, and $\mathcal{B}_\Delta$ for test (A4).

**Table S5. Constants of the Certificate (Deployed Model)**

| Quantity | Symbol | Value |
|---|---|---|
| **Residual set (Lemma 2)** |  |  |
| Calibration / held-out blocks (0.37 s) | $n_b$ / — | 559 / 279 |
| Quantile / level | $q_w$ / $1/(n_b+1)$ | 1.0067 / $1.79\times10^{-3}$ |
| Held-out coverage | — | 279 of 279 blocks |
| Half-widths, error coordinates 1–8 | $q_w\hat w_{1:8}$ | 0.0294, 0.0091, 0.0303, 0.0017, 0.0148, 0.0032, 0.0062, 0.0147 |
| Half-widths, context coordinates 9–17 | $q_w\hat w_{9:17}$ | 0.863, 0.558, 0.039, 0.040, 0.025, 0.120, 0.026, 0.867, 0.699 |
| Largest error-block residual | $\max\Vert w^e\Vert $ | 0.0485 |
| **Model and terminal ingredients** |  |  |
| Contraction factor / largest vertex spectral radius | $\lambda$ / $\max_v\rho(A_{\mathrm{cl},v})$ | 0.9901 / 0.9802 |
| Feedback-gain norm | $\Vert K_b\Vert $ | 36.25 |
| Scheduling rate / coupling bound | $\bar\Delta_{\vartheta,j}$ (all $j$) / $\bar d$ | 1.400 / 0.0468 |
| Coupling norms | $\Vert A_{ce}\Vert _F$ / $\Vert B_c\Vert $ / $\Vert A_{ec}\Vert _F$ | 3.98 / 0.0244 / 0.44 |
| Margins (A) | $\sigma_1$, $\sigma_6$, $\sigma_8$, $\sigma_{11}$ | 1.462, 5.395, 6.086, 7.068 |
| Margins (A) | $\sigma_{12}$, $\sigma_{14}$, $\sigma_{15}$ | 7.368, 7.908, 8.147 |
| Facets of $\mathcal{X}_f$ / $\Omega_b$ | — | 616 / 340 |
| Backward-recursion steps | $j^{*}$ | 307 |
| QP inequality rows without / with $\mathcal{X}_f$ | — | 30 / 646 |
| **Input budgets** |  |  |
| Current limit / feedforward bound / feedback budget (A) | $\bar u$ / $\bar u_{\mathrm{ff}}$ / $\bar u_{\mathrm{fb}}$ | 60 / 39.21 / 18 |
| Slew limit (A per sample) | $\bar\rho$ | 18.56 |
| **Confidence score (Lemma 4)** |  |  |
| Level / calibration size / quantile | $\alpha$ / $n$ / $q_\nu$ | 0.05 / 48 866 / 1.4222 |
| Exceedance, calibration / held-out | — | 4.997% / 4.20% (3.10%–5.54%) |
| **Constants of the bounds (Theorems 1 and 2)** |  |  |
| Terminal term of $\gamma_f$ | $\lambda_{\max}(R)(\bar\rho-\sigma_{N_p}-\sigma_{N_p-1})^2$ | 33.9 |
| Constants | $\kappa$ / $a_2$ / $c_0$ / $J_b$ | $3.1\times10^4$ / 1 / $5.1\times10^4$ / $3.4\times10^4$ |
| Bound (24) in position | $\vert e_1\vert $ | 889 μm |
| Bound (25) in position, $m = 2, 4, 11, 50$ | $\vert e_1\vert $ | 1.41, 1.78, 2.71, 5.54 mm |
| **Set inclusion (Remark 3)** |  |  |
| On $\mathcal{X}_f$ | $\vert e_1\vert /\bar e_1$, $\vert e_2\vert /\bar e_2$ | 0.06, 0.03 |
| On $\Omega_b$ | $\vert e_1\vert /\bar e_1$, $\vert e_2\vert /\bar e_2$ | 0.14, 0.12 |

*Half-widths and residual norms in the normalized lifted coordinates of Section S-II.*

**Table S12. Prediction Horizon and Reduced Terminal Constraints**

| $N_p$ | margin (A) | facets of $\mathcal{X}_f$ | replay p99.9 (μs) | sim. $R_{c}$ RMSE (μm) |
|---|---|---|---|---|
| 8 | 12.1 | 502 | 463.5 | 4.1 |
| 12 (deployed) | 10.93 | 616 | 732.5 | 3.6 |
| 16 | 3.4 | 683 | 849.6 | 4.3 |
| 20 | $-2.7$ | 792 | 1109.4 | 4.7 |
| 12, reduced constraints | 10.93 | 616 (checked) | 608 | — |

*Reduced constraints (threshold $\tau = 2.2\times10^{-4}$): mean solve time 331.0 $\to$ 286 μs, re-solve rate 12.2%. End-to-end latency, mean / p99.9: reduced constraints with $M_{1}$ in every cycle 362.7 / 663.1 μs (replay estimate), triggering alone 319.8 / 855.6 μs (bench), both 331.8 / 638.5 μs (replay estimate).*

**Table S19. Vertex-Dependent Terminal Ingredients and Scaling**

| Quantity | Value |
|---|---|
| contraction factor, common $P$ (deployed) | 0.9901 |
| contraction factor, vertex-dependent $P_v$ | 0.9828 |
| change of $\kappa$, vertex-dependent vs. common | $-11.8\%$ |
| $p = 4$ (16 vertices): common-$P$ SDP time | 6.7 s |
| $p = 6$ (64 vertices): common $P$ exists / SDP time | yes, 5 of 5 / 68.8 s |
| $p = 8$ (256 vertices): common $P$ exists / SDP time | no (worst of 5) / 249.3 s |
| enlargement of $\Theta$ at which a common $P$ ceases to exist | 1.72 |
| pairwise conditions at $p = 8$ | not evaluated (65 536 LMIs) |

![Fig. S4](../figures/TSMCfigs3.png)

**Fig. S4.** Horizon sensitivity for $N_p\in\{8,12,16,20\}$ (Section S-IV, Table S12). (a) Amplitude margin $\bar u_{\mathrm{fb}}-\sigma_{N_p-1}$; (b) facets of $\mathcal{X}_f$; light bars: infeasible horizon. (c) Exceedance curves of the replayed solve time; circles: 99.9th percentiles; dashed: $T^{\mathrm{dl}}_{\mathrm{qp}}$; dotted: $T_s$. (d) Simulated $R_{c}$ RMSE over ten noise realizations; squares and bars: mean $\pm$ SD.
