# S-III. Baselines and Test Protocol

Table S4 gives the baseline settings. All constrained methods use the $\pm$60 A peak limit, the same slew limit and termination tolerance, and $N_p = 12$, $N_c = 6$ except $B_{3}$; the 16.5 A continuous rating is enforced by the $I^2t$ protection of the drive and is not a constraint of (13). Hyperparameters of the baselines and of CA-KMPC ($\alpha$, $N_d$, the thresholds 0.9 and 1.1, $Q_e$, and $R$) were selected by nested validation on conditions excluded from the tests. Table S9 collects the design parameters of CA-KMPC.

*Electrical and signal topology:* Fig. S3 details the electrical and signal topology of the dual-servo bench shown in Fig. 4 of the article. The joint under test (tested EM-LA) is driven by an external motor driver, and the opposing servo motor, driven by an Inovance drive, forms the 2 kW loading axis. The load cell in the load path, the laser displacement sensor on the carriage, and the PT100 thermometers on the actuator housing are sampled through the analog and digital inputs of an EtherCAT input/output expansion module; the CTC-100 current sensor provides an auxiliary current measurement that no controller uses. A soft PLC on an isolated core of the control computer acts as the EtherCAT master of both drives and the module, and the control algorithm on the PC exchanges measurements and current commands with the master through shared memory. Every measurement and every command of a control cycle therefore passes through one 1 kHz EtherCAT cycle, and the bench latencies of Table II in the article, measured from sampling to completion of the EtherCAT transfer, cover this entire path.

*Soft emergency stop:* A trial diverges when $|e_1|>0.3\,x_{\mathrm{range}}$ or $|e_2|>0.5\,v_{\mathrm{range}}$ (0.05 relative margin), $x_{\mathrm{range}}$, $v_{\mathrm{range}}$ being the peak-to-peak excursions of the reference; these thresholds define $\mathcal{E}_{\mathrm{op}}$. The soft emergency stop disables the drive of the joint under test, and the loading axis unloads at its maximum rate.

*Added noise (mismatch tests):* variances $5\times10^{-14}$ m$^2$, $3\times10^{-7}$ m$^2$/s$^2$, 25 N$^2$, 0.01 A$^2$, and 0.01 °C$^2$ (position, velocity, force, current, temperature).

*Tuning of $B_{7}$:* Validation grades $\{2,10,18\}\%$ with five realizations each, disjoint from the tests; a grid $(\omega_o,\omega_c)\in\{60,120,240,400\}\times\{20,40,80\}$ rad/s, then $b_0\times\{0.7,1.4\}$ for the two best pairs; objective: median RMSE, configurations with a divergence inadmissible. $(240,20)$ reached 24.3 μm, against 24.5 μm for $(120,40)$.

*Cross-session check:* $B_{1}$, $B_{2}$, $B_{3}$, and $B_{5}$ were measured in a separate session on the same bench. In the paired session, the means of CA-KMPC, $B_{4}$, and $B_{6}$ at 0%, 8%, and 20% mismatch reproduced the values of the separate session within 21%, 16%, and 5%, below the acceptance threshold of 30%.

*Supervisor and start-up:* buffer of 2000 samples; hysteresis $\pm 0.1$ about $\nu = 1$; dwell $N_d = 20$. Phase 1 holds $M_{1}$ for 500 ms (about $26\tau_{\mathrm{sys}}$) and requires 200 consecutive samples in $\Omega_{\mathrm{in}}$; Phase 2 fills a window of $\max(1.5\tau_{\mathrm{sys}},30\ \text{ms}) = 30$ ms; Phase 3 checks that the score stayed below the threshold over it.

*Thermal protocol:* 2.5 kN preload applied at 25 °C; heating to 60 °C in 120 s; feedforward and $B_{8}$ model temperatures frozen at 25 °C; trials start after at least 65 min of natural cooling.

*Thermal ramp with a working temperature channel (Table S21):* As $R_{3}$, but with the feedforward temperature and the model temperature of $B_{8}$ equal to the measured housing temperature. Three configurations run in three alternating rounds with randomized order within a round; trials start at a housing temperature of at most 25.5 °C (measured maximum 25.2 °C) after forced-air cooling.

*Reference:* The reference is derived from joint-level gait data of a humanoid platform driven by linear joints. The dominant frequency components and amplitudes of the knee and ankle actuator strokes are rescaled to the stroke and velocity range of the joint under test, which gives the 0.2–0.8 Hz content and the 55 mm excursion. The gait data are in the repository (folder data/humanoid_gait).

