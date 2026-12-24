"""B-5 original least-squares example and a reconstructed teaching beam search."""

import argparse
from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class Candidate:
    phases: tuple[float, ...]
    score: float


def beam_search(x_nm, wrapped_rad, *, width, max_winding):
    """Return ranked prefixes after each step, fixing the first winding to zero.

    Implements the recurrence described in B-5 for one small ordered family.
    An empty stage exposes infeasibility instead of silently applying a fallback.
    """
    x = np.asarray(x_nm, dtype=float)
    y = np.asarray(wrapped_rad, dtype=float)
    if x.ndim != 1 or x.shape != y.shape or x.size == 0:
        raise ValueError("Use nonempty, matching vectors of endpoints and phases")
    spacing = np.diff(x)
    if not np.isfinite(x).all() or not np.isfinite(y).all() or np.any(spacing <= 0):
        raise ValueError("Endpoints must be finite and increasing, and phases finite")
    if width < 1 or max_winding < -2:
        raise ValueError("Use a positive beam width and a nonempty winding range")
    windings = np.arange(-2, max_winding + 1)
    stages = [(Candidate((float(y[0]),), 0.0),)]

    for i, dx in enumerate(spacing, start=1):
        expanded = []
        options = y[i] + 2 * np.pi * windings
        for prefix in stages[-1]:
            last = prefix.phases[-1]
            feasible = options[options >= last - 0.10]
            slopes = (feasible - last) / dx
            if i == 1:
                costs = 1e-4 * slopes**2
            else:
                previous_slope = (last - prefix.phases[-2]) / spacing[i - 2]
                costs = (slopes - previous_slope)**2
            expanded.extend(
                Candidate((*prefix.phases, float(phase)), prefix.score + float(cost))
                for phase, cost in zip(feasible, costs)
            )
        # Stable sorting keeps the parent rank and low winding first on exact ties.
        expanded.sort(key=lambda candidate: candidate.score)
        stages.append(tuple(expanded[:width]))
    return tuple(stages)


def difference_matrix(family_sizes, anchors):
    """Build D so each non-anchor row subtracts its own family's anchor row."""
    pairs = list(zip(family_sizes, anchors, strict=True))
    total = sum(size for size, _ in pairs)
    if total == 0 or any(not 0 <= anchor < size for size, anchor in pairs):
        raise ValueError("Each nonempty family needs a valid local anchor index")
    eye = np.eye(total)
    rows = []
    start = 0
    for size, anchor in pairs:
        rows.extend(
            eye[start + i] - eye[start + anchor]
            for i in range(size)
            if i != anchor
        )
        start += size
    return np.array(rows).reshape(-1, total)


def offset_fits(X, y, D):
    absolute = np.linalg.lstsq(X, y, rcond=None)[0]
    differenced = np.linalg.lstsq(D @ X, D @ y, rcond=None)[0]
    return absolute, differenced


def beam_example():
    x = np.array([0.0, 10.0, 20.0, 30.0])
    y = np.array([2.9, -1.3, 0.8, 2.9])
    return x, y, beam_search(x, y, width=2, max_winding=3)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--extended", action="store_true", help="also run the reconstructed beam example")
    args = parser.parse_args()
    X = np.array([[1., 0.], [2., 0.], [0., 1.], [0., 2.]])
    y = np.array([1., 2., 0.5, 1.])
    y_shift = y + np.repeat([2 * np.pi, -2 * np.pi], 2)
    D = difference_matrix((2, 2), (0, 0))
    for target in [y, y_shift]:
        absolute, differenced = offset_fits(X, target, D)
        print(absolute, differenced)

    if args.extended:
        print("Reconstructed example: ranked beam prefixes")
        _, _, stages = beam_example()
        for step, candidates in enumerate(stages, start=1):
            for rank, candidate in enumerate(candidates, start=1):
                print(step, rank, np.array(candidate.phases), f"{candidate.score:.10g}")


if __name__ == "__main__":
    main()
