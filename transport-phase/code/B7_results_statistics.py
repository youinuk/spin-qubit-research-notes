"""B-7 arithmetic checks on reported paired counts, with a synthetic RMSE example."""

from dataclasses import dataclass

import numpy as np
from scipy.stats import binomtest

from B3_phase_wrapping import wrap


@dataclass(frozen=True)
class PairedCounts:
    both_pass: int
    b: int  # First passes, second fails.
    c: int  # First fails, second passes.
    both_fail: int

    @property
    def pairs(self):
        return self.both_pass + self.b + self.c + self.both_fail

    @property
    def discordant(self):
        return self.b + self.c

    @property
    def failures(self):
        return self.c + self.both_fail, self.b + self.both_fail


E3_PAIRED = PairedCounts(29, 1, 12, 6)
REPORTED_DISCORDANCE = ((0, 5), (1, 12), (1, 17), (0, 22), (2, 0), (1, 10), (0, 16))
SYNTHETIC_ERRORS = (0.10, -0.20, 0.15, 0.65)


def exact_mcnemar(b, c):
    """Condition on b+c discordant pairs. With zero discordance it is undefined."""
    if b < 0 or c < 0:
        raise ValueError("Discordant counts must be nonnegative")
    if b + c == 0:
        return None
    return binomtest(c, b + c, 0.5, alternative="two-sided").pvalue


def circular_rmse(errors_rad):
    return np.sqrt(np.mean(wrap(errors_rad)**2))


def main():
    for b, c in REPORTED_DISCORDANCE:
        print(b, c, exact_mcnemar(b, c))


if __name__ == "__main__":
    main()
