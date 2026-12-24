"""B-4 educational projection and normalized design diagnostics."""

import numpy as np


def projection(A, F):
    return F @ np.linalg.lstsq(F, A, rcond=None)[0]


def normalized_design(A, F):
    X = np.column_stack((A, F))
    norms = np.linalg.norm(X, axis=0)
    return np.divide(X, norms, out=np.zeros_like(X, dtype=float), where=norms != 0)


def diagnostics(A, F):
    """Return relative residual, singular values, condition number and rank."""
    A = np.asarray(A, dtype=float)
    F = np.asarray(F, dtype=float)
    if A.ndim != 1 or F.ndim != 2 or F.shape[0] != A.size:
        raise ValueError("Use a profile vector and a matrix with the same number of rows")
    norm_a = np.linalg.norm(A)
    if not np.isfinite(norm_a) or norm_a == 0 or not np.isfinite(F).all():
        raise ValueError("The relative residual requires a finite, nonzero profile")
    A_perp = A - projection(A, F)
    residual = np.linalg.norm(A_perp) / norm_a
    Xn = normalized_design(A, F)
    s = np.linalg.svd(Xn, compute_uv=False)
    tolerance = s[0] * max(Xn.shape) * np.finfo(Xn.dtype).eps
    rank = int(np.count_nonzero(s > tolerance))
    condition = s[0] / s[-1] if rank == Xn.shape[1] else np.inf
    return residual, s, condition, rank


def example_designs():
    A = np.array([1.0, 0.05])
    F = np.array([[1.0], [0.0]])
    r = 0.1
    A_link = np.r_[A, r * A]
    return [
        ("long", A, F),
        ("linked", A_link, np.vstack([F, F])),
        ("scaled correction", A_link, np.vstack([F, r * F])),
    ]


def main():
    for name, a, f in example_designs():
        residual, s, condition, _ = diagnostics(a, f)
        print(name, residual, s, condition)


if __name__ == "__main__":
    main()
