"""Generate the Paper 1 quantitative figures from equations and cited inputs."""

import argparse
from io import BytesIO
from pathlib import Path
from tempfile import NamedTemporaryFile

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import cumulative_trapezoid, trapezoid
from scipy.stats import binom

import B1_larmor_phase as b1
import B2_ramsey_measurement as b2
import B3_phase_wrapping as b3
import B4_identifiability as b4
import B5_beam_search as b5
import B6_likelihood_optimization as b6
import B7_results_statistics as b7

CODE_DIR = Path(__file__).resolve().parent
DEFAULT_OUTPUT = CODE_DIR / "outputs" / "figures"
BLUE = "#166d92"
ORANGE = "#b94b23"
GREEN = "#187554"
GRAY = "#526071"
PHASE_TICKS = (0, np.pi / 2, np.pi, 3 * np.pi / 2, 2 * np.pi)
PHASE_LABELS = ("0", r"$\pi/2$", r"$\pi$", r"$3\pi/2$", r"$2\pi$")


def axes(title, x_label="", y_label="", size=(7.2, 3.6)):
    fig, ax = plt.subplots(figsize=size, layout="constrained")
    ax.set(title=title, xlabel=x_label, ylabel=y_label)
    return fig, ax


def zeeman():
    fig, ax = axes("Zeeman splitting for positive g", r"Field $B$ (normalized)",
                   r"Energy $E/(g\mu_B)$")
    B = np.linspace(0, 1, 101)
    ax.plot(B, B / 2, color=BLUE, label=r"$|\uparrow\rangle$")
    ax.plot(B, -B / 2, color=ORANGE, label=r"$|\downarrow\rangle$")
    ax.legend()
    return fig


def bloch():
    fig, ax = axes("Equatorial spin components", r"$\langle\sigma_x\rangle$",
                   r"$\langle\sigma_y\rangle$", size=(5.2, 5.0))
    phi = np.linspace(0, 2 * np.pi, 300)
    ax.plot(np.cos(phi), np.sin(phi), color=GRAY, alpha=0.5)
    angles = np.array([0., np.pi / 2, np.pi])
    xs, ys = np.cos(angles), np.sin(angles)
    ax.quiver(np.zeros(3), np.zeros(3), xs, ys, angles="xy", scale_units="xy",
              scale=1, color=[BLUE, ORANGE, GREEN], width=0.008)
    for label, x, y in zip(PHASE_LABELS[:3], xs, ys):
        ax.annotate(label, (x, y), xytext=(0, 10), textcoords="offset points", ha="center")
    ax.set(aspect="equal", xlim=(-1.24, 1.24), ylim=(-1.18, 1.23))
    return fig


def field_profile():
    fig, ax = axes("B-1 linear training profile", "Position (nm)", "Larmor frequency (MHz)")
    x_nm, f_mhz = b1.example_profile()
    ax.plot(x_nm, f_mhz, "o-", color=BLUE)
    ax.fill_between(x_nm, f_mhz, color=BLUE, alpha=0.17,
                    label=f"One-way area = {trapezoid(f_mhz, x=x_nm):.0f} MHz nm")
    ax.set_ylim(0, 90)
    ax.legend()
    return fig


def round_trip():
    fig, panels = plt.subplots(1, 2, figsize=(8.7, 3.5), layout="constrained")
    x_nm, f_mhz = b1.example_profile()
    _, phase_rad, roundtrip_ns = b1.round_trip_phase(
        x_nm, f_mhz, b1.REFERENCE_LENGTH_NM, b1.REFERENCE_ONEWAY_NS
    )
    t = np.linspace(0., roundtrip_ns, 401)
    progress = 1 - np.abs(2 * t / roundtrip_ns - 1)
    x_t = x_nm[0] + progress * (x_nm[-1] - x_nm[0])
    omega = 2 * np.pi * 1e-3 * np.interp(x_t, x_nm, f_mhz)
    for ax, y, title, ylabel, color in [
        (panels[0], x_t, "Out and back", "Position (nm)", BLUE),
        (panels[1], cumulative_trapezoid(omega, x=t, initial=0), "Phase accumulates", "Phase (rad)", ORANGE),
    ]:
        ax.plot(t, y, color=color)
        ax.axvline(roundtrip_ns / 2, color=GRAY, linestyle=":")
        ax.set(title=title, xlabel="Time (ns)", ylabel=ylabel)
    panels[1].text(0.05, 0.89, f"Final phase {phase_rad:.4f} rad",
                   transform=panels[1].transAxes)
    return fig


