"""Generate all 6 SVG figures for Paper 1 Round 2, Section R2-1
(7-step workflow, published vs synthetic data, PCHIP vs linear, Bernoulli NLL vs SSE,
quadrature & Step 6 optimization, and unwrapped least-squares initialization + two anchors).
"""
import os
import argparse
import numpy as np
from scipy.interpolate import PchipInterpolator, CubicSpline
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Rectangle

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "mathtext.fontset": "dejavusans",
    "svg.fonttype": "path",
    "svg.hashsalt": "paper1-round2-reviewed-v1",
    "axes.edgecolor": "#475569",
    "axes.linewidth": 1.1,
})

BLUE = "#2563eb"
TEAL = "#0d9488"
AMBER = "#d97706"
RED = "#dc2626"
SLATE = "#334155"
MUTED = "#64748b"
LIGHT_BG = "#f8fafc"
PURPLE = "#7c3aed"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FIG_DIR = os.path.join(BASE_DIR, "figures")


def fig1_workflow():
    """7-step end-to-end simulation pipeline & two-anchor distinction."""
    fig, ax = plt.subplots(1, 1, figsize=(12.0, 5.2), dpi=160)
    fig.patch.set_facecolor("white")
    ax.set_xlim(0, 14.0); ax.set_ylim(-0.3, 8.9); ax.axis("off")
    ax.set_title("Paper 1 End-to-End Pipeline (One Seed in `run_e4_anchor_aware.py::run_seed`)",
                 fontsize=11.0, fontweight="bold", color=SLATE, pad=8)

    # Top row: Steps 1 -> 2 -> 3 -> 4
    top_steps = [
        (0.3, 5.5, 3.0, 2.85, "#eff6ff", BLUE, "Step 1. Fixed Inputs",
         "Published 65-pt $f_L(x)$,\nreadout ($C, A, \\eta \\approx 27.6\\%$),\n27 truth routes; 23 calibration\n`routes.py`, `pilot.py`"),
        (3.8, 5.5, 3.0, 2.85, "#eff6ff", BLUE, "Step 2. Truth Phases",
         "PCHIP integral along\neach out-and-back route:\n$\\theta_r^{\\mathrm{true}} = \\gamma_{\\mathrm{phys}} \\int f_L dx$\n`profile_route_phase_rad`"),
        (7.3, 5.5, 3.0, 2.85, "#fffbeb", AMBER, "Step 3. Synthetic Ramsey",
         "2-stage Binomial counts\n(131,072 attempted calibration shots)\n$\\to$ accepted & spin-up\n`simulate_aggregated_ramsey`"),
        (10.8, 5.5, 2.9, 2.85, "#f5f3ff", PURPLE, "Step 4. Nuisance Freeze",
         "Fit $(\\delta x, \\delta f, \\phi_0)$ once\non 5 anchor routes (`a01..a05`)\n(full rank=3, then frozen)\n`fit_common_nuisance_anchor`"),
    ]

    # Bottom row: Steps 5 -> 6 -> 7
    bot_steps = [
        (0.5, 1.35, 3.9, 2.95, "#f0fdfa", TEAL, "Step 5. Unwrapped Candidate Pool",
         "5/9 routes per family: quadrature $\\to$ wrapped $\\hat{\\phi}_r \\in [-\\pi, \\pi)$\nBeam search adds integer $2\\pi k_r$ per family\n$\\to$ shared pool for B3D & B3T\n`prepare_pair_pool` (`e2/mixed_duration.py`)"),
        (4.95, 1.35, 4.3, 2.95, "#fef2f2", RED, "Step 6. Linear Init + NLL Opt  [KEY DIFF]",
         "Unwrapped candidate $z_r \\to$ ridge LS initial $(\\gamma^{(0)}, c^{(0)})$\n[Historical: absolute target vs. AA: difference target AND design]\nThen L-BFGS-B minimizes count Bernoulli NLL + $\\lambda\\|c\\|^2$\n`fit_mixed_from_pool` / `anchor_aware.py`"),
        (9.8, 1.35, 3.7, 2.95, "#ecfdf5", TEAL, "Step 7. Held-Out Evaluation",
         "Select $\\lambda$ on validation NLL, refit on train+val\nPredict 4 unseen test routes (`L:r03,r06,r09,r12`)\nOracle circular RMSE $> 0.3\\,\\mathrm{rad} \\Rightarrow$ failure\n`oracle_transfer_rmse`"),
    ]

    for x0, y0, w, h, bg, ec, title, body in top_steps + bot_steps:
        ax.add_patch(FancyBboxPatch((x0, y0), w, h, boxstyle="round,pad=0.18",
                                    facecolor=bg, edgecolor=ec, lw=1.6))
        ax.text(x0 + w/2, y0 + h - 0.32, title, ha="center", va="top",
                fontsize=8.6, color=ec, fontweight="bold")
        ax.text(x0 + w/2, y0 + (h - 0.52)/2, body, ha="center", va="center",
                fontsize=7.6, color=SLATE, linespacing=1.35)

    # Arrows top row
    for x_a, x_b in [(3.35, 3.75), (6.85, 7.25), (10.35, 10.75)]:
        ax.annotate("", xy=(x_b, 6.92), xytext=(x_a, 6.92),
                    arrowprops=dict(arrowstyle="->", color=SLATE, lw=1.8))

    # Clean connector Step 4 -> Step 5 (in empty corridor y=4.90)
    ax.plot([12.25, 12.25, 2.45, 2.45], [5.32, 4.90, 4.90, 4.52], color=SLATE, lw=1.7)
    ax.annotate("", xy=(2.45, 4.46), xytext=(2.45, 4.66),
                arrowprops=dict(arrowstyle="->", color=SLATE, lw=1.8))

    # Arrows bottom row
    for x_a, x_b in [(4.45, 4.90), (9.30, 9.75)]:
        ax.annotate("", xy=(x_b, 2.82), xytext=(x_a, 2.82),
                    arrowprops=dict(arrowstyle="->", color=SLATE, lw=1.8))

    # Clean bottom banner (zero overlap)
    ax.text(7.0, 0.35, "Two distinct anchors:  [Step 4] Nuisance anchors (`a01..a05`) fix $(\\delta x, \\delta f, \\phi_0)$   |   [Step 6] Branch anchor (cut-distant route) removes $2\\pi m_f$ init offset",
            ha="center", va="center", fontsize=8.0, color=RED, fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.25", fc="#fff5f5", ec=RED, lw=1.1))

    plt.tight_layout()
    fig.savefig(os.path.join(FIG_DIR, "r2.1_01_workflow_7steps.svg"), format="svg", bbox_inches="tight", metadata={"Date": None})
    plt.close(fig)


def fig2_profile_and_routes():
    """ONE 65-point profile shared by all routes + published vs synthetic boundary."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.5), dpi=160, gridspec_kw={"width_ratios": [1.3, 1.0]})
    fig.patch.set_facecolor("white")

    x65 = np.linspace(0, 158, 65)
    f65 = 38.0 + 32.0 * ((x65 - 62.0) / 96.0)**2 + 2.8 * np.sin((x65 - 20)/18.0)

    ax1.axvspan(32.4, 106.11, color="#dbeafe", alpha=0.45, label="Operational span (32.4–106.11 nm)")
    ax1.plot(x65, f65, "o-", color=BLUE, lw=1.8, ms=3.2, label="Synthetic 65-point illustration (NOT released values)")

    route_ends = [38.07, 49.41, 72.09, 106.11]
    route_labels = ["r01 (38.07 nm, train)", "r03 (49.41 nm, test)", "r07 (72.09 nm, train)", "r13 (106.11 nm, train)"]
    route_cols = [RED, PURPLE, TEAL, AMBER]
    y_bars = [70.5, 65.5, 60.5, 55.5]
    for end_x, lbl, col, yb in zip(route_ends, route_labels, route_cols, y_bars):
        ax1.annotate("", xy=(end_x, yb), xytext=(32.4, yb), arrowprops=dict(arrowstyle="<->", color=col, lw=2.0))
        ax1.text(end_x + 2.0, yb, lbl, va="center", fontsize=8.0, color=col, fontweight="bold")

    ax1.axvline(32.4, color=SLATE, ls="--", lw=1.2)
    ax1.text(30.5, 74.0, "Common start\n$x_0 = 32.4$ nm", ha="right", va="top", fontsize=8.0, color=SLATE, fontweight="bold")
    ax1.set_xlim(-4, 164); ax1.set_ylim(34, 78)
    ax1.set_xlabel("Position along 1D conveyor channel $x$ (nm)", fontsize=9.3, color=SLATE)
    ax1.set_ylabel("Larmor frequency $f_L(x)$ (MHz)", fontsize=9.3, color=SLATE)
    ax1.set_title("(a) Synthetic Profile: Shared Out-and-Back Routes", fontsize=10.2, fontweight="bold", color=SLATE, pad=7)
    ax1.legend(loc="lower right", fontsize=7.8, frameon=True, facecolor="white")
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)

    ax2.set_xlim(0, 10); ax2.set_ylim(0, 10); ax2.axis("off")
    ax2.set_title("(b) Real Published Data vs. Synthetic Benchmark", fontsize=10.2, fontweight="bold", color=SLATE, pad=7)

    ax2.add_patch(FancyBboxPatch((0.3, 5.25), 9.4, 4.2, boxstyle="round,pad=0.22", facecolor="#eff6ff", edgecolor=BLUE, lw=1.6))
    ax2.text(0.7, 8.85, "From Published QuTech Data (Fixed Inputs)", fontsize=9.1, color=BLUE, fontweight="bold")
    ax2.text(0.7, 7.85, "$\\bullet$ De Smet et al. (2026), Zenodo 20413160:", fontsize=8.2, color=SLATE, fontweight="bold")
    ax2.text(1.0, 7.15, "65-point profile + 21 position-wise trace refits", fontsize=7.8, color=SLATE)
    ax2.text(1.0, 6.50, "(after shift $-2.41$ nm, $+0.42$ MHz $\\Rightarrow$ 0.4416 MHz RMS)", fontsize=7.6, color=MUTED)
    ax2.text(1.0, 5.90, "+ 6-param power-law approx (v4.6 wrong-shape control)", fontsize=7.6, color=MUTED)
    ax2.text(0.7, 5.42, "$\\bullet$ De Smet (2025/2026): readout quality ($C, A, \\eta \\approx 27.6\\%$)", fontsize=7.9, color=SLATE)

    ax2.annotate("", xy=(5.0, 4.55), xytext=(5.0, 5.18), arrowprops=dict(arrowstyle="->", color=SLATE, lw=2.0))

    ax2.add_patch(FancyBboxPatch((0.3, 0.45), 9.4, 4.0, boxstyle="round,pad=0.22", facecolor="#fffbeb", edgecolor=AMBER, lw=1.6))
    ax2.text(0.7, 3.85, "Generated Inside Paper 1 Code (Synthetic)", fontsize=9.1, color=AMBER, fontweight="bold")
    ax2.text(0.7, 2.90, "$\\bullet$ Integrate $f_L(x)$ along designed routes $\\Rightarrow$ truth $\\theta_r^{\\mathrm{true}}$", fontsize=8.1, color=SLATE)
    ax2.text(0.7, 2.15, "$\\bullet$ Sample 2-stage Binomial Ramsey counts (131,072 shots)", fontsize=8.1, color=SLATE)
    ax2.text(0.7, 1.40, "$\\bullet$ Compare B3D/B3T and two initializers", fontsize=7.8, color=SLATE)
    ax2.text(0.7, 0.70, "Synthetic route counts; not new device measurements.", fontsize=7.3, color=RED, fontweight="bold")

    plt.tight_layout(w_pad=1.4)
    fig.savefig(os.path.join(FIG_DIR, "r2.1_02_profile_and_routes.svg"), format="svg", bbox_inches="tight", metadata={"Date": None})
    plt.close(fig)


def fig3_pchip_vs_linear():
    """Linear (C0) vs Cubic Spline (C2 overshoot) vs PCHIP (C1 monotonic) and dx objective."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.5), dpi=160, gridspec_kw={"width_ratios": [1.1, 1.1]})
    fig.patch.set_facecolor("white")

    xk = np.array([0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0])
    yk = np.array([40.0, 40.3, 41.0, 58.0, 59.0, 59.4, 59.5])
    xf = np.linspace(0, 6, 400)

    y_lin = np.interp(xf, xk, yk)
    y_spl = CubicSpline(xk, yk)(xf)
    y_pch = PchipInterpolator(xk, yk)(xf)

    ax1.plot(xf, y_lin, color=MUTED, lw=2.0, ls="--", label="Linear ($C^0$): sharp kinks at data knots")
    ax1.plot(xf, y_spl, color=RED, lw=2.0, ls=":", label="Cubic Spline ($C^2$): overshoots / wiggles")
    ax1.plot(xf, y_pch, color=TEAL, lw=2.6, label="PCHIP ($C^1$): smooth slope, NO overshoot")
    ax1.scatter(xk, yk, color=SLATE, s=50, zorder=6, label="Discrete points")

    ax1.annotate("Overshoot\n(artificial wiggle)", xy=(3.45, y_spl[np.argmin(np.abs(xf - 3.45))]), xytext=(3.8, 63.0),
                 fontsize=8.3, color=RED, fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color=RED, lw=1.4))
    ax1.annotate("Sharp corner\n(slope jumps)", xy=(3.0, 58.0), xytext=(1.35, 57.5),
                 fontsize=8.3, color=MUTED, fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color=MUTED, lw=1.4))
    ax1.set_title("(a) Interpolating Discrete Points: Linear vs. Spline vs. PCHIP", fontsize=10.0, fontweight="bold", color=SLATE, pad=7)
    ax1.set_xlabel("Position $x$ (arbitrary units)", fontsize=9.2, color=SLATE)
    ax1.set_ylabel("Frequency $f_L(x)$ (MHz)", fontsize=9.2, color=SLATE)
    ax1.set_ylim(35, 67)
    ax1.legend(loc="lower right", fontsize=7.8, frameon=True, facecolor="white")
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)

    xp = np.linspace(0, 30, 11)
    fp = 45.0 + 12.0 * np.sin(xp / 5.0) + 0.3 * xp
    x_obs = np.linspace(6.0, 24.0, 7)
    pchip_true = PchipInterpolator(xp, fp)
    y_obs = pchip_true(x_obs - 1.35) + np.array([0.4, -0.5, 0.6, -0.4, 0.5, -0.3, 0.2])

    dx_scan = np.linspace(-4.5, 2.5, 500)
    rms_lin, rms_pch = [], []
    for dx in dx_scan:
        pl = np.interp(x_obs + dx, xp, fp)
        pp = pchip_true(x_obs + dx)
        rms_lin.append(np.sqrt(np.mean((y_obs - (pl + np.mean(y_obs - pl)))**2)))
        rms_pch.append(np.sqrt(np.mean((y_obs - (pp + np.mean(y_obs - pp)))**2)))

    ax2.plot(dx_scan, rms_lin, color=MUTED, lw=2.2, ls="--", label="Linear interpolation objective (knot kinks)")
    ax2.plot(dx_scan, rms_pch, color=TEAL, lw=2.5, label="PCHIP ($C^1$) objective (smooth derivative)")
    ax2.axvline(-1.35, color=TEAL, ls=":", lw=1.2, label="Generating shift")
    ax2.scatter([dx_scan[np.argmin(rms_pch)]], [min(rms_pch)], color=TEAL, s=55, zorder=6, label="Grid minimum (synthetic)")

    ax_in = ax2.inset_axes([0.52, 0.45, 0.44, 0.44])
    d_lin = np.gradient(rms_lin, dx_scan)
    d_pch = np.gradient(rms_pch, dx_scan)
    ax_in.plot(dx_scan, d_lin, color=RED, lw=1.5)
    ax_in.plot(dx_scan, d_pch, color=TEAL, lw=1.6)
    ax_in.axhline(0, color=MUTED, lw=0.7)
    ax_in.set_title("Slope $d(\\mathrm{RMS})/d(\\delta x)$", fontsize=7.6, color=SLATE, fontweight="bold")
    ax_in.set_xlim(-3.5, 0.5); ax_in.set_xticks([]); ax_in.set_yticks([])
    ax_in.text(-1.5, ax_in.get_ylim()[0]*0.78, "Slope jumps at knots", ha="center", fontsize=6.9, color=RED, fontweight="bold")

    ax2.set_title("(b) Optimizing Shift $\\delta x$ (Step 0 Registration & Step 4 Nuisance)", fontsize=9.8, fontweight="bold", color=SLATE, pad=7)
    ax2.set_xlabel("Position shift $\\delta x$ (nm)", fontsize=9.2, color=SLATE)
    ax2.set_ylabel("Registration RMS error (MHz)", fontsize=9.2, color=SLATE)
    ax2.legend(loc="lower left", fontsize=7.8, frameon=True, facecolor="white")
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)

    plt.tight_layout(w_pad=1.5)
    fig.savefig(os.path.join(FIG_DIR, "r2.1_03_pchip_vs_linear.svg"), format="svg", bbox_inches="tight", metadata={"Date": None})
    plt.close(fig)


