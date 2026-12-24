"""B-6 likelihood example and a new educational beam-to-ridge fit."""

import argparse
from dataclasses import dataclass
from itertools import product

import numpy as np
from scipy.optimize import OptimizeResult, minimize

from B5_beam_search import beam_search, difference_matrix

READOUT_CENTER = 0.3858272448979184
READOUT_AMPLITUDE = 0.1610013531531465
ANALYSIS_PHASES = np.arange(4) * np.pi / 2
OPTIMIZER_OPTIONS = {"maxiter": 400, "ftol": 1e-10, "gtol": 1e-6}
SCALE_BOUNDS = (0.0, 12.0)
CORRECTION_BOUNDS = (-2.0, 2.0)


def readout_probability(phases, alpha=ANALYSIS_PHASES):
    """Use B-6's plus-alpha convention, with phi0 fixed to zero."""
    return READOUT_CENTER + READOUT_AMPLITUDE * np.cos(np.asarray(phases)[..., None] + alpha)


def count_nll(phases, n, k):
    p = readout_probability(phases)
    return -np.sum(k * np.log(p) + (n - k) * np.log1p(-p))


def scalar_example():
    A = np.array([1., 1.7])
    n = 1000
    k = np.rint(n * readout_probability(0.8 * A)).astype(int)

    def objective(beta):
        return count_nll(beta[0] * A, n, k)

    starts = (0.3, 4., 7., 10.)
    fits = [
        minimize(objective, [start], method="L-BFGS-B",
                 bounds=[SCALE_BOUNDS], options=OPTIMIZER_OPTIONS)
        for start in starts
    ]
    return objective, list(zip(starts, fits))


def ridge_objective(beta, X, n, k, lambda_ridge):
    """Return count NLL plus lambda times the square of the correction."""
    return count_nll(X @ beta, n, k) + lambda_ridge * beta[1]**2


def fit_ridge(X, n, k, initial, lambda_ridge):
    if not np.isfinite(lambda_ridge) or lambda_ridge < 0:
        raise ValueError("Ridge strength must be finite and nonnegative")
    return minimize(
        ridge_objective, initial, args=(X, n, k, lambda_ridge),
        method="L-BFGS-B", bounds=[SCALE_BOUNDS, CORRECTION_BOUNDS],
        options=OPTIMIZER_OPTIONS,
    )


@dataclass(frozen=True)
class RidgeFit:
    pair: tuple[int, int]
    initial: np.ndarray
    fit: OptimizeResult


def ridge_beam_example(lambda_ridge=5.0):
    """Generate fixed rounded counts, build starts, then fit the original cells.

    The design shares one scale and one correction across two synthetic families.
    The differenced problem is used only for the starting value.
    """
    if not np.isfinite(lambda_ridge) or lambda_ridge < 0:
        raise ValueError("Ridge strength must be finite and nonnegative")
    x_nm = np.array([0., 10., 20., 30.])
    long_response = np.array([3.6, 6.2, 8.8, 11.4])
    short_response = np.array([1.2, 2.1, 3.0, 3.9])
    correction = np.array([0., 0.2, 0.55, 1.0])
    X = np.column_stack((np.r_[long_response, short_response], np.tile(correction, 2)))
    n = 1000
    k = np.rint(n * readout_probability(X @ np.array([0.8, 0.3]))).astype(int)
    q = k / n
    wrapped = np.arctan2(q[:, 3] - q[:, 1], q[:, 0] - q[:, 2]).reshape(2, x_nm.size)
    anchors = np.argmin(np.abs(wrapped), axis=1)
    D = difference_matrix((x_nm.size, x_nm.size), anchors)
    pools = [beam_search(x_nm, y, width=2, max_winding=3)[-1] for y in wrapped]
    augmented_X = np.vstack((D @ X, [[0., np.sqrt(lambda_ridge)]]))

    fits = []
    for (i, long_branch), (j, short_branch) in product(enumerate(pools[0]), enumerate(pools[1])):
        y = np.r_[long_branch.phases, short_branch.phases]
        initial = np.linalg.lstsq(augmented_X, np.r_[D @ y, 0.], rcond=None)[0]
        initial = np.clip(initial, [SCALE_BOUNDS[0], CORRECTION_BOUNDS[0]],
                          [SCALE_BOUNDS[1], CORRECTION_BOUNDS[1]])
        fits.append(RidgeFit((i, j), initial, fit_ridge(X, n, k, initial, lambda_ridge)))
    return fits


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--extended", action="store_true", help="also run the new beam-to-ridge example")
    args = parser.parse_args()
    _, fits = scalar_example()
    for start, res in fits:
        print(start, res.x[0], res.fun, res.success)

    if args.extended:
        print("New educational example: candidate pair, start, fit, penalized NLL, success")
        for row in ridge_beam_example():
            print(row.pair, row.initial, row.fit.x, row.fit.fun, row.fit.success)


if __name__ == "__main__":
    main()