def same_populations():
    fig, ax = axes("Orthogonal phase states share z-basis populations", "State", "Probability")
    phases = np.array([0., np.pi])
    states = np.column_stack((np.ones(2), np.exp(1j * phases))) / np.sqrt(2)
    probabilities = np.abs(states)**2
    rows = np.arange(2)
    ax.bar(rows - 0.17, probabilities[:, 0], 0.32, color=BLUE, label="Up")
    ax.bar(rows + 0.17, probabilities[:, 1], 0.32, color=ORANGE, label="Down")
    ax.set_xticks(rows, [r"$|+x\rangle$", r"$|-x\rangle$"])
    ax.set_ylim(0, 1)
    ax.legend()
    return fig


def ramsey_evolution():
    fig, panels = plt.subplots(1, 2, figsize=(9.3, 3.6), layout="constrained")
    ax, fringe = panels
    phi = np.pi / 3
    c, s = np.cos(phi), np.sin(phi)
    components = np.array([[0, 0, 1], [1, 0, 0], [c, s, 0], [0, s, c]])
    for axis, color, label in zip(components.T, [BLUE, ORANGE, GREEN], ["x", "y", "z"]):
        ax.plot(range(4), axis, "o-", color=color, label=label)
    ax.set(title=r"Bloch components at $\phi=\pi/3$", ylabel="Expectation value")
    ax.set_xticks(range(4), ["Initial", "First pulse", "Free", "Last pulse"])
    ax.legend()
    t = np.linspace(0, 2 * np.pi, 301)
    fringe.plot(t, b2.ramsey_probability(t, 0, b=0.5), color=BLUE)
    p_up = b2.ramsey_probability(phi, 0, b=0.5)
    fringe.scatter(phi, p_up, color=ORANGE, label=f"Example P(up) = {p_up:.2f}")
    fringe.set(title="Ideal Ramsey fringe", xlabel=r"Phase $\phi$", ylabel="P(up)", ylim=(0, 1))
    fringe.set_xticks(PHASE_TICKS, PHASE_LABELS)
    fringe.legend()
    return fig


def quadratures():
    fig, ax = axes("Four analysis directions and their quadratures",
                   r"Cosine component", r"Sine component", size=(5.5, 5.0))
    circle = np.linspace(0, 2 * np.pi, 300)
    ax.plot(np.cos(circle), np.sin(circle), color=GRAY, alpha=0.55)
    directions = np.arange(4) * np.pi / 2
    ax.scatter(np.cos(directions), np.sin(directions), color=BLUE)
    for label, direction in zip(PHASE_LABELS[:4], directions):
        ax.text(1.12 * np.cos(direction), 1.12 * np.sin(direction), label, ha="center", va="center")
    phi = 0.8
    x, y = np.cos(phi), np.sin(phi)
    ax.plot([0, x, x], [0, y, 0], "-", color=ORANGE)
    ax.plot([0, x], [y, y], "--", color=ORANGE)
    ax.annotate(r"$\phi=0.8$", (x, y), xytext=(6, 4), textcoords="offset points")
    ax.axhline(0, color=GRAY, linewidth=0.6)
    ax.axvline(0, color=GRAY, linewidth=0.6)
    ax.set(aspect="equal", xlim=(-1.30, 1.30), ylim=(-1.30, 1.30))
    return fig


def teaching_readout():
    fig, ax = axes("Ideal and reduced-contrast Ramsey readout", r"$\phi-\alpha$ (rad)", "P(up)")
    phase = np.linspace(0, 2 * np.pi, 301)
    for contrast, color in [(0.5, GRAY), (0.35, BLUE)]:
        ax.plot(phase, b2.ramsey_probability(phase, 0, b=contrast), color=color,
                label=f"a = 0.5, b = {contrast}")
    ax.set_ylim(0, 1)
    ax.set_xticks(PHASE_TICKS, PHASE_LABELS)
    ax.legend()
    return fig


