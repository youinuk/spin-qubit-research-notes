"""B-2 educational measurement with the phase angle phi minus alpha."""

import numpy as np
from scipy.optimize import minimize_scalar
from scipy.special import xlogy


def ramsey_probability(phi, alpha, a=0.5, b=0.35):
    return a + b * np.cos(np.asarray(phi) - alpha)


def quadrature_phase(k, n):
    """Use cells ordered as 0, pi/2, pi, 3pi/2 in the minus-alpha convention."""
    q = np.asarray(k) / n
    C = q[0] - q[2]
    S = q[1] - q[3]
    return np.arctan2(S, C)


def count_nll(phi, alpha, a, b, n, k):
    p = ramsey_probability(phi, alpha, a, b)
    return -np.sum(xlogy(k, p) + xlogy(n - k, 1 - p))


def main():
    alpha = np.arange(4) * np.pi / 2
    a, b = 0.5, 0.35
    phi_true = 0.8
    n = np.full(4, 1000)  # Accepted shots per analysis phase
    p_true = ramsey_probability(phi_true, alpha, a, b)
    k = np.rint(n * p_true).astype(int)  # Rounded expected counts
    phi_quad = quadrature_phase(k, n)

    def nll(phi):
        return count_nll(phi, alpha, a, b, n, k)

    fit = minimize_scalar(nll, bounds=(-np.pi, np.pi), method="bounded")
    print(k, phi_quad, fit.x)
    assert abs(phi_quad - phi_true) < 0.002
    assert np.isclose(nll(phi_true), nll(phi_true + 2 * np.pi))


if __name__ == "__main__":
    main()
