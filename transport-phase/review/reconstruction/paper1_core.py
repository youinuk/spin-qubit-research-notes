"""Small, educational reconstruction of selected Paper 1 calculations.

This is not the paper's original implementation or a full numerical reproduction.
"""

from __future__ import annotations

import numpy as np


def wrap_phase(phase_rad: np.ndarray | float) -> np.ndarray:
    """Map phase values to the principal interval [-pi, pi)."""
    phase = np.asarray(phase_rad, dtype=float)
    return (phase + np.pi) % (2.0 * np.pi) - np.pi


def ramsey_probability(
    phase_rad: np.ndarray | float,
    analysis_phase_rad: float = 0.0,
    offset: float = 0.5,
    contrast: float = 0.5,
) -> np.ndarray:
    """Idealized phase-sensitive Ramsey readout: A + C*cos(phi + alpha).

    This is a teaching model, not a claim that it is the paper's exact readout
    likelihood or pulse-convention implementation.
    """
    if not (0.0 <= offset - abs(contrast) and offset + abs(contrast) <= 1.0):
        raise ValueError("offset and contrast must keep probabilities in [0, 1]")
    phase = np.asarray(phase_rad, dtype=float)
    return offset + contrast * np.cos(phase + analysis_phase_rad)


def profile_path_integral(
    profile_x_nm: np.ndarray,
    larmor_frequency_mhz: np.ndarray,
    path_x_nm: np.ndarray,
) -> float:
    """Integrate the sampled Larmor profile over a one-way spatial segment.

    The paper's physical scale gamma_phys contains the round-trip duration,
    so the spatial integral is taken once from the shuttle start to its end.
    Do not encode the return leg by reversing path_x_nm as well, or the
    round-trip contribution would be counted twice. Profile interpolation is
    linear and the integral uses the trapezoidal rule.
    """
    x = np.asarray(profile_x_nm, dtype=float)
    f = np.asarray(larmor_frequency_mhz, dtype=float)
    path = np.asarray(path_x_nm, dtype=float)

    if x.ndim != 1 or f.ndim != 1 or path.ndim != 1:
        raise ValueError("profile and path inputs must be one-dimensional")
    if x.size != f.size or x.size < 2 or path.size < 2:
        raise ValueError("profile arrays must match and contain at least two points")
    if np.any(np.diff(x) <= 0.0):
        raise ValueError("profile_x_nm must be strictly increasing")
    if np.any(path < x[0]) or np.any(path > x[-1]):
        raise ValueError("path lies outside the supplied profile range")
    if np.any(np.diff(path) <= 0.0):
        raise ValueError("path_x_nm must increase from shuttle start to end")

    path_frequency_mhz = np.interp(path, x, f)
    return float(np.trapezoid(path_frequency_mhz, x=path))


def phase_from_profile(
    profile_x_nm: np.ndarray,
    larmor_frequency_mhz: np.ndarray,
    path_x_nm: np.ndarray,
    gamma_rad_per_mhz_nm: float,
) -> float:
    """Convert the path-integrated profile into phase using the supplied scale."""
    area = profile_path_integral(profile_x_nm, larmor_frequency_mhz, path_x_nm)
    return float(gamma_rad_per_mhz_nm * area)


def winding_candidates(
    wrapped_phase_rad: np.ndarray,
    winding_vectors: np.ndarray,
) -> np.ndarray:
    """Construct unwrapped phase candidates for explicitly supplied windings.

    winding_vectors has shape (n_candidates, n_routes); no candidate search
    strategy or search budget is inferred here.
    """
    wrapped = np.asarray(wrapped_phase_rad, dtype=float)
    windings = np.asarray(winding_vectors, dtype=int)
    if wrapped.ndim != 1 or windings.ndim != 2:
        raise ValueError("wrapped phases must be 1D and winding vectors 2D")
    if windings.shape[1] != wrapped.size:
        raise ValueError("each winding vector must have one entry per route")
    return wrapped[None, :] + 2.0 * np.pi * windings


def relative_phase_differences(
    unwrapped_phase_rad: np.ndarray,
    anchor_index: int = 0,
) -> np.ndarray:
    """Subtract one route's phase from every route in the same family."""
    phase = np.asarray(unwrapped_phase_rad, dtype=float)
    if phase.ndim != 1:
        raise ValueError("unwrapped phases must be one-dimensional")
    if not 0 <= anchor_index < phase.size:
        raise IndexError("anchor_index is outside the phase array")
    return phase - phase[anchor_index]


