"""B-1 example: trapezoidal integration of a teaching Larmor profile."""

import numpy as np
from scipy.integrate import trapezoid

REFERENCE_LENGTH_NM = 77.76
REFERENCE_ONEWAY_NS = 96.0


def round_trip_phase(x_nm, f_mhz, reference_length_nm, reference_oneway_ns):
    """Return the scale, phase and duration for equal out-and-back speeds."""
    x_nm = np.asarray(x_nm, dtype=float)
    f_mhz = np.asarray(f_mhz, dtype=float)
    if x_nm.ndim != 1 or x_nm.size < 2 or f_mhz.shape != x_nm.shape:
        raise ValueError("Use matching one-dimensional position and frequency arrays")
    if not np.all(np.diff(x_nm) > 0) or not np.isfinite(f_mhz).all():
        raise ValueError("Use strictly increasing positions and finite frequencies")
    reference = np.array([reference_length_nm, reference_oneway_ns])
    if not np.isfinite(x_nm).all() or not np.isfinite(reference).all() or np.any(reference <= 0):
        raise ValueError("Use finite positions and positive reference length and time")
    speed_nm_per_ns = reference_length_nm / reference_oneway_ns
    gamma_phys = 2.0 * np.pi * 1e-3 * 2.0 / speed_nm_per_ns
    area = trapezoid(f_mhz, x=x_nm)  # MHz nm, one-way spatial integral
    phase_rad = gamma_phys * area
    roundtrip_ns = 2.0 * (x_nm[-1] - x_nm[0]) / speed_nm_per_ns
    return gamma_phys, phase_rad, roundtrip_ns


def example_profile():
    return np.array([0.0, 15.0, 30.0]), np.array([40.0, 60.0, 80.0])


def main():
    x_nm, f_mhz = example_profile()
    gamma_phys, phase_rad, roundtrip_ns = round_trip_phase(
        x_nm, f_mhz, REFERENCE_LENGTH_NM, REFERENCE_ONEWAY_NS
    )
    assert np.isclose(phase_rad, 2 * np.pi * 1e-3 * 60 * roundtrip_ns)
    print(gamma_phys, phase_rad, roundtrip_ns)


if __name__ == "__main__":
    main()
