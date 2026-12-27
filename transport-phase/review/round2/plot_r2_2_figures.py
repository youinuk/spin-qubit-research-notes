"""Generate all 5 SVG figures for Paper 1 Round 2, Section R2-2
(Step 4 nuisance freeze, Step 5 family separation & beam search, -2pi drag & E2->E3 gauge,
Step 6 B3D vs B3T design matrix & identifiability, Ridge curvature geometry & 3-route example,
Historical offset bug & Exact McNemar 2x2).
"""
import os
import argparse
import numpy as np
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


def fig1_families_and_beam():
    """Why Long & Short must be separated + Beam Search Tree (beam_width=40)."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.0, 4.8), dpi=160, gridspec_kw={"width_ratios": [1.02, 1.25]})
    fig.patch.set_facecolor("white")

    all_13 = np.linspace(38.07, 106.11, 13)
    cal_idx = [0, 1, 3, 4, 6, 7, 9, 10, 12]
    x_cal = all_13[cal_idx]
    th_long = 3.115 * (x_cal - 32.4) / (38.07 - 32.4) * (1.0 + 0.04 * np.sin((x_cal - 32.4) / 25.0))
    th_short = 0.0697 * th_long

    idx_inter = np.arange(1, 19)
    th_inter = np.empty(18)
    th_inter[0::2] = th_long
    th_inter[1::2] = th_short

    ax1.plot(idx_inter, th_inter, color=RED, lw=1.6, ls=":", alpha=0.85, label="Mixed together: zig-zag (3.12 $\\to$ 0.22 $\\to$ 6.21 $\\to$ 0.43...)")
    ax1.plot(idx_inter[0::2], th_long, "o-", color=BLUE, lw=2.3, ms=5.5, label="Long family alone (9 routes): strictly monotone")
    ax1.plot(idx_inter[1::2], th_short, "s-", color=TEAL, lw=2.3, ms=5.5, label="Short family alone (9 routes): strictly monotone")
    ax1.annotate("Same endpoint $x_r$,\n14$\\times$ shorter duration!\n$\\Rightarrow$ breaks monotonicity\n& $x_i - x_{i-1} = 0$",
                 xy=(6, th_inter[5]), xytext=(1.2, 23.5),
                 fontsize=8.0, color=RED, fontweight="bold",
                 bbox=dict(boxstyle="round,pad=0.28", fc="#fef2f2", ec=RED),
                 arrowprops=dict(arrowstyle="->", color=RED, lw=1.4))
    ax1.set_title("(a) Why Long & Short Families Are Unwrapped Separately", fontsize=10.1, fontweight="bold", color=SLATE, pad=7)
    ax1.set_xlabel("Calibration route index (interleaved L1, S1, L2, S2, ...)", fontsize=9.0, color=SLATE)
    ax1.set_ylabel("Unwrapped phase $\\theta_r$ (rad)", fontsize=9.2, color=SLATE)
    ax1.set_xlim(0.5, 18.5); ax1.set_ylim(-2, 50)
    ax1.legend(loc="upper left", fontsize=7.5, frameon=True, facecolor="white")
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)

    ax2.set_xlim(0, 11.0); ax2.set_ylim(-0.3, 10.2); ax2.axis("off")
    ax2.set_title("(b) Beam Search (beam_width=40): 1 Candidate = 9-Route Sequence", fontsize=10.0, fontweight="bold", color=SLATE, pad=7)
    cols_x = [1.0, 3.25, 6.0, 9.45]
    col_titles = ["Route 1\n(r01)", "Route 2\n(r02)", "Route 3\n(r04)", "Route 9\n(r13)"]
    for cx, ct in zip(cols_x, col_titles):
        ax2.text(cx, 9.45, ct, ha="center", va="center", fontsize=8.6, color=SLATE, fontweight="bold")
    ax2.add_patch(Circle((cols_x[0], 5.4), 0.44, facecolor="#fef2f2", edgecolor=RED, lw=2.0, zorder=5))
    ax2.text(cols_x[0], 5.4, "$k_1=0$", ha="center", va="center", fontsize=7.5, color=RED, fontweight="bold", zorder=6)
    ax2.text(cols_x[0], 4.25, "1 start\n(forced!)", ha="center", fontsize=7.4, color=RED, fontweight="bold")

    r2_ys = [7.6, 5.4, 3.2]
    r2_lbls = ["$k_2=0$", "$k_2=1$", "$k_2=2$"]
    for ry, rl in zip(r2_ys, r2_lbls):
        ax2.plot([cols_x[0]+0.44, cols_x[1]-0.44], [5.4, ry], color=BLUE, lw=1.6)
        ax2.add_patch(Circle((cols_x[1], ry), 0.44, facecolor="#eff6ff", edgecolor=BLUE, lw=1.6, zorder=5))
        ax2.text(cols_x[1], ry, rl, ha="center", va="center", fontsize=7.5, color=BLUE, fontweight="bold", zorder=6)
    ax2.text(cols_x[1], 1.75, "Try $k_2\\in[-2,24]$\nKeep monotone", ha="center", fontsize=7.3, color=MUTED)

    r3_specs = [(8.3, True, 0), (7.1, False, 0), (6.0, True, 1), (4.8, True, 1), (3.7, False, 2), (2.5, True, 2)]
    for ry, keep, parent_i in r3_specs:
        col = TEAL if keep else "#cbd5e1"
        ls = "-" if keep else ":"
        ax2.plot([cols_x[1]+0.44, cols_x[2]-0.32], [r2_ys[parent_i], ry], color=col, lw=1.5 if keep else 1.1, ls=ls)
        ax2.add_patch(Circle((cols_x[2], ry), 0.30, facecolor="#f0fdfa" if keep else "#f8fafc", edgecolor=col, lw=1.5, zorder=5))
        ax2.text(cols_x[2], ry, "OK" if keep else "X", ha="center", va="center", fontsize=6.8, color=col, fontweight="bold", zorder=6)

    ax2.text(cols_x[2] + 0.65, 1.35, "Score = $\\sum(\\mathrm{slope}_i - \\mathrm{slope}_{i-1})^2$\nKeep ONLY top 40 (beam_width)",
             ha="center", fontsize=7.3, color=TEAL, fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.22", fc="#f0fdfa", ec=TEAL))
    ax2.text(7.35, 5.4, "$\\cdots$", ha="center", va="center", fontsize=18, color=MUTED)

    ax2.add_patch(FancyBboxPatch((8.1, 2.7), 2.7, 5.4, boxstyle="round,pad=0.18", facecolor="#eff6ff", edgecolor=BLUE, lw=1.6))
    ax2.text(9.45, 7.6, "Up to 40 Sequences", ha="center", fontsize=8.4, color=BLUE, fontweight="bold")
    seq_lines = ["rank 0: $[z_1,\\dots,z_9]^{(0)}$", "rank 1: $[z_1,\\dots,z_9]^{(1)}$",
                 "rank 2: $[z_1,\\dots,z_9]^{(2)}$", "$\\vdots$", "rank 39: $[z_1,\\dots,z_9]^{(39)}$"]
    for idx_s, sl in enumerate(seq_lines):
        ax2.text(9.45, 6.6 - idx_s*0.85, sl, ha="center", va="center",
                 fontsize=7.3, color=RED if idx_s < 2 else SLATE, fontweight="bold" if idx_s < 2 else "normal")
    ax2.text(5.5, 0.15, "At most 40 $\\times$ 40 = 1600 pairs. limited3 uses ONLY rank pairs (0,0), (1,0), (0,1).",
             ha="center", fontsize=7.8, color=SLATE, fontweight="bold")

    plt.tight_layout(w_pad=1.4)
    fig.savefig(os.path.join(FIG_DIR, "r2.2_01_families_and_beam.svg"), format="svg", bbox_inches="tight", metadata={"Date": None})
    plt.close(fig)


def fig2_shift_and_gauge():
    """Why r01 crossing +/-pi drags ALL routes by -2pi + E2 absolute 15/24; E2 posthoc relative 24/24."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.9), dpi=160, gridspec_kw={"width_ratios": [1.08, 1.22]})
    fig.patch.set_facecolor("white")

    x3 = np.array([1, 2, 3])
    z_true = np.array([3.15, 6.26, 9.39])
    y_wrap = (z_true + np.pi) % (2 * np.pi) - np.pi
    z_beam_rank0 = y_wrap + 2 * np.pi * np.array([0, 0, 0])
    z_beam_bad   = y_wrap + 2 * np.pi * np.array([0, 1, 1])

    ax1.axhline(np.pi, color=RED, ls=":", lw=1.1, alpha=0.6)
    ax1.axhline(-np.pi, color=RED, ls=":", lw=1.1, alpha=0.6)
    ax1.plot(x3, z_true, "o--", color=BLUE, lw=2.3, ms=7, label="True unwrapped ($k=[1,1,1]$): NEVER generated!")
    ax1.plot(x3, z_beam_bad, "^:", color=RED, lw=2.0, ms=6.5, label="Alternative lift ($k=[0,1,1]$): higher cost")
    ax1.plot(x3, z_beam_rank0, "s-", color=AMBER, lw=2.6, ms=7, label="Relative lift ($k=[0,0,0]$): lower slope cost")

    ax1.text(1.22, 1.7, "jump $+9.39$\n(huge kink!)", fontsize=7.7, color=RED, fontweight="bold", ha="left",
             bbox=dict(boxstyle="round,pad=0.14", fc="white", ec="none", alpha=0.85))
    ax1.text(2.42, 8.75, "step $+3.13$", fontsize=7.8, color=BLUE, fontweight="bold", ha="center")
    ax1.text(1.55, -2.65, "step $+3.11$", fontsize=7.9, color=AMBER, fontweight="bold", ha="center")
    ax1.text(2.55, 0.45, "step $+3.13$\n(smooth!)", fontsize=7.9, color=AMBER, fontweight="bold", ha="center")
    for xi, yt, yb in zip(x3, z_true, z_beam_rank0):
        ax1.annotate("", xy=(xi + 0.08, yb + 0.4), xytext=(xi + 0.08, yt - 0.4),
                     arrowprops=dict(arrowstyle="<->", color=PURPLE, lw=1.3, ls="--"))
    ax1.text(3.16, 6.2, "$-2\\pi$\nshift\non ALL\nroutes!", fontsize=8.1, color=PURPLE, fontweight="bold", va="center")
    ax1.annotate("Forced start:\n$k_1 = 0$ ($-3.13$)", xy=(1.0, -3.13), xytext=(1.18, -4.65),
                 fontsize=8.0, color=RED, fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color=RED, lw=1.4))
    ax1.set_xlim(0.75, 3.60); ax1.set_ylim(-5.4, 13.8)
    ax1.set_xticks([1, 2, 3]); ax1.set_xticklabels(["Route 1\n(r01)", "Route 2\n(r02)", "Route 3\n(r04)"], fontsize=8.8)
    ax1.set_ylabel("Unwrapped phase $z_r$ (rad)", fontsize=9.3, color=SLATE)
    ax1.set_title("(a) Common Winding Shift Within a Relative Class", fontsize=9.7, fontweight="bold", color=SLATE, pad=7)
    ax1.legend(loc="upper left", fontsize=7.3, frameon=True, facecolor="white")
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)

    ax2.set_xlim(0, 11.2); ax2.set_ylim(0, 10); ax2.axis("off")
    ax2.set_title("(b) E2 Absolute 15/24 vs Posthoc Relative 24/24", fontsize=9.7, fontweight="bold", color=SLATE, pad=7)
    ax2.add_patch(FancyBboxPatch((0.2, 6.85), 10.8, 2.7, boxstyle="round,pad=0.2", facecolor="#f8fafc", edgecolor=SLATE, lw=1.4))
    ax2.text(0.55, 9.05, "E2 had 24 synthetic realizations (24 seeds):", fontsize=8.5, color=SLATE, fontweight="bold")
    ax2.text(0.55, 8.15, "15 seeds: absolute first winding 0 (compatible with fixed start)", fontsize=7.7, color=TEAL, fontweight="bold")
    ax2.text(0.55, 7.28, "9 seeds: absolute first winding 1 (incompatible with fixed start)", fontsize=7.7, color=RED, fontweight="bold")

    ax2.add_patch(FancyBboxPatch((0.2, 3.65), 10.8, 2.7, boxstyle="round,pad=0.2", facecolor="#fef2f2", edgecolor=RED, lw=1.4))
    ax2.text(0.55, 5.88, "E2 Metric (truth_branch_present: exact absolute $k$)", fontsize=8.5, color=RED, fontweight="bold")
    ax2.text(0.55, 5.05, "Truth target:     $k_{\\mathrm{true}} = [\\mathbf{1},\\ 1,\\ 1,\\ 2,\\ 2,\\ 3,\\dots]$", fontsize=7.9, color=SLATE)
    ax2.text(0.55, 4.38, "Relative candidate:    $k_{\\mathrm{cand}} = [\\mathbf{0},\\ 0,\\ 0,\\ 1,\\ 1,\\ 2,\\dots]$  $\\Rightarrow$ NOT EQUAL (Miss)", fontsize=7.9, color=RED, fontweight="bold")
    ax2.text(0.55, 3.83, "Result: 15/24 = 62.5% < 80% gate $\\Rightarrow$ E2 interpretation suspended!", fontsize=7.7, color=SLATE)

    ax2.add_patch(FancyBboxPatch((0.2, 0.35), 10.8, 2.8, boxstyle="round,pad=0.2", facecolor="#f0fdfa", edgecolor=TEAL, lw=1.5))
    ax2.text(0.55, 2.68, "E2 posthoc metric (relative-class: $k - k[0]$)", fontsize=8.4, color=TEAL, fontweight="bold")
    ax2.text(0.55, 1.88, "Relative truth:   $k_{\\mathrm{true}} - 1 = [0,\\ 0,\\ 0,\\ 1,\\ 1,\\ 2,\\dots]$", fontsize=7.9, color=SLATE)
    ax2.text(0.55, 1.24, "Relative candidate: $k_{\\mathrm{cand}} - 0 = [0,\\ 0,\\ 0,\\ 1,\\ 1,\\ 2,\\dots]$  $\\Rightarrow$ RELATIVE MATCH", fontsize=7.9, color=TEAL, fontweight="bold")
    ax2.text(0.55, 0.60, "E2 posthoc: 24/24 relative; fresh E3: 46/48. E2 gate stays failed.", fontsize=7.7, color=TEAL, fontweight="bold")

    plt.tight_layout(w_pad=1.4)
    fig.savefig(os.path.join(FIG_DIR, "r2.2_02_shift_and_gauge.svg"), format="svg", bbox_inches="tight", metadata={"Date": None})
    plt.close(fig)