def phase_wrapping():
    fig, ax = axes("Principal-value phase and the branch cut", r"Unwrapped $\theta$",
                   r"Wrapped phase $\phi$")
    theta = np.linspace(0, 6 * np.pi, 601)
    phi = b3.wrap(theta)
    for segment in np.split(np.arange(theta.size), np.flatnonzero(np.abs(np.diff(phi)) > np.pi) + 1):
        ax.plot(theta[segment], phi[segment], color=BLUE)
    ax.vlines([np.pi, 3 * np.pi, 5 * np.pi], -np.pi, np.pi, colors=GRAY, linestyles=":")
    ax.set_xticks(np.arange(4) * 2 * np.pi, ["0", r"$2\pi$", r"$4\pi$", r"$6\pi$"])
    ax.set_yticks([-np.pi, 0, np.pi], [r"$-\pi$", "0", r"$\pi$"])
    return fig


def branch_cut_circle():
    fig, ax = axes("The same two states near the branch cut", "Real component", "Imaginary component")
    phases = np.array([np.pi - 0.01, -np.pi + 0.01])
    neighborhood = np.linspace(np.pi - 0.022, np.pi + 0.022, 201)
    ax.plot(np.cos(neighborhood), np.sin(neighborhood), color=GRAY)
    ax.scatter(np.cos(phases), np.sin(phases), color=[BLUE, ORANGE], zorder=3)
    for phi, label, dy in zip(phases, [r"$\pi-0.01$", r"$-\pi+0.01$"], [6, -8]):
        ax.annotate(label, (np.cos(phi), np.sin(phi)), xytext=(14, dy),
                    textcoords="offset points", va="center")
    linear = float(np.diff(phases)[0])
    ax.set(title=f"Branch cut: linear {linear:.4f} rad, circular {float(b3.wrap(linear)):.4f} rad",
           xlim=(-1.00003, -0.99955))
    ax.ticklabel_format(axis="x", useOffset=False, style="plain")
    return fig


def transfer_ambiguity():
    fig, ax = axes("A shared training prediction can diverge on another route", "Route multiplier A",
                   "Unwrapped phase (rad)")
    A = np.linspace(0, 2.2, 221)
    for scale, color, label in [(1., BLUE, r"$\gamma=1$"), (1 + 2 * np.pi, ORANGE, r"$\gamma=1+2\pi$")]:
        ax.plot(A, scale * A, color=color, label=label)
        routes = np.array([1., 1.5, 2.])
        ax.scatter(routes, scale * routes, color=color)
    ax.set_xticks([0., 1., 1.5, 2.], ["0", "1 (train)", "1.5 (unseen)", "2 (train)"])
    ax.legend()
    return fig


def common_offset():
    fig, ax = axes("A common winding shift preserves differences", "Linear target (rad)", "Route")
    z = b3.example_targets()
    shifted = b3.wrap(z) + 2 * np.pi * b3.relative_to_anchor(b3.winding(z), 0)
    routes = np.arange(1, z.size + 1)
    ax.hlines(routes, shifted, z, color=GRAY, linestyle=":")
    ax.scatter(z, routes, color=BLUE, label="Original target")
    ax.scatter(shifted, routes, color=ORANGE, label=r"Target shifted by $-2\pi$")
    ax.set_yticks(routes)
    ax.legend()
    return fig


def identifiability():
    fig, ax = axes("Independent response lines meet at one point", "a", "b", size=(5.5, 4.5))
    a = np.linspace(0, 10, 101)
    ax.plot(a, 10 - a, color=BLUE, label="a + b = 10")
    ax.plot(a, a, color=ORANGE, label="a − b = 0")
    ax.scatter(5, 5, color=GREEN, zorder=3, label="Unique intersection (5, 5)")
    ax.set_aspect("equal")
    ax.legend(loc="upper center")
    return fig