*Organization of the trials:* $R_{1}$ and $R_{c}$ trials last 25 s, and $R_{2}$ and $R_{3}$ trials 120 s. $R_{2}$ trials run at most three in a row, followed by a 10 min cool-down without load. Within a session, the methods alternate within each regime or level. The housing temperature enters the scheduling vector and is logged in every cycle, including the start of each trial.

*Plant-side perturbations (Table S20):* On $R_{c}$, the loading axis adds a force corresponding to 10% and 20% more inertia, 20% and 40% more viscous damping, and 20% and 40% more direction-dependent friction. The added force is removed from the force signal supplied to the feedforward and to all controllers, so that it acts as an unmodeled change of the plant; it tracked its target within 6.5%–16.5%. The realization order is randomized, and the Holm correction runs over the five comparisons of each level.

*Rate-bound stress test (Table S15):* (A) Spikes of $+1$ and $+2$ kN, 30 ms wide and every 2 s, are superimposed on a 1 kN preload at the maximum slew of the loading axis, whose force loop is slew-limited to 1.15 kN/ms on command, while the joint tracks the $R_{c}$ reference; a run without spikes serves as anchor. (B) Jumps of $2\bar\Delta_{\vartheta,1}$ and $4\bar\Delta_{\vartheta,1}$ in $\bar F_{\mathrm{ext}}$ and $\bar F_N$, held for 20 ms, are injected into the force signal that forms $\vartheta$, but not into the feedforward or the clearance compensation. Five trials of 25 s per level, with the complete admission test (20) and the fallback watchdog active.

*Fallback watchdog:* The soft emergency stop is also entered when the fallback has been applied in more than $m_{\max} = 50$ consecutive cycles, about $2.6\tau_{\mathrm{sys}}$. The watchdog was tested by injected solver stalls, in which the QP result is discarded and the policy disabled for $L\in\{10,30,49,51,100\}$ cycles, ten times per level on $R_{c}$ (Table S11): it did not act for $L\le 49$ and acted at $m = 51$ in all 20 stalls with $L\ge 51$; every stop was completed without a limit violation.

*Fault injection:* Five fault classes are emulated by software in the signal chain of the bench, 20 times each and with the complete admission test: encoder overspeed, excessive encoder following error, motor stall, a one-sample step disturbance of the force signal of 0.1 times the rated force, and an unexpected drive-protection event.

*Session records:* Between the sessions of Table III, Table I, and Tables S20 and S13, the bench was not disassembled, relubricated, or fitted with other sensors. The laboratory temperature ranged from 15 to 25 °C across the sessions, and the housing temperature at trial start was 24.5–25.5 °C. Each session began with an anchor run whose RMSE and optimizer share were compared with ranges fixed beforehand; Table S14 lists the anchors measured in more than one session.

**Table S4. Baseline Configurations**

| Method | Model / law | Key settings | Data |
|---|---|---|---|
| $B_{1}$ adaptive PID | PID $+$ $\sigma$-modification | $K_{p0} = 2000(1+k_a)$, $K_i = 100$, $K_d = 50$, $\gamma = 4000$ | S |
| $B_{2}$ tube MPC | Koopman lift $+$ tube | $Q = \mathrm{diag}(4\mathrm{e}6,4\mathrm{e}3)$, $R = 0.05$, 36 A reserved | S |
| $B_{3}$ online KMPC | 12-D lift $+$ projected RLS | $N_p = 15$, $N_c = 8$, $R = 2.0$, $\lambda = 0.98$ | S |
| $B_{4}$ bilinear KMPC | bilinear EDMD, 11-D; successive linearization | $R = 2.0$ | P |
| $B_{5}$ deep KMPC | 25 Gaussian RBF features | $R = 2.0$ | S |
| $B_{6}$ Koopman-LQR | pretrained 12-D $(A_K,B_K)$; Riccati | $Q = \mathrm{diag}(2000,500,\ldots)$, $R = 2.0$ | P |
| $B_{7}$ ADRC | linear ESO $+$ PD | $\omega_o = 240$, $\omega_c = 20$ rad/s, nominal $b_0$ | P |
| $B_{8}$ NMPC | Table S2 model; SQP-RTI | same $Q_e$, $R$ | P |
| $B_{9}$ offset-free | 2nd order $+$ input disturbance; QP | observer bandwidth 120 rad/s | P |
| CA-KMPC | 17-D lift; certified QP $+$ triggering | $\alpha = 0.05$, $N_d = 20$, $T^{\mathrm{dl}}_{\mathrm{qp}} = 650\,\mu\mathrm{s}$, $m_{\max} = 50$ | P |

*S: separate session on the same bench (cross-session check below); P: paired session.*

**Table S9. Design Parameters of CA-KMPC**