def fig3_design_matrix_and_mimic():
    """B3D vs B3T _design_matrix block structure + Why Q*c mimics S_r (2.41% vs 65.64%)."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.9), dpi=160, gridspec_kw={"width_ratios": [1.08, 1.15]})
    fig.patch.set_facecolor("white")

    ax1.set_xlim(0, 12.2); ax1.set_ylim(0, 10.2); ax1.axis("off")
    ax1.set_title("(a) `_design_matrix()`: Matrix $X$ Holds Coefficients of $\\beta$", fontsize=10.0, fontweight="bold", color=SLATE, pad=6)

    ax1.text(0.2, 9.5, "B3D: 7 free params  $\\beta = [\\gamma_L,\\ \\gamma_S,\\ c_1..c_5]^T$", fontsize=8.8, color=BLUE, fontweight="bold")
    bx, by = 0.6, 5.55
    ax1.add_patch(Rectangle((bx, by + 1.6), 1.5, 1.6, facecolor="#dbeafe", edgecolor=BLUE, lw=1.4))
    ax1.text(bx + 0.75, by + 2.4, "$\\mathbf{s}$", ha="center", va="center", fontsize=10, color=BLUE, fontweight="bold")
    ax1.add_patch(Rectangle((bx + 1.5, by + 1.6), 1.5, 1.6, facecolor="#f1f5f9", edgecolor=MUTED, lw=1.1))
    ax1.text(bx + 2.25, by + 2.4, "$\\mathbf{0}$", ha="center", va="center", fontsize=9.5, color=MUTED)
    ax1.add_patch(Rectangle((bx + 3.0, by + 1.6), 2.5, 1.6, facecolor="#fffbeb", edgecolor=AMBER, lw=1.4))
    ax1.text(bx + 4.25, by + 2.4, "$Q$ (5 cols)", ha="center", va="center", fontsize=9, color=AMBER, fontweight="bold")
    ax1.add_patch(Rectangle((bx, by), 1.5, 1.6, facecolor="#f1f5f9", edgecolor=MUTED, lw=1.1))
    ax1.text(bx + 0.75, by + 0.8, "$\\mathbf{0}$", ha="center", va="center", fontsize=9.5, color=MUTED)
    ax1.add_patch(Rectangle((bx + 1.5, by), 1.5, 1.6, facecolor="#e0e7ff", edgecolor=PURPLE, lw=1.4))
    ax1.text(bx + 2.25, by + 0.8, "$\\mathbf{s}$", ha="center", va="center", fontsize=10, color=PURPLE, fontweight="bold")
    ax1.add_patch(Rectangle((bx + 3.0, by), 2.5, 1.6, facecolor="#fffbeb", edgecolor=AMBER, lw=1.4))
    ax1.text(bx + 4.25, by + 0.8, "$Q$ (same!)", ha="center", va="center", fontsize=9, color=AMBER, fontweight="bold")
    ax1.text(bx - 0.12, by + 2.4, "Long\n(9)", ha="right", va="center", fontsize=7.6, color=SLATE, fontweight="bold")
    ax1.text(bx - 0.12, by + 0.8, "Short\n(9)", ha="right", va="center", fontsize=7.6, color=SLATE, fontweight="bold")
    ax1.text(bx + 0.75, by + 3.42, "col 0", ha="center", fontsize=7.4, color=BLUE)
    ax1.text(bx + 2.25, by + 3.42, "col 1", ha="center", fontsize=7.4, color=PURPLE)
    ax1.text(bx + 4.25, by + 3.42, "cols 2..6", ha="center", fontsize=7.4, color=AMBER)
    ax1.text(bx + 5.85, by + 1.6, "$\\times$", ha="center", va="center", fontsize=12, color=SLATE)
    ax1.add_patch(FancyBboxPatch((bx + 6.25, by + 0.35), 1.35, 2.5, boxstyle="round,pad=0.1", facecolor=LIGHT_BG, edgecolor=SLATE, lw=1.2))
    ax1.text(bx + 6.92, by + 2.4, "$\\gamma_L$", ha="center", va="center", fontsize=9.2, color=BLUE, fontweight="bold")
    ax1.text(bx + 6.92, by + 1.6, "$\\gamma_S$", ha="center", va="center", fontsize=9.2, color=PURPLE, fontweight="bold")
    ax1.text(bx + 6.92, by + 0.8, "$\\mathbf{c}$", ha="center", va="center", fontsize=9.5, color=AMBER, fontweight="bold")
    ax1.text(bx + 7.95, by + 1.6, "$=$", ha="center", va="center", fontsize=12, color=SLATE)
    ax1.text(bx + 8.35, by + 2.4, "$\\gamma_L \\mathbf{s} + Q\\mathbf{c}$", va="center", fontsize=9.2, color=SLATE, fontweight="bold")
    ax1.text(bx + 8.35, by + 0.8, "$\\gamma_S \\mathbf{s} + Q\\mathbf{c}$", va="center", fontsize=9.2, color=SLATE, fontweight="bold")

    ax1.text(0.2, 4.55, "B3T: 6 free params  $\\beta = [\\gamma_L,\\ c_1..c_5]^T$  ($\\gamma_S = r_{\\mathrm{nom}}\\gamma_L$)", fontsize=8.8, color=TEAL, fontweight="bold")
    by2 = 0.65
    ax1.add_patch(Rectangle((bx, by2 + 1.6), 2.3, 1.6, facecolor="#ccfbf1", edgecolor=TEAL, lw=1.5))
    ax1.text(bx + 1.15, by2 + 2.4, "$\\mathbf{s}$", ha="center", va="center", fontsize=10, color=TEAL, fontweight="bold")
    ax1.add_patch(Rectangle((bx + 2.3, by2 + 1.6), 2.5, 1.6, facecolor="#fffbeb", edgecolor=AMBER, lw=1.4))
    ax1.text(bx + 3.55, by2 + 2.4, "$Q$ (5 cols)", ha="center", va="center", fontsize=9, color=AMBER, fontweight="bold")
    ax1.add_patch(Rectangle((bx, by2), 2.3, 1.6, facecolor="#ccfbf1", edgecolor=TEAL, lw=1.5))
    ax1.text(bx + 1.15, by2 + 0.8, "$r_{\\mathrm{nom}} \\mathbf{s}$", ha="center", va="center", fontsize=9.6, color=TEAL, fontweight="bold")
    ax1.add_patch(Rectangle((bx + 2.3, by2), 2.5, 1.6, facecolor="#fffbeb", edgecolor=AMBER, lw=1.4))
    ax1.text(bx + 3.55, by2 + 0.8, "$Q$ (same!)", ha="center", va="center", fontsize=9, color=AMBER, fontweight="bold")
    ax1.text(bx - 0.12, by2 + 2.4, "Long\n(9)", ha="right", va="center", fontsize=7.6, color=SLATE, fontweight="bold")
    ax1.text(bx - 0.12, by2 + 0.8, "Short\n(9)", ha="right", va="center", fontsize=7.6, color=SLATE, fontweight="bold")
    ax1.text(bx + 1.15, by2 + 3.42, "col 0 (linked)", ha="center", fontsize=7.4, color=TEAL)
    ax1.text(bx + 3.55, by2 + 3.42, "cols 1..5", ha="center", fontsize=7.4, color=AMBER)
    ax1.text(bx + 5.2, by2 + 1.6, "$\\times$", ha="center", va="center", fontsize=12, color=SLATE)
    ax1.add_patch(FancyBboxPatch((bx + 5.6, by2 + 0.65), 1.25, 1.9, boxstyle="round,pad=0.1", facecolor=LIGHT_BG, edgecolor=SLATE, lw=1.2))
    ax1.text(bx + 6.22, by2 + 2.05, "$\\gamma_L$", ha="center", va="center", fontsize=9.2, color=TEAL, fontweight="bold")
    ax1.text(bx + 6.22, by2 + 1.15, "$\\mathbf{c}$", ha="center", va="center", fontsize=9.5, color=AMBER, fontweight="bold")
    ax1.text(bx + 7.25, by2 + 1.6, "$=$", ha="center", va="center", fontsize=12, color=SLATE)
    ax1.text(bx + 7.65, by2 + 2.4, "$\\gamma_L \\mathbf{s} + Q\\mathbf{c}$", va="center", fontsize=9.2, color=SLATE, fontweight="bold")
    ax1.text(bx + 7.65, by2 + 0.8, "$r_{\\mathrm{nom}}\\gamma_L \\mathbf{s} + Q\\mathbf{c}$", va="center", fontsize=9.0, color=TEAL, fontweight="bold")

    ax2.set_xlim(0, 10.6); ax2.set_ylim(0, 10.2); ax2.axis("off")
    ax2.set_title("(b) Why $Q\\mathbf{c}$ Mimics $\\gamma S_r$ (2.41%) vs. B3T Breaks It (65.64%)", fontsize=9.8, fontweight="bold", color=SLATE, pad=6)
    cards = [
        (6.95, "#fef2f2", RED, "1. Long-only B3 residual 2.41%; B3D common-scale direction",
         "Long-only projection leaves 2.4055% relative residual.\nIn B3D, shifting $\\Delta\\gamma_L = \\Delta\\gamma_S$ equally on Long & Short is\nnearly canceled by $-\\Delta(Q\\mathbf{c})$ $\\Rightarrow$ weak identifiability (long-only cond 190.35)."),
        (3.65, "#f0fdfa", TEAL, "2. B3T with Duration-Independent $Q$  [Residual 65.64%]",
         "Physics term shrinks 14$\\times$ on Short ($r_{\\mathrm{nom}} \\approx 0.07$), while\nduration-independent $Q\\mathbf{c}$ stays 1$\\times$ (identical on Long & Short).\n$Q\\mathbf{c}$ CANNOT mimic a 14:1 Long/Short contrast! (cond 77.1)."),
        (0.35, "#fffbeb", AMBER, "3. Caveat: If $Q$ Were Also Duration-Scaled  [Back to 2.41%!]",
         "If $Q$ also scaled by $r_{\\mathrm{nom}}$ on Short ($r_{\\mathrm{nom}} Q\\mathbf{c}$), BOTH physics\nand correction shrink 14$\\times$ together $\\Rightarrow$ no contrast left!\nThus B3T identifiability gain depends on $Q$ being duration-independent."),
    ]
    for y0, bg, ec, title, desc in cards:
        ax2.add_patch(FancyBboxPatch((0.2, y0), 10.2, 2.75, boxstyle="round,pad=0.2", facecolor=bg, edgecolor=ec, lw=1.5))
        ax2.text(0.55, y0 + 2.25, title, fontsize=8.4, color=ec, fontweight="bold")
        ax2.text(0.55, y0 + 0.98, desc, fontsize=7.7, color=SLATE, va="center", linespacing=1.38)

    plt.tight_layout(w_pad=1.3)
    fig.savefig(os.path.join(FIG_DIR, "r2.2_03_design_matrix_and_mimic.svg"), format="svg", bbox_inches="tight", metadata={"Date": None})
    plt.close(fig)


def fig4_ridge_geometry_and_example(save_preview_png=None):
    """Why adding lambda to X^T X bends a flat valley into a bowl (NOT a vertical lift!)
    + Concrete 3-route numeric example (normal vs -2pi shifted vs anchor-aware).
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.9), dpi=160, gridspec_kw={"width_ratios": [1.08, 1.15]})
    fig.patch.set_facecolor("white")

    # Panel (a): 1D slice along the flat (weak) direction u
    u = np.linspace(-3.0, 3.0, 400)
    J_data = 0.05 * (u - 0.8)**2          # very flat valley (curvature 0.05)
    J_lift = J_data + 1.5                 # adding constant +lambda to HEIGHT (stays flat!)
    J_ridge = J_data + 0.5 * u**2         # adding +lambda to MATRIX diagonal -> adds bowl 0.5*u^2!

    ax1.plot(u, J_data, color=SLATE, lw=2.4, label="Data loss $\\|X\\beta - y\\|^2$ (flat trough: curvature $\\sigma_{\\min}^2 \\approx 0.05$)")
    ax1.plot(u, J_lift, color=MUTED, lw=2.0, ls="--", label="Vertical lift $J(\\beta) + \\lambda$ (NOT Ridge — still flat!)")
    ax1.plot(u, J_ridge, color=TEAL, lw=2.8, label="Illustrative correction-only ridge")
    ax1.plot(u, 0.5 * u**2, color=AMBER, lw=1.6, ls=":", label="Example directional penalty $0.5u^2$")

    # Mark minima
    u_min_data = 0.8
    u_min_ridge = (0.05 * 0.8) / (0.05 + 0.5)
    ax1.scatter([u_min_data], [0.0], color=SLATE, s=55, zorder=6)
    ax1.scatter([u_min_ridge], [0.05*(u_min_ridge-0.8)**2 + 0.5*u_min_ridge**2], color=TEAL, s=65, zorder=6)

    ax1.annotate("Adding $\\lambda D$ to $X^T X$\nchanges directional curvature,\nNOT constant height!",
                 xy=(2.0, 0.05*(2.0-0.8)**2 + 0.5*2.0**2), xytext=(-2.15, 2.75),
                 fontsize=8.1, color=TEAL, fontweight="bold",
                 bbox=dict(boxstyle="round,pad=0.28", fc="#f0fdfa", ec=TEAL),
                 arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.4))
    ax1.annotate("Stays just as flat!", xy=(-2.1, 0.05*(-2.1-0.8)**2 + 1.5), xytext=(-2.90, 2.45),
                 fontsize=7.8, color=MUTED, fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color=MUTED, lw=1.2))

    ax1.set_xlim(-3.0, 3.0); ax1.set_ylim(-0.25, 5.8)
    ax1.set_xlabel("Weak parameter direction $u$ (e.g., $\\gamma\\uparrow, c\\downarrow$ trade-off)", fontsize=9.0, color=SLATE)
    ax1.set_ylabel("Loss function value $J(\\beta)$", fontsize=9.2, color=SLATE)
    ax1.set_title("(a) Ridge Geometry: Curvature Boost ($\\lambda c^2$) vs. Vertical Lift", fontsize=9.9, fontweight="bold", color=SLATE, pad=7)
    ax1.legend(loc="upper right", fontsize=7.1, frameon=True, facecolor="white")
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)

    # Panel (b): Concrete 3-route numeric example with Paper 1's actual gamma_phys = 0.015514
    S = np.array([200.0, 400.0, 600.0])
    q = np.array([0.4, 0.8, 1.0])
    X = np.column_stack([S, q])
    y_norm = np.array([3.10, 6.21, 9.31])
    y_shift = y_norm - 2.0 * np.pi
    P = np.diag([0.0, 1.0])
    X_aug = np.vstack([X, P])
    pinv_aug = np.linalg.pinv(X_aug)
    b_norm = pinv_aug @ np.concatenate([y_norm, [0.0, 0.0]])
    b_shift = pinv_aug @ np.concatenate([y_shift, [0.0, 0.0]])

    # Anchor-aware preview (subtract route 2: index 1)
    X_diff = np.vstack([X[0] - X[1], X[2] - X[1]])
    y_diff = np.array([y_shift[0] - y_shift[1], y_shift[2] - y_shift[1]])
    b_aware = np.linalg.pinv(np.vstack([X_diff, P])) @ np.concatenate([y_diff, [0.0, 0.0]])

    labels = ["Nominal\n$\\gamma_{\\mathrm{phys}}$", "Historical\n(Normal)", "Historical\n($-2\\pi$ shift!)", "Anchor-aware\n($-2\\pi$ shift)"]
    vals = [15.514, b_norm[0]*1e3, b_shift[0]*1e3, b_aware[0]*1e3]
    cols = [SLATE, BLUE, RED, TEAL]
    xp = np.arange(len(labels))

    bars = ax2.bar(xp, vals, width=0.56, color=cols, alpha=0.88, edgecolor=SLATE, lw=1.0)
    ax2.axhline(15.514, color=SLATE, ls="--", lw=1.2, alpha=0.7)
    for b, v, col in zip(bars, vals, cols):
        ax2.text(b.get_x() + b.get_width()/2, v + 0.45, f"{v:.3f}", ha="center", va="bottom",
                 fontsize=8.6, color=col, fontweight="bold")

    ax2.annotate("Shifted to about 1/6 of nominal!\n($c^{(0)} = -0.354$)\nNo final NLL fit in this example",
                 xy=(2, vals[2] + 1.2), xytext=(1.35, 9.8),
                 fontsize=8.0, color=RED, fontweight="bold",
                 bbox=dict(boxstyle="round,pad=0.25", fc="#fef2f2", ec=RED),
                 arrowprops=dict(arrowstyle="->", color=RED, lw=1.4))
    ax2.annotate("Same differenced start\n(up to roundoff)", xy=(3, vals[3] - 0.3), xytext=(2.48, 17.7),
                 fontsize=8.0, color=TEAL, fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.3))

    ax2.set_xticks(xp); ax2.set_xticklabels(labels, fontsize=8.4, fontweight="bold")
    ax2.set_ylim(0, 20.5)
    ax2.set_ylabel("Initial scale $\\gamma^{(0)}$ ($\\times 10^{-3}$ rad / (MHz$\\cdot$nm))", fontsize=9.0, color=SLATE)
    ax2.set_title("(b) 3-Route Numerical Example ($S=[200,400,600],\\ \\lambda=1$)", fontsize=9.8, fontweight="bold", color=SLATE, pad=7)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)

    plt.tight_layout(w_pad=1.4)
    fig.savefig(os.path.join(FIG_DIR, "r2.2_04_ridge_geometry_and_example.svg"), format="svg", bbox_inches="tight", metadata={"Date": None})
    if save_preview_png:
        fig.savefig(save_preview_png, dpi=145, bbox_inches="tight")
    plt.close(fig)