def projection():
    fig, ax = axes("B-4 example projection in response space", "First response component",
                   "Second response component")
    _, A, F = b4.example_designs()[0]
    P = b4.projection(A, F)
    residual = A - P
    ax.quiver([0., 0., P[0]], [0., 0., P[1]], [A[0], P[0], residual[0]],
              [A[1], P[1], residual[1]], color=[BLUE, GRAY, ORANGE],
              angles="xy", scale_units="xy", scale=1)
    ax.annotate("A", A, xytext=(-15, 12), textcoords="offset points")
    ax.annotate("Projected component", P, xytext=(-105, -17), textcoords="offset points")
    ax.set(xlim=(-0.05, 1.12), ylim=(-0.04, 0.085))
    return fig


def singular_values():
    fig, ax = axes("B-4 images of the unit circle in SVD coordinates",
                   r"$u_1$ coordinate", r"$u_2$ coordinate", size=(7.1, 4.1))
    angles = np.linspace(0, 2 * np.pi, 301)
    for (name, A, F), color in zip(b4.example_designs()[:2], [ORANGE, BLUE]):
        _, s, condition, _ = b4.diagnostics(A, F)
        ax.plot(s[0] * np.cos(angles), s[1] * np.sin(angles),
                color=color, label=f"{name} (condition {condition:.2f})")
    ax.set_aspect("equal")
    ax.legend()
    return fig


def timing_report():
    fig, ax = axes("Reported R7 E0 projection residuals", "Design", "Residual (%)")
    bars = ax.bar(["Long only", "Linked, shared F", "Duration-scaled F"],
                  [2.4055, 65.6412, 2.4055], color=[GRAY, BLUE, GRAY])
    ax.bar_label(bars, fmt="%.4f%%", padding=3)
    ax.set_ylim(0, 75)
    return fig


def beam_candidates():
    fig, ax = axes("Ranked toy beam candidates", "Endpoint (nm)", "Phase target (rad)")
    x, wrapped, stages = b5.beam_example()
    for rank, (candidate, color) in enumerate(zip(stages[-1], [BLUE, ORANGE]), start=1):
        ax.plot(x, candidate.phases, "o-", color=color, label=f"Rank {rank}: score {candidate.score:.6g}")
    ax.scatter(x, wrapped, color=GRAY, marker="x", label="Observed representative phase")
    ax.legend()
    return fig


def frozen_readout():
    fig, ax = axes("R8 frozen readout scenario", r"$\theta+\phi_0+\alpha$ (rad)", "P(success | accepted)")
    phase = np.linspace(0, 2 * np.pi, 301)
    ax.plot(phase, b2.ramsey_probability(phase, 0, b=0.5), color=GRAY, label="Ideal")
    ax.plot(phase, b6.readout_probability(phase, alpha=0), color=BLUE,
            label=f"Frozen a={b6.READOUT_CENTER:.6f}, b={b6.READOUT_AMPLITUDE:.6f}")
    ax.set_xticks(PHASE_TICKS, PHASE_LABELS)
    ax.set_ylim(0, 1)
    ax.legend()
    return fig


def multistart():
    fig, ax = axes("Two-route likelihood and fitted points", "Scale (dimensionless)", "NLL above best fit")
    objective, fits = b6.scalar_example()
    best = min(fit.fun for _, fit in fits)
    grid = np.linspace(*b6.SCALE_BOUNDS, 481)
    ax.plot(grid, [objective([v]) - best for v in grid], color=BLUE, label="Count NLL")
    for start, fit in fits:
        ax.scatter(fit.x[0], fit.fun - best, color=ORANGE, zorder=3)
        ax.annotate(f"{start:g} → {fit.x[0]:.3f}", (fit.x[0], fit.fun - best),
                    xytext=(-8 if start in (4, 7) else 7, -17 if start == 7 else 9),
                    textcoords="offset points", ha="right" if start in (4, 7) else "left")
    ax.legend()
    return fig


