"""Closed-form relations of Lemma 2-ii), Theorems 1 and 2, and Section S-II.

The functions take the constants of Table S5 as arguments, so that the same
relations can be evaluated for another model or calibration.
"""

import math

BLOCK_S = 0.37           # block length of Lemma 2 (s)
N_B = 559                # calibration blocks (Table S5)


def level(n_b=N_B):
    """Calibrated level 1/(n_b + 1) of Lemma 2-i)."""
    return 1.0 / (n_b + 1.0)


def blocks_covering(duration_s, block_s=BLOCK_S):
    """N_b of Lemma 2-ii): blocks that cover an interval of the given length."""
    return math.ceil(duration_s / block_s - 1e-12)


def event_probability(duration_s, n_b=N_B, block_s=BLOCK_S):
    """Lemma 2-ii): w_k in W over the whole interval with at least this probability."""
    return 1.0 - blocks_covering(duration_s, block_s) / (n_b + 1.0)


def effective_blocks(n_b, rho1):
    """Effective number of blocks under lag-one autocorrelation rho1 (Section S-II)."""
    return n_b * (1.0 - rho1) / (1.0 + rho1)


def gamma_f_terminal_term(lambda_max_r, slew_margin):
    """Terminal term lambda_max(R) (rho_bar - sigma_Np - sigma_Np-1)^2 of gamma_f."""
    return lambda_max_r * slew_margin ** 2


def bound_24(c0, kappa, a2=1.0):
    """Ultimate bound c0 + a2 kappa of (24) on ||e||^2_Qe."""
    return c0 + a2 * kappa


def j_bar(m, c0, kappa, j_b, a2=1.0):
    """Bound J_bar_m of (25) for fallback runs of at most m cycles."""
    return max(c0 + a2 * (m + 1) * kappa, j_b + m * kappa) + m * kappa


def position_bound(j, j_ref, e1_ref):
    """|e_1| bound for a cost bound j, scaled from the reference pair (j_ref, e1_ref).

    ||e||^2_Qe <= J gives |e_1| proportional to sqrt(J); Table S5 states the
    pair (c0 + a2 kappa, 889 um) for (24).
    """
    return e1_ref * math.sqrt(j / j_ref)


def runs_to_reach(e1_target, j_ref, e1_ref, c0, kappa, a2=1.0):
    """Smallest fallback run m whose bound (25) reaches the position e1_target (a2 = 1)."""
    if a2 != 1.0:
        raise NotImplementedError
    j = j_ref * (e1_target / e1_ref) ** 2
    return math.ceil((j - c0 - kappa) / (2.0 * kappa))