def fig5_ridge_offset_mcnemar():
    """Historical target = branch - offset bug + Exact McNemar 2x2 table."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.9), dpi=160, gridspec_kw={"width_ratios": [1.15, 1.05]})
    fig.patch.set_facecolor("white")

    ax1.set_xlim(0, 11.2); ax1.set_ylim(0, 10.2); ax1.axis("off")
    ax1.set_title("(a) Historical Linear Init: Why `target = branch - offset` Fails", fontsize=9.9, fontweight="bold", color=SLATE, pad=6)
    ax1.add_patch(FancyBboxPatch((0.25, 6.75), 10.7, 2.75, boxstyle="round,pad=0.2", facecolor="#fffbeb", edgecolor=AMBER, lw=1.5))
    ax1.text(0.6, 8.95, "1. What `offset` actually is (NOT the $2\\pi$ winding shift!)", fontsize=8.7, color=AMBER, fontweight="bold")
    ax1.text(0.6, 8.10, "offset $= 2\\pi \\cdot 10^{-3} \\cdot \\delta f \\cdot T_r$   (known Step 4 frequency-drift phase only)", fontsize=8.0, color=SLATE)
    ax1.text(0.6, 7.25, "branch $= \\theta_{\\mathrm{true}} - 2\\pi$   $\\Rightarrow$   target $=$ branch $-$ offset STILL has $-2\\pi$!", fontsize=8.0, color=RED, fontweight="bold")

    ax1.add_patch(FancyBboxPatch((0.25, 3.25), 10.7, 2.95, boxstyle="round,pad=0.2", facecolor="#eff6ff", edgecolor=BLUE, lw=1.5))
    ax1.text(0.6, 5.68, "2. `_linear_map()` & `initial = pinv_aug @ aug_target`", fontsize=8.7, color=BLUE, fontweight="bold")
    ax1.text(0.6, 4.86, "Solves:  $\\min_{\\gamma, \\mathbf{c}}\\; \\|X\\beta - \\mathrm{target}\\|^2 + \\lambda \\|\\mathbf{c}\\|^2$   (penalty $= 0$ on $\\gamma$, $\\sqrt{\\lambda}$ on $\\mathbf{c}$!)", fontsize=7.9, color=SLATE)
    ax1.text(0.6, 4.10, "Stack rows:  augmented $=$ vstack($X$, diag($0,\\dots,\\sqrt{\\lambda}$)),  aug_target $=$ [target; 0]", fontsize=7.8, color=SLATE)
    ax1.text(0.6, 3.48, "One matrix multiply (`pinv_aug @ aug_target`) gives initial $(\\gamma^{(0)}, \\mathbf{c}^{(0)})$.", fontsize=7.8, color=MUTED)

    ax1.add_patch(FancyBboxPatch((0.25, 0.35), 10.7, 2.35, boxstyle="round,pad=0.2", facecolor="#fef2f2", edgecolor=RED, lw=1.5))
    ax1.text(0.6, 2.22, "3. Why the $-2\\pi$ shift distorts `initial`", fontsize=8.7, color=RED, fontweight="bold")
    ax1.text(0.6, 1.42, "No free intercept in the anchored linear model:", fontsize=8.0, color=SLATE)
    ax1.text(0.6, 0.72, "Shifted targets can distort the start; final NLL fit is separate.", fontsize=8.0, color=RED, fontweight="bold")

    ax2.set_xlim(0, 10.4); ax2.set_ylim(0, 10.2); ax2.axis("off")
    ax2.set_title("(b) Exact McNemar Test (Paired 48 Seeds in E3)", fontsize=9.9, fontweight="bold", color=SLATE, pad=6)
    tx, ty = 2.6, 4.95
    cw, ch = 3.55, 1.95
    ax2.text(tx + cw/2, ty + 2*ch + 0.45, "B3T Pass", ha="center", va="center", fontsize=9.0, color=TEAL, fontweight="bold")
    ax2.text(tx + 1.5*cw, ty + 2*ch + 0.45, "B3T Fail", ha="center", va="center", fontsize=9.0, color=RED, fontweight="bold")
    ax2.text(tx - 0.25, ty + 1.5*ch, "B3D\nPass", ha="right", va="center", fontsize=9.0, color=TEAL, fontweight="bold")
    ax2.text(tx - 0.25, ty + 0.5*ch, "B3D\nFail", ha="right", va="center", fontsize=9.0, color=RED, fontweight="bold")

    ax2.add_patch(Rectangle((tx, ty + ch), cw, ch, facecolor="#f8fafc", edgecolor=MUTED, lw=1.2))
    ax2.text(tx + cw/2, ty + 1.5*ch + 0.2, "$a = 29$", ha="center", va="center", fontsize=11, color=SLATE, fontweight="bold")
    ax2.text(tx + cw/2, ty + 1.5*ch - 0.42, "(both pass: tie)", ha="center", va="center", fontsize=7.6, color=MUTED)

    ax2.add_patch(Rectangle((tx + cw, ty + ch), cw, ch, facecolor="#fffbeb", edgecolor=AMBER, lw=1.6))
    ax2.text(tx + 1.5*cw, ty + 1.5*ch + 0.2, "$b = 1$", ha="center", va="center", fontsize=11, color=AMBER, fontweight="bold")
    ax2.text(tx + 1.5*cw, ty + 1.5*ch - 0.42, "(B3D wins)", ha="center", va="center", fontsize=7.8, color=AMBER, fontweight="bold")

    ax2.add_patch(Rectangle((tx, ty), cw, ch, facecolor="#f0fdfa", edgecolor=TEAL, lw=2.0))
    ax2.text(tx + cw/2, ty + 0.5*ch + 0.2, "$c = 12$", ha="center", va="center", fontsize=11.5, color=TEAL, fontweight="bold")
    ax2.text(tx + cw/2, ty + 0.5*ch - 0.42, "(B3T wins!)", ha="center", va="center", fontsize=7.8, color=TEAL, fontweight="bold")

    ax2.add_patch(Rectangle((tx + cw, ty), cw, ch, facecolor="#f8fafc", edgecolor=MUTED, lw=1.2))
    ax2.text(tx + 1.5*cw, ty + 0.5*ch + 0.2, "$d = 6$", ha="center", va="center", fontsize=11, color=SLATE, fontweight="bold")
    ax2.text(tx + 1.5*cw, ty + 0.5*ch - 0.42, "(both fail: tie)", ha="center", va="center", fontsize=7.6, color=MUTED)

    ax2.add_patch(FancyBboxPatch((0.25, 0.35), 9.9, 4.05, boxstyle="round,pad=0.22", facecolor="#f8fafc", edgecolor=SLATE, lw=1.4))
    ax2.text(0.6, 3.9, "Exact Two-Sided McNemar Test (Coin-Flip on Discordant Pairs):", fontsize=8.4, color=SLATE, fontweight="bold")
    ax2.text(0.6, 3.12, "$\\bullet$ Only discordant pairs ($b + c = 1 + 12 = 13$) decide who is better.", fontsize=7.9, color=SLATE)
    ax2.text(0.6, 2.38, "$\\bullet$ If equal ($H_0$: 50/50 coin), chance of $\\geq 12$ wins out of 13 (two-sided):", fontsize=7.9, color=SLATE)
    ax2.text(5.2, 1.50, "$p = \\frac{2 \\times (1 + 13)}{2^{13}} = \\frac{28}{8192} = 0.00342 < 0.05$",
             ha="center", va="center", fontsize=9.2, color=TEAL, fontweight="bold")
    ax2.text(0.6, 0.65, "In E4 (Historical vs Anchor-aware): $b=0,\\ c=22 \\Rightarrow p = 2/2^{22} = 4.77\\times 10^{-7}$!",
             fontsize=7.9, color=BLUE, fontweight="bold")

    plt.tight_layout(w_pad=1.3)
    fig.savefig(os.path.join(FIG_DIR, "r2.2_05_ridge_offset_mcnemar.svg"), format="svg", bbox_inches="tight", metadata={"Date": None})
    plt.close(fig)


def main():
    fig1_families_and_beam()
    fig2_shift_and_gauge()
    fig3_design_matrix_and_mimic()
    fig4_ridge_geometry_and_example()
    fig5_ridge_offset_mcnemar()
    print("Generated 5 SVG figures for Paper 1 R2-2 in", FIG_DIR)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", default=FIG_DIR)
    FIG_DIR = parser.parse_args().output_dir
    os.makedirs(FIG_DIR, exist_ok=True)
    main()
