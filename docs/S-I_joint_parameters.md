# S-I. Joint Parameters

Table S2 lists the parameters of model (1)–(2). Bidirectional friction sweeps separate the force–current gain, the breakaway friction, and a rig bias removed in preprocessing; D-optimal excitation sets the intervals.

*Measurement chain:* Table S6 lists the signals of the bench. The tracking error $e_1$ is the screw-side error of $x$ measured by the motor encoder; the laser sensor monitors $x_{\mathrm{out}}$, and the CTC-100 current sensor provides an auxiliary current measurement, neither of which is used by any controller. The scheduling vector and the force estimate $\hat F$ of the clearance compensation use the same low-pass-filtered load-cell signal.

*Direction bias:* The direction bias $F_{g,\mathrm{const}}$ has the widest interval of Table S2 (15.9%). In simulation with the model of Table S2, a $\pm$15.9% ($\pm$17 N) change of $F_{g,\mathrm{const}}$ changes the RMSE within $\pm$20 ms of the reversals by 4.13 μm when $s_v$ is part of the scheduling vector and by 27.38 μm when it is removed. The identification data contain 3487 reversals, and the largest normalized residual reaches the calibrated envelope both within and outside $\pm$20 ms of them, so that the disagreement between $s_v$ and $\mathop{\mathrm{sign}}(\dot x)$ is part of the residual calibrated in $\mathcal{W}$.

**Table S2. Measured and Verified Parameters of the Joint**

| Quantity | Symbol (unit) | Value | Rel. 95% CRB (%)<sup>1</sup> |
|---|---|---|---|
| Rated axial force | $F_{\mathrm{rated}}$ (kN) | 6.5 | design |
| Translational mass | $M$ (kg) | 33.6 | 2.6 |
| Joint viscous sum | $B_v+\sigma_2$ (N$\cdot$s/m) | 1779 | 8.5 |
| Translational time constant | $\tau_{\mathrm{sys}}$ (ms) | 18.9 | derived |
| Force–current gain | $K_f$ (N/A) | 109.5 | 1.3 |
| Coulomb friction, zero load | $F_c(0)$ (N) | 120 | 1.6 |
| Static friction, zero load | $F_s(0)$ (N) | 158.3 | 2.5 |
| Stribeck minimum velocity | $v_s^{\min}$ (mm/s) | 0.23 | 1.6 |
| Stribeck saturation knee | $F_N^{*}$ (N) | 512 | 8.6 |
| Stribeck saturation shift | $\Delta v_s$ (mm/s) | 4.393 | 1.6 |
| Load coupling (quadratic) | $(\alpha_{F1},\alpha_{F2})$ | (1.80, 0.111) | (2.8, 2.5) |
| Direction bias (constant) | $F_{g,\mathrm{const}}$ (N) | 107 | 15.9 |
| Force-path lost motion | $\delta(F)$ (μm) | 255 | fit $R^2=0.9998$ |
| Series contact stiffness | $\sigma_0$ (N/m) | $1.75\times10^{7}$ | 10 |
| Contact damping | $\sigma_1$ (N$\cdot$s/m) | 150 | prior |
| Thermal coupling | $\alpha_T$ (1/°C) | 0.0145 | 2.8 |
| Torque constant | $K_t$ (N$\cdot$m/A) | 0.0901 | calib. |
| Reference contact force | $F_{N0}$ (N) | 1000 | design |

*1 $1.96\sigma$ divided by the estimate; “derived”, “prior”, “calib.”, and “design”: not estimated from the identification data.*

**Table S6. Measurement Chain of the Bench**

| Signal | Sensor | Use |
|---|---|---|
| position $x$ | motor encoder, 17 bit/rev, 6 mm lead | $e_1$ for all controllers and metrics; 0.046 μm/count, 0.31 μm SD at standstill |
| output position $x_{\mathrm{out}}$ | laser displacement sensor | monitoring only |
| axial force $F_{\mathrm{ext}}$ | $\pm$20 kN load cell, low-pass filtered | $\vartheta$, $\hat F$, loading-axis control |
| housing temperature $T$ | PT100 thermometers | $\vartheta$, feedforward, trial-start check |
| current $i_q$ | drive of the joint under test | limits, logging |
| auxiliary current | CTC-100 current sensor | monitoring only |
