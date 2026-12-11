"""Recompute the arithmetic relations reported in the supplement and the article.

    python scripts/run_checks.py

Every tabulated input is first located in the exported table that reports it
(tables/*.csv, generated from the LaTeX sources by scripts/tex_to_docs.py);
the relation is then recomputed and compared with the reported value. Counts
that the supplement reports only as shares are taken from the bench logs and
marked as such. Each line prints PASS or FAIL; the exit status is non-zero if
any check fails.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from cakmpc_supp import bounds as B        # noqa: E402
from cakmpc_supp import conformal as CF    # noqa: E402
from cakmpc_supp import tables as TB       # noqa: E402

RESULTS = []


def check(name, value, reported, tol):
    ok = abs(value - reported) <= tol
    RESULTS.append(ok)
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {value:.6g} (reported {reported:.6g})")


def check_true(name, condition, detail=""):
    RESULTS.append(bool(condition))
    print(f"{'PASS' if condition else 'FAIL'}  {name}{(' ' + detail) if detail else ''}")


def cite(key, *fragments):
    """Assert that the inputs of a check are the values printed in table `key`."""
    for f in fragments:
        ok = TB.contains(key, f)
        RESULTS.append(ok)
        if not ok:
            print(f"FAIL  '{f}' not found in Table {key}")


def section(title):
    print(f"\n{title}")


# --------------------------------------------------------------------------
section("Joint and measurement chain (Tables S2, S6)")
cite("S2", "33.6", "1779", "18.9", "107", "15.9")
check("tau_sys = M / (B_v + sigma_2) (ms)", 1e3 * 33.6 / 1779, 18.9, 0.05)
check("direction bias interval, 15.9 % of 107 N (N)", 0.159 * 107, 17, 0.5)
cite("S6", "0.046")
check("encoder resolution, 6 mm lead / 2^17 counts (um)", 6e3 / 2 ** 17, 0.046, 5e-4)
check("block length in units of tau_sys", 0.37 / 18.9e-3, 20, 0.5)
check("watchdog limit m_max = 50 cycles in units of tau_sys", 50e-3 / 18.9e-3, 2.6, 0.05)

# --------------------------------------------------------------------------
section("Input budgets and certificate (Table S5)")
cite("S5", "60 / 39.21 / 18", "18.56", "1.462, 5.395, 6.086, 7.068", "7.368, 7.908, 8.147")
check("u_ff + u_fb (A), at most u = 60 A", 39.21 + 18, 57.21, 1e-9)
check_true("transmitted current cannot saturate", 39.21 + 18 <= 60)
check("amplitude margin u_fb - sigma_11 (A)", 18 - 7.068, 10.93, 0.005)
check("slew margin rho - sigma_12 - sigma_11 (A)", 18.56 - 7.368 - 7.068, 4.12, 0.005)
cite("S9", "2.0")
cite("S5", "33.9")
check("terminal term of gamma_f, lambda_max(R) * 4.12^2", B.gamma_f_terminal_term(2.0, 4.12), 33.9, 0.06)
check("margins after the 0.6 A residual of capped PGS iterates, amplitude (A)", 10.93 - 0.6, 10.33, 1e-9)
check("margins after the 0.6 A residual of capped PGS iterates, slew (A)", 4.12 - 0.6, 3.52, 1e-9)
cite("S5", "1.79", "559 / 279", "1.0067")
check("calibrated level 1/(n_b + 1)", B.level(559), 1.79e-3, 5e-6)
for duration, reported in ((25, 0.88), (120, 0.42)):
    print(f"      {duration} s: N_b = {B.blocks_covering(duration)} blocks")
    check(f"Lemma 2-ii), probability of the calibrated event over {duration} s",
          B.event_probability(duration), reported, 5e-3)
cite("S5", "3.1", "5.1", "3.4", "889", "1.41, 1.78, 2.71, 5.54")
C0, KAPPA, JB, A2 = 5.1e4, 3.1e4, 3.4e4, 1.0
J24 = B.bound_24(C0, KAPPA, A2)
for m, reported in ((2, 1.41), (4, 1.78), (11, 2.71), (50, 5.54)):
    j = B.j_bar(m, C0, KAPPA, JB, A2)
    check(f"bound (25) in position, m = {m} (mm)", B.position_bound(j, J24, 889) / 1e3, reported, 0.006)
check("J_bar_50", B.j_bar(50, C0, KAPPA, JB, A2), 3.18e6, 0.005e6)
m_stop = ((16.5e3 / 889) ** 2 * J24 - C0 - KAPPA) / (2 * KAPPA)
check("fallback run m at which (25) equals the 16.5 mm stop threshold", m_stop, 454, 0.5)
print(f"      first integer m with a bound above 16.5 mm: {B.runs_to_reach(16.5e3, J24, 889, C0, KAPPA)}")
check_true("certified sets inside E_op (Remark 3)", max(0.06, 0.03, 0.14, 0.12) < 1)

# --------------------------------------------------------------------------
section("Scheduling set (Table S7)")
cite("S7", "[-0.14,1.14]", "1.400", "1.34", "1.08", "686.9", "732.5")
check("temperature at T_bar = -0.14 (degC)", 25 + 35 * -0.14, 20.1, 0.05)
check("temperature at T_bar = 1.14 (degC)", 25 + 35 * 1.14, 64.9, 0.05)
check_true("largest per-sample load change in R2 below the bound", 1.34 <= 1.400)
check_true("largest per-sample load change under spikes below the bound", 1.08 <= 1.400)
check("triangular set, reduction of the replayed p99.9", 1 - 686.9 / 732.5, 0.062, 5e-4)

# --------------------------------------------------------------------------
section("Confidence score (Tables S5, S8)")
cite("S8", "12 217 / 12 217 / 12 216 / 12 216", "4.20% (3.10%–5.54%)")
check("second calibration half, sum of the strata", 12217 + 12217 + 12216 + 12216, 48866, 0)
k_held, n_held = 47, 1120               # held-out set: exceedances / samples
lo, hi = CF.clopper_pearson(k_held, n_held)
check("held-out flag rate (%)", 100 * k_held / n_held, 4.20, 0.005)
check("held-out flag rate, lower 95 % limit (%)", 100 * lo, 3.10, 0.005)
check("held-out flag rate, upper 95 % limit (%)", 100 * hi, 5.54, 0.005)

# --------------------------------------------------------------------------
section("Closed-loop audit of the residual set (Table S10)")
audit = {"R_{1}": (0, 544, "0 (0–0.68)"), "R_{c}": (1, 544, "0.18 (0.005–1.02)"),
         "R_{2}": (5, 2600, "0.19 (0.06–0.45)"), "R_{3}": (2, 1625, "0.12 (0.015–0.44)"),
         "all regimes": (8, 5313, "0.15 (0.07–0.30)"), "mismatch 20%": (1, 1360, "0.07 (0.002–0.41)")}
for name, (k, n, printed) in audit.items():
    cite("S10", f"{k} / {n}", printed)
    lo, hi = CF.clopper_pearson(k, n)
    s_lo, s_hi = printed.split("(")[1].rstrip(")").split("–")
    p_lo, p_hi = float(s_lo), float(s_hi)
    half = lambda t: 0.5 * 10 ** -(len(t.split(".")[1]) if "." in t else 0) + 1e-9   # half of the last printed digit
    ok = abs(100 * lo - p_lo) <= half(s_lo) and abs(100 * hi - p_hi) <= half(s_hi)
    RESULTS.append(ok)
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {k}/{n}, Clopper-Pearson [{100 * lo:.3f}, {100 * hi:.3f}] % "
          f"(reported {p_lo}-{p_hi} %)")
check("blocks over R1, Rc, R2, R3", 544 + 544 + 2600 + 1625, 5313, 0)
check("blocks outside W over R1, Rc, R2, R3", 0 + 1 + 5 + 2, 8, 0)

# --------------------------------------------------------------------------
section("Serial correlation (Table S16)")
cite("S16", "0.16", "0.74 s / 279", "1.48 s / 139", "0.36%", "0.71%", "405")
check("effective calibration blocks n_b (1 - rho)/(1 + rho)", B.effective_blocks(559, 0.16), 405, 0.5)
check("nominal level with the effective blocks (%)", 100 / (B.effective_blocks(559, 0.16) + 1), 0.25, 0.005)
check("nominal level, 0.74 s blocks (%)", 100 * B.level(279), 0.36, 0.005)
check("nominal level, 1.48 s blocks (%)", 100 * B.level(139), 0.71, 0.005)

# --------------------------------------------------------------------------
section("Rate-bound stress test (Table S15)")
cite("S15", "3 / 337 blocks", "0.89%", "0.18%–2.6%")
lo, hi = CF.clopper_pearson(3, 337)
check("+2 kN spikes, blocks outside W (%)", 100 * 3 / 337, 0.89, 0.005)
check("+2 kN spikes, lower 95 % limit (%)", 100 * lo, 0.18, 0.005)
check("+2 kN spikes, upper 95 % limit (%)", 100 * hi, 2.6, 0.05)

# --------------------------------------------------------------------------
section("Timing (Table II of the article, Tables S11, S12, S18)")
cite("II", "732.5", "742.8", "619.5", "319.8")
check("p99.9 with X_f as a share of T_s (%)", 732.5 / 10, 73.3, 0.05)
check("p99.9, active terminal constraint, as a share of T_s (%)", 742.8 / 10, 74.3, 0.05)
check("R1 mean-latency reduction by triggering (%)", 100 * (1 - 319.8 / 619.5), 48, 0.5)
check("replay instances failing the 1 mA criterion (%)", 100 * 69 / 2e5, 0.035, 5.1e-4)
# bench logs: cycles, optimizer cycles, deadline discards, infeasible discards
logs = {"R_{1}": (1_000_000, 57975, 56, 0), "R_{c}": (200_000, 13427, 2582, 32),
        "R_{2}": (960_000, 241866, 41423, 907)}
cite("S11", "0.10% / 19.2% / 17.1%", "0.0056% / 1.31% / 4.41%")
for (regime, (cyc, opt, dl, inf)), rep_dl, rep_fb in zip(logs.items(), (0.10, 19.2, 17.1), (0.0056, 1.31, 4.41)):
    check(f"{regime}: deadline discards, share of optimizer cycles (%)", 100 * dl / opt, rep_dl, 0.05)
    check(f"{regime}: fallback cycles, share of all cycles (%)", 100 * (dl + inf) / cyc, rep_fb, 0.005 if rep_fb > 0.01 else 5e-5)
cite("S11", "input 112 / 171 / 198", "lifting and $\\nu$ 27 / 49 / 57", "output 65 / 76 / 83", "204 / 227 / 235")
check("non-computational overhead = input + lifting and score + output, mean (us)", 112 + 27 + 65, 204, 0)
check_true("Corollary 1 on the bench: T_qp_dl + largest overhead <= T_s", 650 + 235 <= 1000, "(650 + 235 us)")
overhead_ii = TB.numbers(TB.row("II", "Bench, $R_{1}$: non-computational overhead")[1])[-1]
check("Table II overhead row equals Table S11 (mean, us)", overhead_ii, 204, 0.05)
margins = [TB.numbers(r[1])[0] for r in TB.rows("S12")[1:5]]
rmse = [TB.numbers(r[4])[0] for r in TB.rows("S12")[1:5]]
n_p = [8, 12, 16, 20]
best = min((n for n, mg in zip(n_p, margins) if mg > 0), key=lambda n: rmse[n_p.index(n)])
check("horizon with the lowest simulated RMSE among those with a positive margin", best, 12, 0)
cite("S18", "5544", "3060", "3021", "1530", "18 245", "6522", "151.7", "166", "567.7")
elements = [5544, 3060, 3021, 1530, 18245, 6522]
check("memory estimate, single precision (kB)", sum(4 * e for e in elements) / 1e3, 151.7, 0.05)
check("memory measured from the linker map (kB)", 24 + 15 + 13 + 6 + 80 + 28, 166, 0)
check("period left by the policy path at p99.9 (us)", 1000 - 567.7, 430, 5)

# --------------------------------------------------------------------------
section("Mismatch, thermal drift, anchors (Tables III, IV of the article; S14, S20, S21)")
t3 = {r[0]: TB.numbers(" ".join(r[1:8])) for r in TB.rows("III")[1:]}
grades = np.array([0, 0.04, 0.08, 0.12, 0.16, 0.20])
for name, vals in t3.items():
    med, slope = np.array(vals[:6]), vals[6]
    check(f"least-squares slope of the medians, {name}", np.polyfit(grades, med, 1)[0], slope, 0.6)
ca20 = t3["CA-KMPC"][5]
for name, reported in (("Koopman-LQR", 43), ("ADRC", 55), ("bilinear", 60), ("physics NMPC", 67), ("offset-free", 71)):
    key = next(k for k in t3 if name in k)
    check(f"20 % mismatch, median below {key} (%)", 100 * (1 - ca20 / t3[key][5]), reported, 0.5)
check("slope ratio, B6 / CA-KMPC", t3[next(k for k in t3 if "LQR" in k)][6] / t3["CA-KMPC"][6], 1.6, 0.05)
check("slope ratio, B4 / CA-KMPC", t3[next(k for k in t3 if "bilinear" in k)][6] / t3["CA-KMPC"][6], 2.6, 0.05)
cite("IV", "13.9 (6.9)", "14.7 (8.4)", "19.4 (12.1)", "23.6 (12.7)", "25.1 (14.6)")
for base, reported in ((19.4, 28), (23.6, 41), (25.1, 45)):
    check(f"thermal drift, mean below the baseline at {base} um (%)", 100 * (1 - 13.9 / base), reported, 0.5)
check("thermal drift, adaptation off vs B6", 14.7 / 23.6, 0.62, 0.005)
check("thermal drift, reduction by adaptation (%)", 100 * (1 - 13.9 / 14.7), 5.4, 0.05)
cite("S21", "5.6 (1.0)", "6.8 (1.5)", "7.5 (1.9)")
check("working temperature channel, reduction by adaptation (%)", 100 * (1 - 5.6 / 6.8), 18, 0.5)
check("working temperature channel, CA-KMPC / B8", 5.6 / 7.5, 0.75, 0.005)
check("frozen channel, CA-KMPC / B8", 13.9 / 19.4, 0.72, 0.005)
anchors = {"CA-KMPC": ([3.8, 3.31, 3.9, 3.6], 7.1), "B4": ([2.3, 2.6], 8.7), "B6": ([3.8, 3.6], 3.8),
           "B7": ([4.2, 4.7], 7.9), "B8": ([3.9, 4.3], 6.9), "B9": ([5.2, 5.2], 0.0),
           "latency": ([617.4, 619.5], 0.24)}
for name, (vals, cv) in anchors.items():
    v = np.array(vals)
    check(f"anchor coefficient of variation, {name} (%)", 100 * v.std(ddof=1) / v.mean(), cv, 0.051 if cv >= 1 else 0.0051)
t20 = TB.rows("S20")
levels = t20[2:]
check_true("plant-side perturbations: CA-KMPC lowest median at every perturbed level",
           all(TB.numbers(r[2])[0] == min(TB.numbers(" ".join(r[2:]))) for r in levels))
check("plant-side, Holm-adjusted p of five exact one-sided Wilcoxon tests at p = 2/256",
      max(CF.holm([2 / 256] * 5)), 0.039, 5e-4)

print(f"\n{sum(RESULTS)} of {len(RESULTS)} checks passed.")
sys.exit(0 if all(RESULTS) else 1)
