"""End-to-end example of the calibrations of Lemma 2 and (18)-(19).

The example runs on synthetic exchangeable data so that it is self-contained;
replace the generators below by your own residuals and score components.

    python scripts/calibration_example.py
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from cakmpc_supp import conformal as CF  # noqa: E402

rng = np.random.default_rng(2026)

# ---------------------------------------------------------------- Lemma 2
BLOCK = 370                      # 0.37 s at 1 kHz
N_Z = 17                         # lifted coordinates
scales = np.linspace(0.01, 0.9, N_Z)


def residual_blocks(n_blocks):
    # AR(1) residuals: serially correlated within a block, exchangeable between blocks
    w = np.zeros((n_blocks * BLOCK, N_Z))
    e = rng.standard_normal(w.shape) * scales
    for k in range(1, w.shape[0]):
        w[k] = 0.8 * w[k - 1] + e[k]
    return CF.split_into_blocks(w, BLOCK)


scale_set, cal_set, held_set = residual_blocks(559), residual_blocks(559), residual_blocks(279)
w_hat = CF.scale_vector(scale_set)
q_w, half_widths = CF.residual_set(cal_set, w_hat)
inside, total = CF.coverage(held_set, half_widths)
print("Residual set (Lemma 2)")
print(f"  calibration blocks n_b = {cal_set.shape[0]}, level 1/(n_b+1) = {1 / (cal_set.shape[0] + 1):.2e}")
print(f"  q_w = {q_w:.4f}; held-out coverage {inside} of {total} blocks")
print(f"  Lemma 2-ii), 25 s trial (68 blocks): P >= {CF.event_probability(68, cal_set.shape[0]):.3f}")

# ---------------------------------------------------------------- (18)-(19)
ALPHA = 0.05


def score_components(n):
    d_m = np.sqrt(rng.chisquare(19, n))                     # Mahalanobis distance
    rho = np.abs(rng.standard_normal(n)) * 0.02             # one-step residual
    outputs = rng.standard_normal((5, n)) * 0.3             # five network outputs
    return d_m, rho, CF.ensemble_spread(outputs)


first, second, held = score_components(48866), score_components(48866), score_components(1120)
scales_nu = tuple(np.quantile(c, 0.95) for c in first)     # scales fixed on the first half
q_nu = CF.calibrate_composite(second, scales_nu, ALPHA)
k = int(np.sum(CF.raw_score(*held, scales_nu) > q_nu))
lo, hi = CF.clopper_pearson(k, held[0].size)
print("Composite score (Lemma 4)")
print(f"  alpha = {ALPHA}, n = {second[0].size}, q_nu = {q_nu:.4f}")
print(f"  held-out exceedance {k}/{held[0].size} = {100 * k / held[0].size:.2f} % "
      f"(95 % CI {100 * lo:.2f}-{100 * hi:.2f} %)")