def realization():
    errors = b7.wrap(b7.SYNTHETIC_ERRORS)
    rmse = b7.circular_rmse(errors)
    fig, ax = axes(f"Toy realization: circular RMSE {rmse:.6f} rad (fail > 0.3 rad)",
                   "Held-out route", "Signed circular error (rad)")
    positions = np.arange(1, errors.size + 1)
    bars = ax.bar(positions, errors, color=[BLUE, ORANGE, BLUE, ORANGE])
    ax.bar_label(bars, fmt="%.2f", padding=3)
    ax.set_xticks(positions)
    ax.set_ylim(-0.30, 0.75)
    return fig


def paired_table():
    e3 = b7.E3_PAIRED
    fig, ax = axes(f"R7 E3 paired outcomes (n={e3.pairs})", "B3T outcome", "B3D outcome",
                   size=(5.5, 4.0))
    counts = np.array([[e3.both_pass, e3.b], [e3.c, e3.both_fail]])
    ax.imshow(counts, cmap="Blues", vmin=0, vmax=counts.max())
    for (row, col), n in np.ndenumerate(counts):
        ax.text(col, row, str(n), ha="center", va="center",
                color="white" if n > counts.max() / 2 else "#14273b")
    ax.set_xticks([0, 1], ["Pass", "Fail"])
    ax.set_yticks([0, 1], ["Pass", "Fail"])
    return fig


def mcnemar():
    e3 = b7.E3_PAIRED
    n = e3.discordant
    fig, ax = axes(f"E3 conditional binomial null (p = {b7.exact_mcnemar(e3.b, e3.c):.11f})",
                   f"c among {n} discordant pairs", "Null probability")
    candidates = np.arange(n + 1)
    tails = (candidates <= min(e3.b, e3.c)) | (candidates >= max(e3.b, e3.c))
    probabilities = binom.pmf(candidates, n, 0.5)
    ax.bar(candidates[~tails], probabilities[~tails], color=BLUE, label="Other outcomes")
    ax.bar(candidates[tails], probabilities[tails], color=ORANGE, label="Two-sided tails")
    ax.set(yscale="log", ylim=(8e-5, 0.5))
    ax.set_xticks(candidates)
    ax.legend()
    return fig


def search_audit():
    fig, ax = axes("Reported R7 E0.5 search-effort audit", "Branch starts", "Failures out of 24")
    starts = [3, 6, 10, 14, 20]
    for name, failures, color in [
        ("B2", [24] * 5, GRAY), ("B3", [7, 7, 4, 3, 0], BLUE), ("B4", [0] * 5, ORANGE)
    ]:
        ax.plot(starts, failures, "o-", color=color, label=name)
    ax.set_xticks(starts)
    ax.set_ylim(-1, 26)
    ax.legend()
    return fig


def initializer_results():
    fig, panels = plt.subplots(1, 3, figsize=(9.6, 3.6), sharey=True, layout="constrained")
    for ax, (study, failures) in zip(panels, [("E3 historical", [18, 7]),
                                               ("E4 nominal", [22, 6, 0, 2]),
                                               ("E5 mismatch", [18, 9, 2, 4])]):
        labels = ["H-D", "H-T", "AA-D", "AA-T"][:len(failures)]
        bars = ax.bar(labels, failures, color=[GRAY, GRAY, BLUE, BLUE][:len(failures)])
        ax.bar_label(bars, padding=3)
        ax.set(title=study, ylim=(0, 28))
    panels[0].set_ylabel("Reported failures out of 48")
    return fig


def coverage_strata():
    fig, panels = plt.subplots(1, 2, figsize=(9.3, 3.8), sharey=True, layout="constrained")
    x = np.arange(3)
    for ax, (study, n, historical, aware) in zip(panels, [
        ("E4 nominal", [22, 24, 2], [0, 22, 0], [0, 0, 0]),
        ("E5 mismatch", [27, 17, 4], [0, 14, 4], [0, 0, 2]),
    ]):
        for shift, failures, label, color in [(-0.18, historical, "Historical", GRAY),
                                               (0.18, aware, "Anchor-aware", BLUE)]:
            bars = ax.bar(x + shift, np.asarray(failures) / n, 0.34, color=color, label=label)
            ax.bar_label(bars, labels=[f"{k}/{total}" for k, total in zip(failures, n)], padding=2)
        ax.set_xticks(x, ["Exact present", "Relative only", "Inadequate"])
        ax.set(title=study, ylim=(0, 1.17))
    panels[0].set_ylabel("Reported B3D failure fraction")
    panels[0].legend()
    return fig