def fig4_nll_vs_sse():
    """Why Bernoulli NLL instead of SSE for 0/1 count data."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.5), dpi=160, gridspec_kw={"width_ratios": [1.05, 1.1]})
    fig.patch.set_facecolor("white")

    p_grid = np.linspace(0.02, 0.98, 400)

    def delta_nll(p, k, n):
        nll = -(k * np.log(p) + (n - k) * np.log(1 - p))
        p_hat = k / n
        nll_min = -(k * np.log(p_hat) + (n - k) * np.log(1 - p_hat))
        return nll - nll_min

    dnll_10 = delta_nll(p_grid, 7, 10)
    dnll_100 = delta_nll(p_grid, 70, 100)
    sse_scaled = 25.0 * (p_grid - 0.70)**2

    ax1.plot(p_grid, dnll_100, color=BLUE, lw=2.6, label="Bernoulli $\\Delta$NLL: 70/100 shots (sharp wall)")
    ax1.plot(p_grid, dnll_10, color=TEAL, lw=2.4, ls="--", label="Bernoulli $\\Delta$NLL: 7/10 shots (wide, forgiving)")
    ax1.plot(p_grid, sse_scaled, color=AMBER, lw=2.0, ls=":", label="Scaled unweighted squared error: ignores shot count $n$")
    ax1.axvline(0.70, color=SLATE, ls=":", lw=1.1)
    ax1.scatter([0.70], [0.0], color=SLATE, s=45, zorder=6)
    ax1.annotate("Same fraction $\\hat{p} = 0.70$,\n10$\\times$ more shots $\\Rightarrow$\n10$\\times$ steeper NLL wall!",
                 xy=(0.50, delta_nll(0.50, 70, 100)), xytext=(0.06, 5.2),
                 fontsize=8.3, color=BLUE, fontweight="bold",
                 bbox=dict(boxstyle="round,pad=0.25", fc="#eff6ff", ec=BLUE),
                 arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.4))
    ax1.set_xlim(0.02, 0.98); ax1.set_ylim(-0.4, 13.5)
    ax1.set_xlabel("Model-predicted spin-up probability $p(\\theta)$", fontsize=9.2, color=SLATE)
    ax1.set_ylabel("Excess penalty $\\Delta\\mathrm{NLL}(p)$", fontsize=9.2, color=SLATE)
    ax1.set_title("(a) Automatic Shot-Count Weighting (7/10 vs. 70/100)", fontsize=10.0, fontweight="bold", color=SLATE, pad=7)
    ax1.legend(loc="upper left", fontsize=7.6, frameon=True, facecolor="white")
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)

    sse_1 = (1.0 - p_grid)**2
    nll_1 = -np.log(p_grid)
    ax2.plot(p_grid, nll_1, color=RED, lw=2.6, label="Bernoulli NLL $= -\\ln(p)$ (explodes as $p \\to 0$)")
    ax2.plot(p_grid, sse_1, color=AMBER, lw=2.3, ls="--", label="Squared error $= (1 - p)^2$ (bounded $\\leq 1$)")
    ax2.scatter([0.05, 0.05], [-np.log(0.05), (1 - 0.05)**2], color=[RED, AMBER], s=55, zorder=6)
    ax2.annotate("Predict $p = 0.05$, observe UP:\nNLL = 3.00 (strong alarm)\nSSE = 0.90 (bounded loss)",
                 xy=(0.05, -np.log(0.05)), xytext=(0.24, 2.7),
                 fontsize=8.3, color=RED, fontweight="bold",
                 bbox=dict(boxstyle="round,pad=0.28", fc="#fef2f2", ec=RED),
                 arrowprops=dict(arrowstyle="->", color=RED, lw=1.4))
    ax2.annotate("Predict $p = 0.80$, observe UP:\nNLL = 0.22 (low penalty)",
                 xy=(0.80, -np.log(0.80)), xytext=(0.43, 1.35),
                 fontsize=8.2, color=TEAL, fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.3))
    ax2.set_xlim(0.0, 1.0); ax2.set_ylim(-0.1, 4.4)
    ax2.set_xlabel("Model-predicted spin-up probability $p$", fontsize=9.2, color=SLATE)
    ax2.set_ylabel("Penalty for observing spin-up ($y = 1$)", fontsize=9.2, color=SLATE)
    ax2.set_title("(b) Boundary Behavior: Why Count Data Needs Log-Likelihood", fontsize=10.0, fontweight="bold", color=SLATE, pad=7)
    ax2.legend(loc="upper right", fontsize=7.8, frameon=True, facecolor="white")
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)

    plt.tight_layout(w_pad=1.5)
    fig.savefig(os.path.join(FIG_DIR, "r2.1_04_nll_vs_sse.svg"), format="svg", bbox_inches="tight", metadata={"Date": None})
    plt.close(fig)


def fig5_quad_init_opt():
    """Quadrature 4-angle wrapped phase & Step 6 periodic NLL optimization."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 4.8), dpi=160, gridspec_kw={"width_ratios": [1.0, 1.25]})
    fig.patch.set_facecolor("white")

    ax1.set_xlim(-1.50, 1.60); ax1.set_ylim(-1.60, 1.50); ax1.set_aspect("equal"); ax1.axis("off")
    ax1.set_title("(a) Quadrature ($90^\\circ$): 4 Counts $\\to$ Wrapped Phase $\\hat{\\phi}_r$", fontsize=10.0, fontweight="bold", color=SLATE, pad=6)
    ax1.add_patch(Circle((0, 0), 1.0, facecolor="#f8fafc", edgecolor=MUTED, lw=1.3))
    ax1.annotate("", xy=(1.32, 0), xytext=(-1.32, 0), arrowprops=dict(arrowstyle="->", color=MUTED, lw=1.1))
    ax1.annotate("", xy=(0, 1.32), xytext=(0, -1.32), arrowprops=dict(arrowstyle="->", color=MUTED, lw=1.1))
    ax1.text(1.34, -0.06, "$\\cos\\hat{\\Phi}$", fontsize=8.8, color=BLUE, fontweight="bold")
    ax1.text(0.06, 1.32, "$\\sin\\hat{\\Phi}$", fontsize=8.8, color=TEAL, fontweight="bold")
    ax1.text(1.06, 0.16, "$\\alpha=0$\n($p_0$)", fontsize=7.8, color=BLUE, fontweight="bold", ha="center")
    ax1.text(-1.12, 0.18, "$\\alpha=\\pi$\n($p_{180}$)", fontsize=7.8, color=BLUE, fontweight="bold", ha="center")
    ax1.text(0.36, 1.04, "$\\alpha=3\\pi/2$\n($p_{270}$)", fontsize=7.8, color=TEAL, fontweight="bold", ha="center")
    ax1.text(0.34, -1.16, "$\\alpha=\\pi/2$\n($p_{90}$)", fontsize=7.8, color=TEAL, fontweight="bold", ha="center")
    ax1.plot([-1.16, -0.84], [0, 0], color=RED, lw=2.8, zorder=5)
    ax1.text(-1.22, -0.22, "$\\pm\\pi$ cut", fontsize=8.2, color=RED, fontweight="bold", ha="center")

    ang_nom = np.radians(164)
    ang_pert = np.radians(196)
    ax1.annotate("", xy=(np.cos(ang_nom), np.sin(ang_nom)), xytext=(0, 0), arrowprops=dict(arrowstyle="->", color=BLUE, lw=2.4))
    ax1.annotate("", xy=(np.cos(ang_pert), np.sin(ang_pert)), xytext=(0, 0), arrowprops=dict(arrowstyle="->", color=AMBER, lw=2.2, ls="--"))
    ax1.text(-0.52, 0.62, "L:r01 nominal\n$\\theta_1 = \\pi - 0.0264$", fontsize=8.0, color=BLUE, fontweight="bold", ha="center")
    ax1.text(-0.50, -0.66, "Tiny noise crosses cut!\n$\\hat{\\phi}_1$ jumps $+\\pi \\to -\\pi$", fontsize=7.9, color=AMBER, fontweight="bold", ha="center")
    ax1.text(0.05, -1.52, r"$\hat{\phi}_r=\mathrm{wrap}[\mathrm{atan2}(p_{270}-p_{90},p_0-p_{180})-\phi_0]$",
             ha="center", fontsize=8.2, color=SLATE, fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.22", fc="#eff6ff", ec=BLUE))

    g_phys = 0.015514
    g = np.linspace(0.002, 0.030, 500)
    nll_curve = (
        120.0 * (1.0 - np.cos(2 * np.pi * (g - g_phys) / 0.0062))
        + 18.0 * (1.0 - np.cos(2 * np.pi * (g - g_phys) / 0.0115))
        + 1.6e5 * (g - g_phys)**2
    ) / 10.0

    ax2.plot(g * 1e3, nll_curve, color=SLATE, lw=2.3, label="Illustrative surrogate (NOT fitted count NLL)")
    idx_true = np.argmin(np.abs(g - g_phys))
    ax2.scatter([g_phys * 1e3], [nll_curve[idx_true]], color=TEAL, s=75, zorder=6)

    g_init_aware = 0.0144
    idx_ia = np.argmin(np.abs(g - g_init_aware))
    ax2.scatter([g_init_aware * 1e3], [nll_curve[idx_ia]], color=TEAL, marker="D", s=65, zorder=7, label="Illustrative anchor-aware start")
    ax2.annotate("", xy=(g_phys * 1e3 - 0.15, nll_curve[idx_true] + 0.6),
                 xytext=(g_init_aware * 1e3 + 0.1, nll_curve[idx_ia] - 0.4),
                 arrowprops=dict(arrowstyle="->", color=TEAL, lw=2.2))

    g_init_hist = 0.0085
    idx_ih = np.argmin(np.abs(g - g_init_hist))
    sub_mask = (g >= 0.007) & (g <= 0.012)
    g_false_min = g[sub_mask][np.argmin(nll_curve[sub_mask])]
    idx_fm = np.argmin(np.abs(g - g_false_min))
    ax2.scatter([g_init_hist * 1e3], [nll_curve[idx_ih]], color=RED, marker="s", s=65, zorder=7, label="Illustrative historical start")
    ax2.scatter([g_false_min * 1e3], [nll_curve[idx_fm]], color=RED, s=70, zorder=6)
    ax2.annotate("", xy=(g_false_min * 1e3 - 0.15, nll_curve[idx_fm] + 0.8),
                 xytext=(g_init_hist * 1e3 + 0.1, nll_curve[idx_ih] - 0.4),
                 arrowprops=dict(arrowstyle="->", color=RED, lw=2.2))
    ax2.annotate("Step 6 L-BFGS-B\nmay enter another basin\n(schematic; no fit run)",
                 xy=(g_false_min * 1e3, nll_curve[idx_fm]), xytext=(2.6, 22.8),
                 fontsize=8.1, color=RED, fontweight="bold",
                 bbox=dict(boxstyle="round,pad=0.25", fc="#fef2f2", ec=RED),
                 arrowprops=dict(arrowstyle="->", color=RED, lw=1.4))
    ax2.annotate("Illustrative low-energy basin\n$\\hat{\\gamma} \\approx \\gamma_{\\mathrm{phys}} = 15.51\\times 10^{-3}$\n(E4 reported separately: 22/48 to 0/48)",
                 xy=(g_phys * 1e3, nll_curve[idx_true]), xytext=(17.8, 1.5),
                 fontsize=8.0, color=TEAL, fontweight="bold",
                 bbox=dict(boxstyle="round,pad=0.25", fc="#f0fdfa", ec=TEAL),
                 arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.4))
    ax2.set_xlim(2.0, 30.0); ax2.set_ylim(-2.2, 38.0)
    ax2.set_xlabel("Scale parameter $\\gamma$ ($\\times 10^{-3}$ rad / (MHz$\\cdot$nm))  [illustrative 1D slice]", fontsize=9.0, color=SLATE)
    ax2.set_ylabel("Illustrative objective (arbitrary units)", fontsize=9.2, color=SLATE)
    ax2.set_title("(b) Step 6 Optimization: Illustrative Landscape, Different Starting Point", fontsize=10.0, fontweight="bold", color=SLATE, pad=7)
    ax2.legend(loc="upper right", fontsize=7.4, frameon=True, facecolor="white")
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)

    plt.tight_layout(w_pad=1.4)
    fig.savefig(os.path.join(FIG_DIR, "r2.1_05_quad_init_opt.svg"), format="svg", bbox_inches="tight", metadata={"Date": None})
    plt.close(fig)


