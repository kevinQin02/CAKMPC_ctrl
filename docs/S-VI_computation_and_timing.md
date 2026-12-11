# S-VI. Computation and Timing

*Solver and scheduling:* The deployed solver is a dual projected Gauss–Seidel method on the condensed QP with an iteration cap of 5000 and a termination tolerance of 1 mA; condensation runs outside the timed segment, and each solver uses its own constraint handling, warm start, locked frequency, and the compiler flags of Table S9. The background RLS update and the tests (A1)–(A4) run on a third isolated core under SCHED_FIFO, and an accepted model is handed over through a double buffer at a cycle boundary; one RLS step takes 6.7–9.1 μs and the tests of one update 3–6 ms. Capped PGS iterates had constraint residuals of up to 0.6 A in 0.42%–0.56% of the optimizer cycles; the limit check kept them within the limits, and tightening (13d)–(13e) by this residual still leaves margins of 10.33 and 3.52 A. The non-computational overhead, 204 μs on average, is dominated by the input transfer through the soft PLC on an isolated core (112 μs; Table S11, Fig. S5).

*Replay and bench:* The replayed instances of Table II are the optimizer cycles of triggered runs, solved in their recorded order, so that each warm start spans the intervening policy cycles; the replay times only the data update and the solve, on an idle isolated core at locked frequency. The forced-optimizer bench runs solve every cycle, most of them easy, with a warm start from the preceding cycle. The replay tail is therefore heavier than that of the forced-optimizer bench runs (732.5 against 673.8 μs at the 99.9th percentile, the latter including overhead), whereas the QP inside the full control cycle takes longer on average than in the replay (412 against 302 μs on $R_{1}$ instances). The first optimizer cycle after a policy run starts from a weaker warm start (531 μs on average), which makes the triggered maximum exceed the forced one. Terminal constraints are active in 22%, 45%, and 61% of the $R_{1}$, $R_{c}$, and $R_{2}$ instances, where a constraint counts as active when its multiplier in the reference solution exceeds $10^{-9}$; $R_{1}$ instances replay with a 99.9th percentile of 687.6 μs. Solutions deviating by more than 1 mA from a long-double reference solution are excluded: 69 of $2\times10^5$ PGS instances (0.035%), with a 99.9th-percentile solve time of 265 μs; including them leaves the 99.9th percentile at 732.5 μs.

*Fallback runs:* QP results later than $T^{\mathrm{dl}}_{\mathrm{qp}}$ were discarded in 0.10%, 19.2%, and 17.1% of the optimizer cycles on $R_{1}$, $R_{c}$, and $R_{2}$, so that 0.0056%, 1.31%, and 4.41% of all cycles used the fallback; the longest runs were $m = 2$, 4, and 11, and a feasible, timely QP returned within 1, 3, and 7 cycles (Table S11).

*Reduced terminal constraints:* Loading into the QP only the facets of $\mathcal{X}_f$ whose slack at the terminal state of the held sequence is below a threshold, checking all 616 facets at the solution, and re-solving with any violated facet added keeps (13f) exact. On the logged instances, this lowers the mean solve time from 331.0 to 286 μs and the 99.9th percentile from 732.5 to 608 μs, at a re-solve rate of 12.2% (Table S12).

*Microcontroller:* On an STM32H743 (Cortex-M7, 480 MHz, 1 MB on-chip RAM, 2 MB flash; arm-none-eabi-gcc, -O3, single precision), the certified layer occupies 166 kB (Table S18). Lifting and score, the ensemble, the complete admission test, and the fallback take 31.4, 86.3, 338.6, and 1.4 μs on average, and the policy path takes 568 μs at the 99.9th percentile, which leaves about 430 μs of the period. The certified QP takes 6.86 ms on average and 15.0 ms at the 99.9th percentile on $10^4$ replayed $R_{c}$/$R_{2}$ instances, about 16 periods; single and double precision differ by at most 0.94 mA. On such hardware, a late QP result is discarded, the controller applies admitted policy commands or the fallback, and the watchdog bounds the fallback runs, so that Theorem 2 still applies. For the optimizer to contribute, it must run on a central computer or be solved over several periods from a predicted state; the latter requires a tightening that accounts for the solve delay.

**Table S11. Fallback Runs, Watchdog, and Overhead**

| Quantity | Value |
|---|---|
| deadline discards, share of optimizer cycles | 0.10% / 19.2% / 17.1% ($R_{1}$ / $R_{c}$ / $R_{2}$) |
| fallback cycles, share of all cycles | 0.0056% / 1.31% / 4.41% |
| longest fallback run $m$ / recovery (cycles) | 2 / 1, 4 / 3, 11 / 7 |
| longest fallback run, all logged experiments | 18 (controller-side mismatch sweep) |
| longest run: plant-side / thermal / fault injection / stress test | 8 / 5 / 11 / 13 |
| injected stalls, $L = 10$ / 30 / 49 | no stop; peak $\vert e_1\vert $ 8.6 / 10.3 / 10.9 μm |
| injected stalls, $L = 51$ / 100 | stop in 10 / 10 cases at $m = 51$, no limit violation |
| held sequence feasible during stalls | 100% of stall cycles |
| overhead stages, mean / p99.9 / max (μs) | input 112 / 171 / 198; lifting and $\nu$ 27 / 49 / 57; test 63 / 113 / 121; output 65 / 76 / 83 |
| non-computational overhead, mean / p99.9 / max | 204 / 227 / 235 μs |
| QP in $M_{1}$ cycles; first $M_{1}$ cycle after a policy run | mean 412 / 531 μs |

**Table S18. Memory and Timing on the Microcontroller**

| Item | Elements | Estimate (kB) | Measured (kB) |
|---|---|---|---|
| $\mathcal{X}_f$ (616 facets $\times$ 9) | 5544 | 22.2 | 24 |
| $\Omega_b$ (340 facets $\times$ 9) | 3060 | 12.2 | 15 |
| $\Omega_2$, $\Omega_{\mathrm{in}}$ | 3021 | 12.1 | 13 |
| scheduled model $G$ | 1530 | 6.1 | 6 |
| five networks | 18 245 | 73.0 | 80 |
| QP workspace | 6522 | 26.1 | 28 |
| total | — | 151.7 | 166 |
| *Timing, mean (p99.9)* | *microcontroller / desktop* |  |  |
| lifting $+$ score $\nu$ | 31.4  / 27 |  |  |
| five-network ensemble | 86.3  / 26.5 |  |  |
| complete admission test (20) | 338.6  / 63 |  |  |
| fallback first element | 1.4  / — |  |  |
| policy path, p99.9 | 567.7  / — |  |  |
| QP with $\mathcal{X}_f$ (PGS) | 6.86 (15.05) ms / 331.0 (732.5) |  |  |

*Single precision; estimate from element counts, measurement from the linker map; $\ge 10^4$ runs per timing. Maximum single- vs. double-precision difference: 0.943 mA.*

![Fig. S5](../figures/TSMCfigs4.png)

**Fig. S5.** Non-computational overhead of one control cycle on the desktop computer, $R_{1}$, triggered operation with the complete admission test (Section S-VI, Table S11). (a) Stage times over 300 cycles around the largest input transfer; dashed: 99.9th percentile of the sum. (b) Exceedance curves of the stages and of their sum; circles: 99.9th percentiles. (c) Mean decomposition; line and cross: 99.9th percentile and maximum of the sum.
