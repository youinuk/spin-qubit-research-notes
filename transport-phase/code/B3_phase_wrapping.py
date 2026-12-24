"""B-3 example of the principal phase, winding and family gauge."""

import numpy as np


def wrap(theta):
    return (np.asarray(theta) + np.pi) % (2 * np.pi) - np.pi


def winding(theta):
    return np.rint((np.asarray(theta) - wrap(theta)) / (2 * np.pi)).astype(int)


def relative_to_anchor(values, anchor):
    values = np.asarray(values)
    return values - values[anchor]


def example_targets():
    return np.array([np.pi - 0.0264 + 0.04, 7.0, 11.0])


def main():
    z = example_targets()
    phi = wrap(z)
    k = winding(z)

    # The first-route-zero convention for this candidate.
    k_relative = relative_to_anchor(k, 0)
    z_shift = phi + 2 * np.pi * k_relative
    anchor = np.argmin(np.abs(phi))
    assert np.allclose(wrap(z_shift - z), 0.0)
    assert np.allclose(relative_to_anchor(z, anchor), relative_to_anchor(z_shift, anchor))
    print(phi, k, k_relative, anchor)
    print(relative_to_anchor(z, anchor), relative_to_anchor(z_shift, anchor))

    A_train = np.array([1.0, 2.0])
    assert np.allclose(wrap(2 * np.pi * A_train), 0.0)
    assert np.isclose(abs(wrap(2 * np.pi * 1.5)), np.pi)


if __name__ == "__main__":
    main()
