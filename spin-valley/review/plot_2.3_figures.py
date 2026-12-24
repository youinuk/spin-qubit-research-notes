"""Generate four SVG figures for Paper 2, Section 2.3 (Results & Limitations).
Numerical values in Figs. 2.3_02..04 are rounded released t0c values from
youinuk/spin-valley_model (data/t0c/analysis/*.json).
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "mathtext.fontset": "dejavusans",
    "svg.fonttype": "path",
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
os.makedirs(FIG_DIR, exist_ok=True)


def main():
    # --- 2.3_01: M1 / M1V / M2 structure & 9-category CRN design ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 4.9), dpi=160, gridspec_kw={"width_ratios": [1.18, 1.05]})
    fig.patch.set_facecolor("white")

    # Panel (a): M1 vs M1V vs M2 exact code implementation & cross-effect definitions
    ax1.set_xlim(0, 11); ax1.set_ylim(0, 10.2); ax1.axis("off")
    ax1.set_title("(a) Reference Models (M1, M1V, M2) in Code & Cross-Effects", fontsize=10.2, fontweight="bold", color=SLATE, pad=6)

    boxes = [
        (7.45, "#eff6ff", BLUE, "M1  (`enable_valley=False`, `enable_charge_noise=True`)",
         "Sets $\\epsilon_v=0,\\ \\Delta_v=0,\\ \\lambda_{sv}=0$ in same $4\\times 4$ grid (valley frozen in $|0\\rangle_v$)\n$\\Rightarrow$ effectively 2-level spin-only + $1/f$ charge noise $\\delta x(t)$"),
        (4.75, "#f0fdfa", TEAL, "M1V  (`enable_valley=True`, `enable_charge_noise=False`)",
         "Full 4-level spin–valley Hamiltonian $H(x)$ on nominal path $x(t)$\n$\\Rightarrow$ no charge noise ($\\delta x(t)=0$), baseline valley leakage $P_v^{\\mathrm{M1V}}$"),
        (2.05, "#fffbeb", AMBER, "M2  (`enable_valley=True`, `enable_charge_noise=True`)",
         "Full 4-level $H$ + same CRN charge noise trace $\\delta x(t)$ as M1\n$\\Rightarrow$ yields both $P_v^{\\mathrm{M2}}$ and circular phase variance $\\chi_\\phi^{\\mathrm{M2}}$"),
    ]
    for y0, bg, ec, title, body in boxes:
        ax1.add_patch(FancyBboxPatch((0.2, y0), 10.6, 2.2, boxstyle="round,pad=0.18", facecolor=bg, edgecolor=ec, lw=1.5))
        ax1.text(0.55, y0 + 1.65, title, fontsize=8.5, color=ec, fontweight="bold")
        ax1.text(0.55, y0 + 0.65, body, fontsize=7.9, color=SLATE, va="center")

    ax1.add_patch(FancyBboxPatch((0.2, 0.15), 10.6, 1.45, boxstyle="round,pad=0.16", facecolor="#fef2f2", edgecolor=RED, lw=1.5))
    ax1.text(5.5, 1.12, "$\\Delta P_v = P_v^{\\mathrm{M2}} - P_v^{\\mathrm{M1V}}$  (noise effect on valley; floor $10^{-4}$)",
             ha="center", fontsize=8.4, color=RED, fontweight="bold")
    ax1.text(5.5, 0.50, "$\\Delta \\chi_\\phi = \\chi_\\phi^{\\mathrm{M2}} - \\chi_\\phi^{\\mathrm{M1}}$  (valley effect on dephasing; floor $10^{-3}$)",
             ha="center", fontsize=8.4, color=RED, fontweight="bold")

    # Panel (b): 3x3 = 9-category classification plane
    ax2.set_xlim(-3.2, 3.2); ax2.set_ylim(-3.2, 3.2); ax2.set_aspect("equal")
    ax2.set_title("(b) Nine-Category Design-Facing Classification", fontsize=10.2, fontweight="bold", color=SLATE, pad=6)

    # 3x3 grid cells: x in [-3,-1,1,3], y in [-3,-1,1,3]
    grid_spec = [
        # (x0, y0, w, h, facecolor, edgecolor, label, textcolor)
        (-3,  1, 2, 2, "#fffbeb", AMBER, "spin-trade\n($\\Delta P_v$ imp,\n$\\Delta\\chi_\\phi$ wor)", AMBER),
        (-1,  1, 2, 2, "#f8fafc", MUTED, "$\\chi$-only\nworsen", SLATE),
        ( 1,  1, 2, 2, "#fef2f2", RED,   "both-worsen\n($\\Delta P_v$ wor,\n$\\Delta\\chi_\\phi$ wor)", RED),
        (-3, -1, 2, 2, "#f8fafc", MUTED, "$P$-only\nimprove", SLATE),
        (-1, -1, 2, 2, "#e2e8f0", SLATE, "below\nthreshold", SLATE),
        ( 1, -1, 2, 2, "#f8fafc", MUTED, "$P$-only\nworsen", SLATE),
        (-3, -3, 2, 2, "#ecfdf5", TEAL,  "robust\n($\\Delta P_v$ imp,\n$\\Delta\\chi_\\phi$ imp)", TEAL),
        (-1, -3, 2, 2, "#f8fafc", MUTED, "$\\chi$-only\nimprove", SLATE),
        ( 1, -3, 2, 2, "#eff6ff", BLUE,  "valley-trade\n($\\Delta P_v$ wor,\n$\\Delta\\chi_\\phi$ imp)", BLUE),
    ]
    for x0, y0, w, h, fc, ec, lbl, tc in grid_spec:
        ax2.add_patch(Rectangle((x0, y0), w, h, facecolor=fc, edgecolor=ec, lw=1.2))
        ax2.text(x0 + w/2, y0 + h/2, lbl, ha="center", va="center", fontsize=8.0, color=tc, fontweight="bold")

    ax2.set_xticks([-2, -1, 1, 2]); ax2.set_xticklabels(["improve", "$-10^{-4}$", "$+10^{-4}$", "worsen"], fontsize=8.2)
    ax2.set_yticks([-2, -1, 1, 2]); ax2.set_yticklabels(["improve", "$-10^{-3}$", "$+10^{-3}$", "worsen"], fontsize=8.2)
    ax2.set_xlabel("$\\Delta P_v$ (valley leakage change)", fontsize=9.2, color=SLATE)
    ax2.set_ylabel("$\\Delta \\chi_\\phi$ (dephasing variance change)", fontsize=9.2, color=SLATE)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)

    plt.tight_layout(w_pad=1.5)
    fig.savefig(os.path.join(FIG_DIR, "2.3_01_m1_m1v_m2_design.svg"), format="svg", bbox_inches="tight")
    plt.close(fig)

    # --- 2.3_02: Main Trajectory D_ansatz vs D_seed & n=100 Pairwise Overlap ---
    n_pts = np.array([5, 10, 20, 30, 40, 60, 80, 100])
    D_ans = np.array([0.3935, 0.3688, 0.3775, 0.3877, 0.3858, 0.3938, 0.3861, 0.3948])
    D_sed = np.array([0.5419, 0.4766, 0.4269, 0.3852, 0.3755, 0.3463, 0.3176, 0.2979])

    ans_pairs = {
        "A/A_pocket": 0.5333,
        "A_pocket/B_z": 0.5037,
        "A_pocket/B_x": 0.4019,
        "A/B_x": 0.3944,
        "B_z/B_x": 0.3741,
        "A/B_z": 0.1611,
    }
    seed_vals = [0.3403, 0.3773, 0.3333, 0.4398, 0.2384, 0.2824, 0.3333, 0.2500, 0.1690, 0.2153]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.6), dpi=160, gridspec_kw={"width_ratios": [1.35, 1.0]})
    fig.patch.set_facecolor("white")

    ax1.plot(n_pts, D_ans, "o-", color=AMBER, lw=2.5, ms=7, label="$D_{\\mathrm{ansatz}}$ (6 ansatz pairs, CRN)")
    ax1.plot(n_pts, D_sed, "s--", color=BLUE, lw=2.5, ms=7, mfc="white", mew=2, label="$D_{\\mathrm{seed}}$ (10 seed-block pairs)")
    ax1.axvline(30, color=MUTED, ls=":", lw=1.4)
    ax1.axvline(100, color=TEAL, ls=":", lw=1.4)
    ax1.text(30, 0.562, "Pre-registered\n$n=30$", ha="center", fontsize=8.3, color=MUTED, fontweight="bold")
    ax1.text(97, 0.562, "Follow-up\n$n=100$", ha="right", fontsize=8.3, color=TEAL, fontweight="bold")

    ax1.annotate("0.388 vs 0.385\n(nearly equal)", xy=(30, 0.387), xytext=(12, 0.26),
                 fontsize=8.3, color=SLATE, fontweight="bold",
                 bbox=dict(boxstyle="round,pad=0.25", fc=LIGHT_BG, ec=MUTED),
                 arrowprops=dict(arrowstyle="->", color=SLATE, lw=1.3))
    ax1.annotate("0.395\n(stays flat)", xy=(100, 0.3948), xytext=(62, 0.46),
                 fontsize=8.3, color=AMBER, fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color=AMBER, lw=1.3))
    ax1.annotate("0.298\n(still falling)", xy=(100, 0.2979), xytext=(55, 0.22),
                 fontsize=8.3, color=BLUE, fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.3))

    ax1.set_xscale("log")
    ax1.set_xticks(n_pts); ax1.set_xticklabels([str(v) for v in n_pts], fontsize=8.8)
    ax1.set_ylim(0.14, 0.61); ax1.set_xlim(4.4, 118)
    ax1.set_xlabel("Charge-noise realizations $n_{\\mathrm{real}}$ (log scale)", fontsize=9.5, color=SLATE)
    ax1.set_ylabel("Mean pairwise label disagreement", fontsize=9.5, color=SLATE)
    ax1.set_title("(a) Registered Trajectory ($t_0c$, 108 Conditions)", fontsize=10.3, fontweight="bold", color=SLATE, pad=7)
    ax1.legend(loc="lower left", fontsize=8.4, frameon=True, facecolor="white")
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)

    # Panel (b): Pairwise spread at n=100
    x_ans = np.array([0.85, 0.85, 0.85, 0.85, 0.85, 0.85])
    y_ans = list(ans_pairs.values())
    ax2.scatter(x_ans, y_ans, color=AMBER, s=62, zorder=5)
    ax2.hlines(0.3948, 0.62, 1.08, color=AMBER, lw=2.6, zorder=4)
    ax2.text(0.57, 0.395, "mean\n0.395", ha="right", va="center", fontsize=8.2, color=AMBER, fontweight="bold")

    # Tier labels cleanly to the right of ansatz points
    ax2.text(0.95, 0.533, "$A/A_{\\mathrm{pocket}}$ (0.533)", va="center", fontsize=7.8, color=SLATE)
    ax2.text(0.95, 0.498, "$A_{\\mathrm{pocket}}/B_z$ (0.504)", va="center", fontsize=7.8, color=SLATE)
    ax2.text(0.95, 0.390, "3 $B_x$ pairs (0.374–0.402)", va="center", fontsize=7.8, color=SLATE)
    ax2.text(0.95, 0.161, "$A/B_z$ (0.161)", va="center", fontsize=7.8, color=SLATE)

    # Seed pairs (with slight deterministic x jitter for visibility of tied 0.3333)
    x_sed = np.array([2.15, 2.15, 2.08, 2.15, 2.15, 2.15, 2.22, 2.15, 2.15, 2.15])
    ax2.scatter(x_sed, seed_vals, facecolors="white", edgecolors=BLUE, marker="s", s=58, lw=1.8, zorder=5)
    ax2.hlines(0.2979, 1.92, 2.38, color=BLUE, lw=2.6, zorder=4)
    ax2.text(2.43, 0.298, "mean\n0.298", ha="left", va="center", fontsize=8.2, color=BLUE, fontweight="bold")

    # Overlap shaded band [0.169, 0.440]
    ax2.axhspan(0.1690, 0.4398, color="#94a3b8", alpha=0.10, zorder=1)
    ax2.text(1.55, 0.235, "Distributions overlap\n(no uniform dominance)", ha="center", fontsize=8.0, color=RED, fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.22", fc="#fef2f2", ec=RED, alpha=0.9))

    ax2.set_xlim(0.25, 2.85); ax2.set_ylim(0.12, 0.59)
    ax2.set_xticks([0.85, 2.15]); ax2.set_xticklabels(["6 ansatz pairs", "10 seed pairs"], fontsize=9.2, fontweight="bold")
    ax2.set_ylabel("Pairwise disagreement at $n_{\\mathrm{real}} = 100$", fontsize=9.5, color=SLATE)
    ax2.set_title("(b) Pairwise Spread at $n_{\\mathrm{real}} = 100$", fontsize=10.3, fontweight="bold", color=SLATE, pad=7)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)

    plt.tight_layout(w_pad=1.5)
    fig.savefig(os.path.join(FIG_DIR, "2.3_02_trajectory_and_pairs.svg"), format="svg", bbox_inches="tight")
    plt.close(fig)

    # --- 2.3_03: Channel Decomposition & Ranking vs Classification Decoupling ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.6), dpi=160, gridspec_kw={"width_ratios": [1.05, 1.15]})
    fig.patch.set_facecolor("white")

    # Panel (a): Channel-resolved 3-state disagreement
    cats = ["$\\Delta P_v$\n($n=30$)", "$\\Delta P_v$\n($n=100$)", "$\\Delta \\chi_\\phi$\n($n=30$)", "$\\Delta \\chi_\\phi$\n($n=100$)"]
    ans_ch = [0.2568, 0.2642, 0.1880, 0.2022]
    sed_ch = [0.3553, 0.2762, 0.0637, 0.0361]
    ratios = ["0.72x", "0.96x", "2.95x", "5.60x"]
    x_pos = np.arange(len(cats))
    w = 0.34

    ax1.bar(x_pos - w/2, ans_ch, width=w, color=AMBER, edgecolor=SLATE, lw=0.8, label="Cross-ansatz")
    ax1.bar(x_pos + w/2, sed_ch, width=w, color=BLUE, alpha=0.8, edgecolor=SLATE, lw=0.8, label="Cross-seed")
    for i, r_txt in enumerate(ratios):
        top_y = max(ans_ch[i], sed_ch[i]) + 0.015
        col = RED if i == 3 else SLATE
        ax1.text(x_pos[i], top_y, r_txt, ha="center", va="bottom", fontsize=9.2, color=col, fontweight="bold")
    ax1.axvline(1.5, color=MUTED, ls=":", lw=1.2)
    ax1.text(0.5, 0.415, "Valley channel:\nnearly balanced", ha="center", fontsize=8.3, color=SLATE, fontweight="bold")
    ax1.text(2.5, 0.415, "Dephasing channel:\n5.60x ansatz excess!", ha="center", fontsize=8.3, color=RED, fontweight="bold")
    ax1.set_xticks(x_pos); ax1.set_xticklabels(cats, fontsize=8.8)
    ax1.set_ylim(0, 0.48)
    ax1.set_ylabel("Three-state channel disagreement", fontsize=9.5, color=SLATE)
    ax1.set_title("(a) Channel-Resolved Disagreement (Post-hoc)", fontsize=10.3, fontweight="bold", color=SLATE, pad=7)
    ax1.legend(loc="upper right", fontsize=8.2, frameon=True, facecolor="white")
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)

    # Panel (b): Spearman rho of |R| vs classification agreement at n=100
    pairs_data = [
        ("A/A_pocket",   0.9667, 0.4667, True,  (-52, -16)),
        ("A/B_z",        0.9775, 0.8389, True,  (-50,  -4)),
        ("A_pocket/B_z", 0.9756, 0.4963, False, (-72,  10)),
        ("A/B_x",        0.8544, 0.6056, False, ( 10,  10)),
        ("A_pocket/B_x", 0.8561, 0.5981, False, ( 10, -14)),
        ("B_z/B_x",      0.8503, 0.6259, False, ( 10,   6)),
    ]
    # Dashed counterexample line between A/A_pocket and A/B_z
    ax2.plot([0.9667, 0.9775], [0.4667, 0.8389], color=RED, ls="--", lw=2.0, zorder=3)
    for name, rho, agr, is_ce, off in pairs_data:
        if is_ce:
            ax2.scatter([rho], [agr], color=RED, s=82, zorder=5)
        else:
            ax2.scatter([rho], [agr], facecolors="white", edgecolors=SLATE, s=68, lw=1.8, zorder=5)
        pretty = name.replace("A_pocket", "$A_{\\mathrm{pocket}}$").replace("B_z", "$B_z$").replace("B_x", "$B_x$")
        ax2.annotate(pretty, xy=(rho, agr), xytext=off, textcoords="offset points",
                     fontsize=8.3, color=RED if is_ce else SLATE, fontweight="bold" if is_ce else "normal")

    ax2.text(0.916, 0.72, "Counterexample ($A/A_{\\mathrm{pocket}}$ vs $A/B_z$):\n$\\Delta\\rho = 0.011$ (nearly same ranking)\nbut $37.2\\,\\mathrm{pp}$ classification gap!",
             ha="center", fontsize=8.2, color=RED, fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.28", fc="#fef2f2", ec=RED))
    ax2.text(0.865, 0.525, "Three $B_x$ pairs\n(middle band)", ha="center", fontsize=8.0, color=MUTED, fontweight="bold")
    ax2.set_xlim(0.83, 1.005); ax2.set_ylim(0.39, 0.91)
    ax2.set_xlabel("Pairwise Spearman $\\rho$ of magnitude $|\\mathcal{R}|$", fontsize=9.5, color=SLATE)
    ax2.set_ylabel("9-category classification agreement", fontsize=9.5, color=SLATE)
    ax2.set_title("(b) Ranking vs. Classification at $n_{\\mathrm{real}} = 100$ (Post-hoc)", fontsize=10.3, fontweight="bold", color=SLATE, pad=7)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)

    plt.tight_layout(w_pad=1.5)
    fig.savefig(os.path.join(FIG_DIR, "2.3_03_channel_and_ranking.svg"), format="svg", bbox_inches="tight")
    plt.close(fig)

    # --- 2.3_04: Seed-Stable Candidate Transport Across Ansatze ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.4), dpi=160, gridspec_kw={"width_ratios": [1.3, 1.0]})
    fig.patch.set_facecolor("white")

    k_conf = np.arange(5)
    c30 = [1, 2, 2, 2, 3]    # sum = 10 conditions in U_disc (n=30)
    c100 = [2, 4, 2, 2, 3]   # sum = 13 conditions in U_disc (n=100)
    w = 0.35

    ax1.bar(k_conf - w/2, c30, width=w, color=TEAL, edgecolor=SLATE, lw=0.8, label="$n=30$ ($|U^{\\mathrm{disc}}|=10$, pre-registered)")
    ax1.bar(k_conf + w/2, c100, width=w, color="#99f6e4", edgecolor=TEAL, lw=1.2, label="$n=100$ ($|U^{\\mathrm{disc}}|=13$, extended)")
    for i in range(5):
        ax1.text(k_conf[i] - w/2, c30[i] + 0.1, str(c30[i]), ha="center", va="bottom", fontsize=8.8, color=TEAL, fontweight="bold")
        ax1.text(k_conf[i] + w/2, c100[i] + 0.1, str(c100[i]), ha="center", va="bottom", fontsize=8.8, color=SLATE, fontweight="bold")

    ax1.annotate("Only 3 conditions\nconfirmed by ALL 4 ansätze", xy=(4.0, 3.35), xytext=(2.45, 4.35),
                 fontsize=8.3, color=TEAL, fontweight="bold",
                 bbox=dict(boxstyle="round,pad=0.25", fc="#f0fdfa", ec=TEAL),
                 arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.4))
    ax1.annotate("Zero-ansatz failures\non holdout blocks 4–5", xy=(0.15, 2.2), xytext=(0.25, 3.65),
                 fontsize=8.2, color=RED, fontweight="bold",
                 bbox=dict(boxstyle="round,pad=0.25", fc="#fef2f2", ec=RED),
                 arrowprops=dict(arrowstyle="->", color=RED, lw=1.4))

    ax1.set_xticks(k_conf); ax1.set_xticklabels(["0/4", "1/4", "2/4", "3/4", "4/4"], fontsize=9.2, fontweight="bold")
    ax1.set_ylim(0, 5.2)
    ax1.set_xlabel("Number of ansätze confirming `robust` on holdout (blocks 4–5)", fontsize=9.2, color=SLATE)
    ax1.set_ylabel("Number of conditions in $U^{\\mathrm{disc}}$", fontsize=9.5, color=SLATE)
    ax1.set_title("(a) Candidate Transport Across the 4-Profile Family", fontsize=10.3, fontweight="bold", color=SLATE, pad=7)
    ax1.legend(loc="upper left", fontsize=8.0, frameon=True, facecolor="white")
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)

    # Panel (b): Summary of selection & transport protocol
    ax2.set_xlim(0, 10); ax2.set_ylim(0, 10); ax2.axis("off")
    ax2.set_title("(b) Discovery $\\to$ Holdout Protocol & Caveat", fontsize=10.3, fontweight="bold", color=SLATE, pad=7)

    p_cards = [
        (7.1, "#eff6ff", BLUE, "1. Discovery (Blocks 1–3, single ansatz)",
         "Select (ansatz, condition) pairs labelled `robust` in all 3 blocks.\n$n=30$: 25 pairs (10 unique conditions)  |  $n=100$: 31 pairs (13 conditions)"),
        (3.9, "#f0fdfa", TEAL, "2. Within-Ansatz Holdout Replication (Blocks 4–5)",
         "Same ansatz replicates well on holdout:\n$n=30$: 21/25 pairs (84%)  |  $n=100$: 21/31 pairs (68%)"),
        (0.6, "#fffbeb", AMBER, "3. Cross-Ansatz Transport & Nested Prefix Caveat",
         "Robustness does NOT transport uniformly across profiles.\nNote: $n=100$ reuses the $n=30$ prefix & same holdout blocks\n$\\Rightarrow$ extended confirmation, NOT an independent replication."),
    ]
    for y0, bg, ec, title, desc in p_cards:
        ax2.add_patch(FancyBboxPatch((0.2, y0), 9.6, 2.45, boxstyle="round,pad=0.2", facecolor=bg, edgecolor=ec, lw=1.5))
        ax2.text(0.55, y0 + 1.95, title, fontsize=8.7, color=ec, fontweight="bold")
        ax2.text(0.55, y0 + 0.85, desc, fontsize=7.9, color=SLATE, va="center")

    plt.tight_layout(w_pad=1.4)
    fig.savefig(os.path.join(FIG_DIR, "2.3_04_candidate_transport.svg"), format="svg", bbox_inches="tight")
    plt.close(fig)

    print("Generated four SVG figures for 2.3 in", FIG_DIR)


if __name__ == "__main__":
    main()
