# S-VII. Supervisor Statistics and Ablations

*Switching and clearance traversals:* Table S17 compares the triggered runs with the forced-optimizer runs of the same session. Mode switches occur 5.6, 6.4, and 22.8 times per second on $R_{1}$, $R_{c}$, and $R_{2}$, 32.7% of them caused by admission failures or deadline expiries. The 99th percentile of $|\Delta i_q|$ at switching instants is 1.6 times that at other instants, the energy of $i_q$ above 100 Hz is 1.1 times that under the forced optimizer on $R_{1}$ and $R_{2}$, and the spectral peak between 200 and 500 Hz differs by 0.21 dB. In the 20 ms windows around force-path reversals, $\Pr(\nu>0.9)$ is 48.7% on $R_{2}$ against 22.7% outside them, and the residual term dominates the score in 74.4% of the flagged window cycles. The optimizer cycles inside the windows amount to 0.017 and 0.104 percentage point of all cycles on $R_{2}$ and $R_{c}$ (0.063 point on $R_{2}$ for windows of $\pm$50 ms), and the RMSE inside the windows differs from that under the forced optimizer by 0.3 μm.

*Feedback configurations and ablations:* Table S13 gives the feedback configurations of Section VI-B with all metrics and the ablations of Section VI-G.

**Table S17. Switching and Clearance Traversals**

| Quantity | Value | Condition |
|---|---|---|
| mode switches per second | 5.58 / 6.4 / 22.8 | $R_{1}$ / $R_{c}$ / $R_{2}$ |
| share of switches caused by overrides | 32.7% | all regimes |
| p99 of $\vert \Delta i_q\vert $, switches / elsewhere | 1.6 | all regimes |
| $i_q$ energy $>$100 Hz, triggered / forced | 1.1 / 1.1 | $R_{1}$ / $R_{2}$ |
| spectral peak 200–500 Hz, triggered $-$ forced | 0.21 dB | all regimes |
| cycles at the slew limit | 0.06% | all regimes |
| $\Pr(\nu>0.9)$ inside / outside reversal windows | 48.7% / 22.7% | $R_{2}$ |
| flagged window cycles dominated by the residual | 74.4% | $R_{2}$, $R_{c}$ |
| window optimizer cycles, share of all cycles | 0.017 / 0.104 pp | $R_{2}$ / $R_{c}$ |
| window RMSE, triggered $-$ forced | 0.3 | $R_{2}$, $R_{c}$ |

**Table S13. Feedback Configurations and Ablations**

| Configuration | RMSE (SD), $R_{1}$ / $R_{c}$ | $e_{95}$, $R_{1}$ / $R_{c}$ | max, $R_{1}$ / $R_{c}$ | Note |
|---|---|---|---|---|
| **(a) Feedback configurations, one session, $n = 8$ (Section VI-B)** |  |  |  |  |
| feedforward only | 542 (205) / 436 (189) | 779 / 682 | 794 / 721 | no feedback |
| feedforward $+$ fixed PD | 6.5 (2.1) / 6.1 (1.8) | 15.3 / 13.9 | 18.7 / 16.3 | optimizer share 4.7% / 4.5% |
| CA-KMPC without network | 6.7 (2.4) / 5.8 (1.6) | 14.4 / 12.6 | 17.2 / 15.8 | policy $= K_bz^e$; share 10.8% / 5.1% |
| CA-KMPC, single network | 5.6 (1.5) / 4.7 (1.3) | 11.7 / 9.8 | 16.2 / 12.9 | share 7.4% / 7.1% |
| CA-KMPC (same session) | 4.4 (1.0) / 3.9 (0.8) | 10.3 / 8.2 | 13.8 / 11.4 | share 5.8% / 6.6% |
| **(b) Ablations (Section VI-G)** |  |  |  |  |
| without physics-guided products ($R_{c}$) | 3.31 $\to$ 4.99 μm nominal; 94.82 $\to$ 116.98 μm at 20% mismatch |  |  |  |
| error-only 8-D lift ($R_{c}$) | 3.01 μm nominal (3.5 against 3.8 μm in the paired session); 134.27 μm at 20% |  |  |  |
| without start-up protocol | about 169 spurious switches; spectral radius about 1.22 before projection; $+0.92\,\mu\mathrm{m}$ |  |  |  |
| $\tanh$ instead of hard clip of the policy | $+0.96\,\mu\mathrm{m}$ |  |  |  |
| without fallback (in distribution) | $+0.46\,\mu\mathrm{m}$ |  |  |  |
| unseen Lissajous and star references | without noise all within 5–6 μm; with noise CA-KMPC $+4.7\%$, $B_{1}$ $+17\%$, $B_{2}$ $+30\%$, $B_{3}$ diverged on the star |  |  |  |