RECONSTRUCTED = "reconstructed"
NEW_EDUCATIONAL = "new_educational"
FIGURES = {
    "B1-01_zeeman": (NEW_EDUCATIONAL, zeeman),
    "B1-02_bloch": (NEW_EDUCATIONAL, bloch),
    "B1-03_field_profile": (NEW_EDUCATIONAL, field_profile),
    "B1-04_round_trip": (NEW_EDUCATIONAL, round_trip),
    "B2-01_same_populations": (RECONSTRUCTED, same_populations),
    "B2-03_ramsey_evolution": (RECONSTRUCTED, ramsey_evolution),
    "B2-04_quadratures": (NEW_EDUCATIONAL, quadratures),
    "B2-05_readout": (RECONSTRUCTED, teaching_readout),
    "B3-01_phase_wrapping": (RECONSTRUCTED, phase_wrapping),
    "B3-02_branch_cut_circle": (RECONSTRUCTED, branch_cut_circle),
    "B3-03_transfer_ambiguity": (RECONSTRUCTED, transfer_ambiguity),
    "B3-04_common_offset": (NEW_EDUCATIONAL, common_offset),
    "B4-01_identifiability": (RECONSTRUCTED, identifiability),
    "B4-03_projection": (NEW_EDUCATIONAL, projection),
    "B4-04_singular_values": (NEW_EDUCATIONAL, singular_values),
    "B4-05_timing_structure": (RECONSTRUCTED, timing_report),
    "B5-02_beam_example": (RECONSTRUCTED, beam_candidates),
    "B6-02_readout": (RECONSTRUCTED, frozen_readout),
    "B6-05_multistart": (RECONSTRUCTED, multistart),
    "B7-01_realization": (RECONSTRUCTED, realization),
    "B7-03_paired_table": (RECONSTRUCTED, paired_table),
    "B7-04_exact_mcnemar": (RECONSTRUCTED, mcnemar),
    "B7-05_search_audit": (RECONSTRUCTED, search_audit),
    "B7-06_initializer_results": (RECONSTRUCTED, initializer_results),
    "B7-07_coverage_strata": (RECONSTRUCTED, coverage_strata),
}


def generate(output_dir=DEFAULT_OUTPUT):
    output_dir = Path(output_dir).resolve()
    original_dir = (CODE_DIR.parent / "figures").resolve()
    if output_dir.is_relative_to(original_dir):
        raise ValueError("The original figures directory is read-only for this generator")
    output_dir.mkdir(parents=True, exist_ok=True)
    generated = []
    with plt.rc_context({
        "svg.hashsalt": "deep-study-paper1",
        "svg.fonttype": "none",
        "font.family": "DejaVu Sans",
        "axes.spines.top": False,
        "axes.spines.right": False,
    }):
        for stem, (kind, make_figure) in FIGURES.items():
            fig = make_figure()
            fig.suptitle(f"{stem.split('_', 1)[0]} · {kind.replace('_', ' ')}",
                         fontsize=10, color=GRAY)
            path = output_dir / f"{stem}_{kind}.svg"
            temporary_path = None
            try:
                with BytesIO() as image:
                    fig.savefig(image, format="svg", metadata={"Date": None, "Title": f"{stem} ({kind})"})
                    # SVG path attributes may contain newlines; keep those separators.
                    content = b"\n".join(line.rstrip(b" \t") for line in image.getvalue().split(b"\n"))
                with NamedTemporaryFile(dir=output_dir, suffix=".tmp", delete=False) as stream:
                    temporary_path = Path(stream.name)
                    stream.write(content)
                temporary_path.replace(path)
            finally:
                plt.close(fig)
                if temporary_path is not None:
                    temporary_path.unlink(missing_ok=True)
            generated.append(path)
    return generated


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    for path in generate(args.output_dir):
        print(path.name)


if __name__ == "__main__":
    main()