| Parameter | Value |
|---|---|
| sampling period $T_s$; horizons $N_p$, $N_c$ | 1 ms; 12, 6 |
| weights $Q_e$, $R$ | $\mathrm{diag}(2000, 500)$, 2.0 |
| calibration level $\alpha$; gate thresholds | 0.05; 0.9 (enter), 1.1 (leave) |
| dwell $N_d$; score buffer | 20 cycles; 2000 samples |
| QP deadline $T^{\mathrm{dl}}_{\mathrm{qp}}$; watchdog $m_{\max}$ | 650 μs; 50 cycles |
| deployed solver | dual PGS on the condensed QP, cap 5000 iterations, tolerance 1 mA |
| policy ensemble | five networks 15-64-32-16-1 |
| start-up | $M_{1}$ for 500 ms, 200 samples in $\Omega_{\mathrm{in}}$, 30 ms score window |
| RLS forgetting factor $\lambda_f$; update interval $N_u$ | 0.9998; 185 samples |
| excitation threshold $\epsilon_{\mathrm{exc}}$; update budget $\bar b_G$ | $10^{-3}$; $\beta = 0.008$ |
| policy training data | about $9.8\times10^4$ decimated samples, 25–45 °C, 0 to $\pm$3 kN, both directions |
| real-time threads | soft PLC: isolated core, priority 95; control: isolated core, SCHED_FIFO 90; RLS and (A1)–(A4): third isolated core |

**Table S14. Anchors Measured in More Than One Session**

| Anchor | Paired | Separate | E2 | E3 | CV |
|---|---|---|---|---|---|
| CA-KMPC, nominal $R_{c}$ RMSE (μm) | 3.8 | 3.31 | 3.9 | 3.6 | 7.1% |
| $B_{4}$ (μm) | 2.3 | — | — | 2.6 | 8.7% |
| $B_{6}$ (μm) | 3.8 | — | — | 3.6 | 3.8% |
| $B_{7}$ (μm) | 4.2 | — | — | 4.7 | 7.9% |
| $B_{8}$ (μm) | 3.9 | — | — | 4.3 | 6.9% |
| $B_{9}$ (μm) | 5.2 | — | — | 5.2 | 0% |
| $R_{1}$ forced-optimizer mean latency (μs) | 617.4 | — | 619.5 | — | 0.24% |

*E2, E3: further sessions on the same bench. The session of the rate-bound stress test began with an anchor on the preloaded $R_{c}$ reference (4.0 μm, optimizer share 6.9%), within ranges fixed beforehand.*

**Table S15. Rate-Bound Stress Test**

| Level | max. $\Delta\bar F_{\mathrm{ext}}$ | residual outside $\mathcal{W}$ | QP infeas. near events | longest $m$ / recovery | peak $\vert e_1\vert $ () | RMSE () |
|---|---|---|---|---|---|---|
| anchor | — | — | — | — | — | 4.0 |
| spike $+1$ kN | 0.95 | 0 / 337 blocks | — | 6 / — | 18.2 | 4.9 |
| spike $+2$ kN | 1.08 | 3 / 337 blocks | — | 13 / — | 27.5 | 6.2 |
| jump $2\bar\Delta_{\vartheta,1}$ | 2.8 | 19 / 12 cycles | 0.65% | 10 / 5 | 12.9 | 4.4 |
| jump $4\bar\Delta_{\vartheta,1}$ | 5.6 | 23 / 16 cycles | 3.8% | 11 / 7 | 18.6 | 4.9 |

*Jumps: injected values; residual outside $\mathcal{W}$ per event in the context / error coordinates. Recovery: cycles from the end of the fallback run to the first feasible, timely QP. Optimizer share: anchor 6.9%, $+1$ kN 7.6%, $+2$ kN 20.6%. $+2$ kN spikes: 0.89% of blocks outside $\mathcal{W}$ (95% interval 0.18%–2.6%) against the calibrated 0.18%. No late command, limit violation, or watchdog stop occurred.*

![Fig. S3](../figures/TSMCfigs0.png)

**Fig. S3.** Electrical and signal topology of the dual-servo bench in Fig. 4 of the article (Section S-III). Red: control signal flow from the PC-side algorithm through the PLC EtherCAT master to the motor driver of the joint under test. Blue: signals of the force, displacement, and temperature sensors to the analog and digital inputs of the EtherCAT input/output expansion module. Light blue: EtherCAT bus linking the two drives, the expansion module, and the master; the PC-side algorithm and the soft PLC master, on an isolated core of the same computer, exchange data through shared memory. The CTC-100 auxiliary current sensor is not used by any controller.
