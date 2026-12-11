# Nomenclature and Positioning

This document supplements the article “Confidence-Triggered Koopman Predictive Control With Certified Feasibility for Humanoid Joints Under Operating-Condition Drift.” Numbers without the prefix “S” refer to that article. Table S1 positions the proposed scheme against its nearest neighbors.

## Nomenclature

| Symbol | Meaning |
|---|---|
| $x$, $x_{\mathrm{out}}$ | screw-side and output position |
| $i_q$, $u_{\mathrm{ff}}$, $u$ | q-axis current, shared feedforward, feedback command |
| $F_{\mathrm{ext}}$, $F_N$, $T$ | axial load, contact force $\vert F_{\mathrm{ext}}\vert $, housing temperature |
| $e = [e_1,e_2]^{\top}$ | normalized position and velocity tracking error |
| $\vartheta$, $\Theta$ | scheduling vector $[\bar F_{\mathrm{ext}},\bar T,\bar F_N,s_v]^{\top}$ and its box |
| $\bar\Delta_{\vartheta,j}$ | bound on the per-sample change of $\vartheta_j$ (Assumption 1) |
| $z = [z^e;z^c]$ | lifted state: error block (8) and context block (9) |
| $A(\vartheta)$, $B(\vartheta)$, $G$ | scheduling-affine transition matrices and their coefficients |
| $w$, $\mathcal{W}$, $q_w$ | lifting residual, calibrated residual set, block quantile (Lemma 2) |
| $n_b$, $N_b$ | calibration blocks; blocks covering an interval (Lemma 2-ii)) |
| $P$, $K_b$, $Q_b$, $\lambda$ | common terminal weight, backup gain, decrease weight, contraction factor |
| $\mathcal{X}_f$, $\Omega_b$, $\Omega_2$, $\Omega_{\mathrm{in}}$ | terminal set, envelope, policy domain, start-up set |
| $\mathcal{E}_i$, $\mathcal{C}_i$, $\sigma_i$ | step deviation set, accumulated deviation, input margin |
| $\mathcal{B}_\Delta$, $\bar b_\Delta$ | box bounding the change of consecutive predictions (Lemma 3) |
| $\mathcal{D}$, $\bar d$ | context-coupling set and its $P$-norm bound |
| $N_p$, $N_c$ | prediction and control horizons |
| $\bar u_{\mathrm{fb}}$, $\bar\rho$ | feedback amplitude budget, slew limit |
| $M_{1}$, $M_{2}$, $M_{3}$ | optimizer, learned policy, fallback |
| $\nu$, $q_\nu$, $\alpha$ | confidence score, its quantile, calibration level (Lemma 4) |
| $N_d$ | dwell of the gate (21) |
| $T^{\mathrm{dl}}_{\mathrm{qp}}$, $m$, $m_{\max}$ | QP deadline, longest fallback run, watchdog limit |
| $\kappa$, $a_2$, $c_0$, $J_b$ | constants of the bounds (24) and (25) |
| $R_{1}$, $R_{c}$, $R_{2}$, $R_{3}$ | nominal, sinusoidal-load, load-step, and thermal regimes |
| $B_{1}$–$B_{9}$ | baselines (Table S4) |

**Table S1. Features of the Proposed Scheme and Its Nearest Neighbors**

| Method | \(a\) | \(b\) | \(c\) | \(d\) | \(e\) | \(f\) | \(g\) |
|---|---|---|---|---|---|---|---|
| Koopman MPC, fixed lift [8], [21] | × | ✓ | × | × | × | × | △ |
| Koopman tube MPC [12] | × | ✓ | △ | × | × | × | × |
| Bilinear Koopman MPC [24], [25] | ✓ | × | × | × | × | × | ✓ |
| LPV-MPC, polytopic tubes [13] | ✓ | ✓ | ✓ | × | × | × | × |
| Robust event-triggered MPC [34] | × | ✓ | ✓ | × | △ | × | × |
| Approximate MPC [32] | × | — | △ | × | × | ✓ | × |
| Physics-based NMPC [52] | ✓ | × | × | × | × | △ | ✓ |
| **Proposed** | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

*\(a\) condition-dependent predictor; (b) one convex QP per cycle; (c) certificate valid while the condition changes; (d) certificate kept under online updates; (e) computation allocated by model confidence; (f) command guaranteed in every period; (g) hardware validation. ✓: yes; △: partially; ×: no. Bracketed numbers refer to the reference list of the article.*