def fig6_unwrapped_ls_and_nuisance():
    """How UNWRAPPED candidates feed linear least squares + why dx and df are separate."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 4.6), dpi=160, gridspec_kw={"width_ratios": [1.18, 1.05]})
    fig.patch.set_facecolor("white")

    # Panel (a): Wrapped vs Unwrapped -> Linear LS
    x = np.array([1.0, 2.0, 3.0])
    z_true = np.array([3.15, 6.26, 9.39])
    wrapped = (z_true + np.pi) % (2 * np.pi) - np.pi  # [-3.133, -0.023, 3.107]
    z_shift = z_true - 2 * np.pi                      # [-3.133, -0.023, 3.107]

    # Least squares gamma_0 = (x . z) / (x . x)
    g_A = float(np.dot(x, z_true) / np.dot(x, x))
    g_B = float(np.dot(x, z_shift) / np.dot(x, x))
    x_line = np.linspace(0, 3.3, 100)

    ax1.axhline(np.pi, color=RED, ls=":", lw=1.1, alpha=0.65)
    ax1.axhline(-np.pi, color=RED, ls=":", lw=1.1, alpha=0.65)
    ax1.axhspan(-np.pi, np.pi, color="#fef2f2", alpha=0.35, label="Wrapped band $[-\\pi, \\pi)$")

    ax1.scatter(x, wrapped, color=AMBER, marker="s", s=62, zorder=6, label="Wrapped $\\hat{\\phi}_r$ (or shifted candidate B: $k=(0,0,0)$)")
    ax1.scatter(x, z_true, color=BLUE, marker="o", s=65, zorder=6, label="Unwrapped candidate A: $z_r = \\hat{\\phi}_r + 2\\pi k_r$ ($k=(1,1,1)$)")
    ax1.plot(x_line, g_A * x_line, color=BLUE, lw=2.3, label=f"Linear LS on A: $\\gamma^{{(0)}} = {g_A:.2f}$ (illustrative)")
    ax1.plot(x_line, g_B * x_line, color=AMBER, lw=2.2, ls="--", label=f"Linear LS on B: $\\gamma^{{(0)}} = {g_B:.2f}$ (distorted!)")

    for xi, yi_a, yi_b in zip(x, z_true, z_shift):
        ax1.annotate("", xy=(xi, yi_a - 0.35), xytext=(xi, yi_b + 0.35),
                     arrowprops=dict(arrowstyle="<->", color=MUTED, lw=1.1, ls=":"))
    ax1.text(2.12, 3.1, "$+2\\pi$", fontsize=8.5, color=MUTED, fontweight="bold")
    ax1.set_xlim(0.0, 3.4); ax1.set_ylim(-4.4, 15.2)
    ax1.set_xticks([0, 1, 2, 3]); ax1.set_xticklabels(["0", "Route 1", "Route 2", "Route 3"], fontsize=8.5)
    ax1.set_xlabel("Calibration route length (illustrative)", fontsize=9.2, color=SLATE)
    ax1.set_ylabel("Phase target (rad)", fontsize=9.2, color=SLATE)
    ax1.set_title("(a) Linear LS Uses UNWRAPPED Targets $z_r$, NOT Wrapped $\\hat{\\phi}_r$", fontsize=9.8, fontweight="bold", color=SLATE, pad=7)
    ax1.legend(loc="upper left", fontsize=7.3, frameon=True, facecolor="white")
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)

    # Panel (b): Why dx, df, phi0 are SEPARATE parameters in Step 4 Nuisance Anchor Fit
    ax2.set_xlim(0, 10); ax2.set_ylim(0, 10); ax2.axis("off")
    ax2.set_title("(b) Step 4 Nuisance Anchors (`a01..a05`): Why $\\delta x, \\delta f, \\phi_0$ Separate", fontsize=9.7, fontweight="bold", color=SLATE, pad=7)

    ncards = [
        (7.1, "#eff6ff", BLUE, "1. Position shift $\\delta x$ (nm)",
         "Enters INSIDE $f_L(x + \\delta x)$ integral $\\Rightarrow$ route-shape dependent!\nAlready includes any frequency change caused by shifting $x$."),
        (4.1, "#f0fdfa", TEAL, "2. Uniform frequency offset $\\delta f$ (MHz)",
         "Spatially uniform drift (e.g., external $B$-field / LO detuning)\n$\\Rightarrow$ phase $= 2\\pi \\cdot 10^{-3} \\cdot \\delta f \\cdot T_r$ (purely linear in duration $T_r$)."),
        (1.1, "#f5f3ff", PURPLE, "3. Global readout phase $\\phi_0$ (rad)",
         "Constant phase offset identical on ALL routes ($\\partial\\Phi/\\partial\\phi_0 = 1$).\n5 dedicated anchors (`a01..a05`: 4 long + 1 short) give local rank check = 3"),
    ]
    for y0, bg, ec, title, desc in ncards:
        ax2.add_patch(FancyBboxPatch((0.2, y0), 9.6, 2.35, boxstyle="round,pad=0.2",
                                     facecolor=bg, edgecolor=ec, lw=1.5))
        ax2.text(0.55, y0 + 1.85, title, fontsize=8.8, color=ec, fontweight="bold")
        ax2.text(0.55, y0 + 0.80, desc, fontsize=7.8, color=SLATE, va="center", linespacing=1.35)

    plt.tight_layout(w_pad=1.4)
    fig.savefig(os.path.join(FIG_DIR, "r2.1_06_unwrapped_ls_and_nuisance.svg"), format="svg", bbox_inches="tight", metadata={"Date": None})
    plt.close(fig)


def main():
    fig1_workflow()
    fig2_profile_and_routes()
    fig3_pchip_vs_linear()
    fig4_nll_vs_sse()
    fig5_quad_init_opt()
    fig6_unwrapped_ls_and_nuisance()
    print("Generated 6 SVG figures for Paper 1 R2-1 in", FIG_DIR)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", default=FIG_DIR)
    FIG_DIR = parser.parse_args().output_dir
    os.makedirs(FIG_DIR, exist_ok=True)
    main()