def fit_reduced_calibration(
    target_unwrapped_phase_rad: np.ndarray,
    profile_response: np.ndarray,
    correction_response: np.ndarray,
    model: str,
    gamma_phys: float | None = None,
) -> dict[str, np.ndarray | float | str]:
    """Fit the reduced B2/B3/B4 linear structure by least squares.

    The caller supplies the correction-response matrix. Its columns are not
    generated here because the exact released basis-response implementation
    has not been recovered. The target must already be an unwrapped candidate.

    B2: correction coefficients free; no profile-scale term.
    B3: profile scale and correction coefficients free.
    B4: profile scale fixed to gamma_phys; correction coefficients free.

    This is an educational least-squares initializer, not the paper's full
    wrapped-data likelihood, optimizer, validation procedure, or source code.
    """
    y = np.asarray(target_unwrapped_phase_rad, dtype=float)
    profile = np.asarray(profile_response, dtype=float)
    correction = np.asarray(correction_response, dtype=float)
    model = model.upper()

    if y.ndim != 1 or profile.shape != y.shape:
        raise ValueError("target and profile_response must be matching 1D arrays")
    if correction.ndim != 2 or correction.shape[0] != y.size:
        raise ValueError("correction_response must have one row per route")

    if model == "B2":
        design = correction
        fitted = np.linalg.lstsq(design, y, rcond=None)[0]
        gamma = None
        coefficients = fitted
        prediction = design @ coefficients
    elif model == "B3":
        design = np.column_stack((profile, correction))
        fitted = np.linalg.lstsq(design, y, rcond=None)[0]
        gamma = float(fitted[0])
        coefficients = fitted[1:]
        prediction = design @ fitted
    elif model == "B4":
        if gamma_phys is None:
            raise ValueError("B4 requires gamma_phys")
        residual_target = y - float(gamma_phys) * profile
        coefficients = np.linalg.lstsq(correction, residual_target, rcond=None)[0]
        gamma = float(gamma_phys)
        prediction = gamma * profile + correction @ coefficients
    else:
        raise ValueError("model must be 'B2', 'B3', or 'B4'")

    return {
        "model": model,
        "gamma": gamma,
        "correction_coefficients": coefficients,
        "prediction": prediction,
        "residual": y - prediction,
    }


def circular_rmse(
    predicted_phase_rad: np.ndarray,
    true_phase_rad: np.ndarray,
) -> float:
    """Compute RMSE after wrapping each prediction error to [-pi, pi)."""
    predicted = np.asarray(predicted_phase_rad, dtype=float)
    true = np.asarray(true_phase_rad, dtype=float)
    if predicted.shape != true.shape or predicted.size == 0:
        raise ValueError("predicted and true phases must have the same non-empty shape")
    error = wrap_phase(predicted - true)
    return float(np.sqrt(np.mean(error**2)))


def demo() -> None:
    """Run a small synthetic example; values are illustrative, not paper data."""
    profile_x = np.linspace(0.0, 100.0, 101)
    profile_f = 40.0 + 10.0 * np.exp(-0.5 * ((profile_x - 50.0) / 18.0) ** 2)
    one_way_spatial_path = np.linspace(0.0, 100.0, 101)
    gamma_example = 0.01

    phase = phase_from_profile(profile_x, profile_f, one_way_spatial_path, gamma_example)
    probability = ramsey_probability(phase, analysis_phase_rad=np.pi / 2.0)
    wrapped = wrap_phase(phase)
    candidates = winding_candidates(np.atleast_1d(wrapped), np.array([[0], [1], [-1]]))

    print("Synthetic demonstration only")
    print(f"Path-integrated profile: {profile_path_integral(profile_x, profile_f, one_way_spatial_path):.3f} MHz nm")
    print(f"Accumulated phase:       {phase:.6f} rad")
    print(f"Wrapped phase:           {float(wrapped):.6f} rad")
    print(f"Ramsey probability:      {float(probability):.6f}")
    print("Unwrapped candidates:   ", np.round(candidates[:, 0], 6))


if __name__ == "__main__":
    demo()
