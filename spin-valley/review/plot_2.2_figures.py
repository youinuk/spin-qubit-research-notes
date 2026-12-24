"""Generate all 5 SVG figures for Paper 2, Section 2.2 (Spin-Valley 4-Level)."""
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
    # --- 2.2_01: 4 levels (2 spin x 2 valley) & Spin-valley hot spot ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.6), dpi=160, gridspec_kw={"width_ratios": [1.08, 1.22]})
    fig.patch.set_facecolor("white")

    ax1.set_xlim(0, 11.2); ax1.set_ylim(0, 10.2); ax1.axis("off")
    ax1.set_title("(a) 2 Spin $\\times$ 2 Valley = 4 Levels ($E_{\\mathrm{VS}} > E_Z$)", fontsize=10.3, fontweight="bold", color=SLATE, pad=6)
    ax1.annotate("", xy=(0.45, 9.4), xytext=(0.45, 0.7), arrowprops=dict(arrowstyle="->", color=SLATE, lw=1.3))
    ax1.text(0.45, 9.75, "$E$", ha="center", fontsize=11, color=SLATE, fontweight="bold")
    ax1.plot([1.1, 2.8], [2.5, 2.5], color=BLUE, lw=3.0)
    ax1.plot([1.1, 2.8], [7.3, 7.3], color=AMBER, lw=3.0)
    ax1.text(1.95, 1.85, "$|v_-\\rangle$ (ground)", ha="center", fontsize=8.6, color=BLUE, fontweight="bold")
    ax1.text(1.95, 7.75, "$|v_+\\rangle$ (excited)", ha="center", fontsize=8.6, color=AMBER, fontweight="bold")
    ax1.annotate("", xy=(1.95, 7.15), xytext=(1.95, 2.65), arrowprops=dict(arrowstyle="<->", color=TEAL, lw=1.5))
    ax1.text(2.12, 4.9, "$E_{\\mathrm{VS}}$", fontsize=9.8, color=TEAL, fontweight="bold")
    ax1.plot([2.8, 4.9], [2.5, 1.35], color=MUTED, ls=":", lw=1.2)
    ax1.plot([2.8, 4.9], [2.5, 3.65], color=MUTED, ls=":", lw=1.2)
    ax1.plot([2.8, 4.9], [7.3, 6.15], color=MUTED, ls=":", lw=1.2)
    ax1.plot([2.8, 4.9], [7.3, 8.45], color=MUTED, ls=":", lw=1.2)
    ax1.text(3.85, 4.9, "$+\\,H_{\\mathrm{spin}}$\n(Zeeman)", ha="center", fontsize=8.4, color=SLATE, fontweight="bold")
    levels = [
        (1.35, BLUE, "$|\\downarrow, v_-\\rangle$  ($-\\frac{E_{\\mathrm{VS}}}{2} - \\frac{E_Z}{2}$)"),
        (3.65, TEAL, "$|\\uparrow, v_-\\rangle$  ($-\\frac{E_{\\mathrm{VS}}}{2} + \\frac{E_Z}{2}$)"),
        (6.15, PURPLE, "$|\\downarrow, v_+\\rangle$  ($+\\frac{E_{\\mathrm{VS}}}{2} - \\frac{E_Z}{2}$)"),
        (8.45, AMBER, "$|\\uparrow, v_+\\rangle$  ($+\\frac{E_{\\mathrm{VS}}}{2} + \\frac{E_Z}{2}$)"),
    ]
    for y, col, txt in levels:
        ax1.plot([4.9, 6.9], [y, y], color=col, lw=3.2)
        ax1.text(7.1, y, txt, va="center", fontsize=8.4, color=col, fontweight="bold")
    ax1.annotate("", xy=(5.25, 3.60), xytext=(5.25, 1.40), arrowprops=dict(arrowstyle="<->", color=SLATE, lw=1.2))
    ax1.text(5.45, 2.5, "$E_Z$", va="center", fontsize=8.8, color=SLATE, fontweight="bold")
    ax1.annotate("", xy=(5.25, 8.40), xytext=(5.25, 6.20), arrowprops=dict(arrowstyle="<->", color=SLATE, lw=1.2))
    ax1.text(5.45, 7.3, "$E_Z$", va="center", fontsize=8.8, color=SLATE, fontweight="bold")
    ax1.annotate("", xy=(6.45, 6.05), xytext=(6.45, 3.75), arrowprops=dict(arrowstyle="<->", color=RED, lw=1.6))
    ax1.text(6.65, 4.9, "$E_{\\mathrm{VS}} - E_Z$\n(vanishes at hot spot)", va="center", fontsize=8.0, color=RED, fontweight="bold")

    Evs = np.linspace(5, 115, 300)
    Ez = 58.0
    lam = 6.5
    E_dn_vm = -0.5 * Evs - 0.5 * Ez
    E_up_vp = +0.5 * Evs + 0.5 * Ez
    E_up_vm_0 = -0.5 * Evs + 0.5 * Ez
    E_dn_vp_0 = +0.5 * Evs - 0.5 * Ez
    E_mid_hi = np.sqrt((0.5 * (Evs - Ez))**2 + lam**2)
    E_mid_lo = -E_mid_hi

    ax2.plot(Evs, E_dn_vm, color=BLUE, lw=2.0, label="$|\\downarrow, v_-\\rangle$ (lowest)")
    ax2.plot(Evs, E_up_vp, color=AMBER, lw=2.0, label="$|\\uparrow, v_+\\rangle$ (highest)")
    ax2.plot(Evs, E_up_vm_0, color=MUTED, lw=1.2, ls=":", label="Uncoupled crossing ($\\lambda_{sv}=0$)")
    ax2.plot(Evs, E_dn_vp_0, color=MUTED, lw=1.2, ls=":")
    ax2.plot(Evs, E_mid_lo, color=TEAL, lw=2.6, label="Hybridized lower middle branch")
    ax2.plot(Evs, E_mid_hi, color=PURPLE, lw=2.6, label="Hybridized upper middle branch")
    ax2.axvline(Ez, color=RED, ls="--", lw=1.4, alpha=0.8)
    ax2.annotate("", xy=(Ez, lam), xytext=(Ez, -lam), arrowprops=dict(arrowstyle="<->", color=RED, lw=1.8))
    ax2.annotate("Spin–valley hot spot\n($E_{\\mathrm{VS}} = E_Z$)\nResonant-pair gap $= 2|\\lambda_{sv}|$",
                 xy=(Ez, -lam * 0.4), xytext=(66, -58),
                 fontsize=8.3, color=RED, fontweight="bold",
                 bbox=dict(boxstyle="round,pad=0.28", fc="#fef2f2", ec=RED),
                 arrowprops=dict(arrowstyle="->", color=RED, lw=1.4))
    ax2.text(9, -15, "$|\\downarrow, v_+\\rangle$", fontsize=8.5, color=TEAL, fontweight="bold")
    ax2.text(9, 32, "$|\\uparrow, v_-\\rangle$", fontsize=8.5, color=PURPLE, fontweight="bold")
    ax2.text(90, -13, "$|\\uparrow, v_-\\rangle$", fontsize=8.5, color=TEAL, fontweight="bold")
    ax2.text(90, 31, "$|\\downarrow, v_+\\rangle$", fontsize=8.5, color=PURPLE, fontweight="bold")
    ax2.set_title("(b) Sweeping $E_{\\mathrm{VS}}$ Across $E_Z$: Avoided Crossing", fontsize=10.3, fontweight="bold", color=SLATE, pad=6)
    ax2.set_xlabel("Valley splitting $E_{\\mathrm{VS}}$ ($\\mu\\mathrm{eV}$)", fontsize=9.5, color=SLATE)
    ax2.set_ylabel("Energy ($\\mu\\mathrm{eV}$)", fontsize=9.5, color=SLATE)
    ax2.set_xlim(5, 115); ax2.set_ylim(-95, 102)
    ax2.legend(loc="upper left", fontsize=7.6, frameon=True, facecolor="white")
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)

    plt.tight_layout(w_pad=1.4)
    fig.savefig(os.path.join(FIG_DIR, "2.2_01_four_levels_hotspot.svg"), format="svg", bbox_inches="tight")
    plt.close(fig)

    # --- 2.2_02: Sign conventions & Code basis order vs Energy order ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.6), dpi=160, gridspec_kw={"width_ratios": [1.0, 1.25]})
    fig.patch.set_facecolor("white")

    ax1.set_xlim(0, 10); ax1.set_ylim(0, 10); ax1.axis("off")
    ax1.set_title("(a) Why Spin Uses $+$ and Valley Uses $-$ in Eq. (2)", fontsize=10.2, fontweight="bold", color=SLATE, pad=6)
    ax1.add_patch(FancyBboxPatch((0.3, 5.3), 9.4, 4.0, boxstyle="round,pad=0.22", facecolor="#eff6ff", edgecolor=BLUE, lw=1.5))
    ax1.text(0.7, 8.6, "Spin sector: $+\\frac{E_Z}{2}\\sigma_z$   ($\\sigma_z = \\mathrm{diag}(+1, -1)$)", fontsize=9.3, color=BLUE, fontweight="bold")
    ax1.text(0.7, 7.45, "$\\bullet$ index 0: $|\\uparrow\\rangle$ (eigenvalue $+1$) $\\rightarrow +E_Z/2$  (excited)", fontsize=8.6, color=SLATE)
    ax1.text(0.7, 6.45, "$\\bullet$ index 1: $|\\downarrow\\rangle$ (eigenvalue $-1$) $\\rightarrow -E_Z/2$  (GROUND)", fontsize=8.6, color=BLUE, fontweight="bold")
    ax1.text(0.7, 5.65, "Index 1 is ground $\\Rightarrow$ needs $+$ sign in front of $\\sigma_z$", fontsize=8.2, color=MUTED)
    ax1.add_patch(FancyBboxPatch((0.3, 0.7), 9.4, 4.0, boxstyle="round,pad=0.22", facecolor="#f0fdfa", edgecolor=TEAL, lw=1.5))
    ax1.text(0.7, 4.0, "Paper 2 Valley sector: $-\\frac{\\epsilon_v}{2}\\tau_z$   ($\\tau_z = \\mathrm{diag}(+1, -1)$)", fontsize=9.3, color=TEAL, fontweight="bold")
    ax1.text(0.7, 2.85, "$\\bullet$ index 0: $|0\\rangle_v$ (eigenvalue $+1$) $\\rightarrow -\\epsilon_v/2$  (GROUND)", fontsize=8.6, color=TEAL, fontweight="bold")
    ax1.text(0.7, 1.85, "$\\bullet$ index 1: $|1\\rangle_v$ (eigenvalue $-1$) $\\rightarrow +\\epsilon_v/2$  (excited)", fontsize=8.6, color=SLATE)
    ax1.text(0.7, 1.05, "Index 0 is ground (initial $|0\\rangle_v$) $\\Rightarrow$ needs $-$ sign in front of $\\tau_z$", fontsize=8.2, color=MUTED)

    ax2.set_xlim(0, 11.4); ax2.set_ylim(0, 10); ax2.axis("off")
    ax2.set_title("(b) Code Matrix Order (`2*s + v`) vs. Energy Order ($\\epsilon_v > E_Z$)", fontsize=10.2, fontweight="bold", color=SLATE, pad=6)
    ax2.text(2.2, 9.3, "Code Basis Order", ha="center", fontsize=9.4, color=SLATE, fontweight="bold")
    ax2.text(8.7, 9.3, "Energy Order (High $\\to$ Low)", ha="center", fontsize=9.4, color=SLATE, fontweight="bold")
    code_rows = [
        (7.6, "idx 0: $|\\uparrow, 0\\rangle$", TEAL, "#f0fdfa"),
        (5.5, "idx 1: $|\\uparrow, 1\\rangle$", AMBER, "#fffbeb"),
        (3.4, "idx 2: $|\\downarrow, 0\\rangle$", BLUE, "#eff6ff"),
        (1.3, "idx 3: $|\\downarrow, 1\\rangle$", PURPLE, "#f5f3ff"),
    ]
    energy_rows = [
        (7.6, "1st (Highest): $|\\uparrow, 1\\rangle$ ($+\\frac{E_Z}{2}+\\frac{\\epsilon_v}{2}$)", AMBER, "#fffbeb"),
        (5.5, "2nd (Mid-hi): $|\\downarrow, 1\\rangle$ ($-\\frac{E_Z}{2}+\\frac{\\epsilon_v}{2}$)", PURPLE, "#f5f3ff"),
        (3.4, "3rd (Mid-lo): $|\\uparrow, 0\\rangle$ ($+\\frac{E_Z}{2}-\\frac{\\epsilon_v}{2}$)", TEAL, "#f0fdfa"),
        (1.3, "4th (GROUND): $|\\downarrow, 0\\rangle$ ($-\\frac{E_Z}{2}-\\frac{\\epsilon_v}{2}$)", BLUE, "#eff6ff"),
    ]
    for y, lbl, col, bg in code_rows:
        ax2.add_patch(FancyBboxPatch((0.3, y - 0.65), 3.7, 1.3, boxstyle="round,pad=0.14", facecolor=bg, edgecolor=col, lw=1.6))
        ax2.text(2.15, y, lbl, ha="center", va="center", fontsize=9.0, color=col, fontweight="bold")
    for y, lbl, col, bg in energy_rows:
        ax2.add_patch(FancyBboxPatch((6.0, y - 0.65), 5.1, 1.3, boxstyle="round,pad=0.14", facecolor=bg, edgecolor=col, lw=1.6))
        ax2.text(8.55, y, lbl, ha="center", va="center", fontsize=8.3, color=col, fontweight="bold")
    for y_l, y_r, col in [(7.6, 3.4, TEAL), (5.5, 7.6, AMBER), (3.4, 1.3, BLUE), (1.3, 5.5, PURPLE)]:
        ax2.annotate("", xy=(5.95, y_r), xytext=(4.05, y_l), arrowprops=dict(arrowstyle="->", color=col, lw=2.0))
    ax2.text(5.7, 0.2, "Ground state $|\\downarrow, 0\\rangle$ is index 2 in code (both terms negative: $-E_Z/2 - \\epsilon_v/2$).",
             ha="center", fontsize=8.3, color=BLUE, fontweight="bold")

    plt.tight_layout(w_pad=1.2)
    fig.savefig(os.path.join(FIG_DIR, "2.2_02_basis_order_and_signs.svg"), format="svg", bbox_inches="tight")
    plt.close(fig)

    # --- 2.2_03: 4x4 Hamiltonian Matrix of Paper 2 Eq. (2) ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.6), dpi=160, gridspec_kw={"width_ratios": [1.2, 1.05]})
    fig.patch.set_facecolor("white")

    ax1.set_xlim(-0.5, 3.5); ax1.set_ylim(3.5, -0.5); ax1.set_aspect("equal")
    basis_labels = ["$|\\uparrow, 0\\rangle$\n(idx 0)", "$|\\uparrow, 1\\rangle$\n(idx 1)", "$|\\downarrow, 0\\rangle$\n(idx 2)", "$|\\downarrow, 1\\rangle$\n(idx 3)"]
    cell_text = [
        ["$+\\frac{E_Z}{2} - \\frac{\\epsilon_v}{2}$", "$\\Delta_v$", "$\\frac{E_x}{2}$", "$\\lambda_{sv}$"],
        ["$\\Delta_v$", "$+\\frac{E_Z}{2} + \\frac{\\epsilon_v}{2}$", "$\\lambda_{sv}$", "$\\frac{E_x}{2}$"],
        ["$\\frac{E_x}{2}$", "$\\lambda_{sv}$", "$-\\frac{E_Z}{2} - \\frac{\\epsilon_v}{2}$", "$\\Delta_v$"],
        ["$\\lambda_{sv}$", "$\\frac{E_x}{2}$", "$\\Delta_v$", "$-\\frac{E_Z}{2} + \\frac{\\epsilon_v}{2}$"],
    ]
    cell_colors = [
        ["#eff6ff", "#f0fdfa", "#fffbeb", "#fef2f2"],
        ["#f0fdfa", "#eff6ff", "#fef2f2", "#fffbeb"],
        ["#fffbeb", "#fef2f2", "#eff6ff", "#f0fdfa"],
        ["#fef2f2", "#fffbeb", "#f0fdfa", "#eff6ff"],
    ]
    text_colors = [
        [BLUE, TEAL, AMBER, RED],
        [TEAL, BLUE, RED, AMBER],
        [AMBER, RED, BLUE, TEAL],
        [RED, AMBER, TEAL, BLUE],
    ]
    for r in range(4):
        for c in range(4):
            ax1.add_patch(Rectangle((c - 0.47, r - 0.47), 0.94, 0.94, facecolor=cell_colors[r][c], edgecolor="#cbd5e1", lw=1.2))
            ax1.text(c, r, cell_text[r][c], ha="center", va="center", fontsize=9.2, color=text_colors[r][c], fontweight="bold")
    ax1.set_xticks(range(4)); ax1.set_xticklabels(basis_labels, fontsize=8.6, color=SLATE, fontweight="bold")
    ax1.set_yticks(range(4)); ax1.set_yticklabels(basis_labels, fontsize=8.6, color=SLATE, fontweight="bold")
    ax1.xaxis.tick_top(); ax1.tick_params(length=0)
    for s in ax1.spines.values():
        s.set_visible(False)
    ax1.set_title("(a) Paper 2 Eq. (2): $4\\times 4$ Hamiltonian Matrix", fontsize=10.3, fontweight="bold", color=SLATE, pad=28)

    ax2.set_xlim(0, 10); ax2.set_ylim(0, 10); ax2.axis("off")
    ax2.set_title("(b) What Each Kronecker Term Connects ($\\sigma$: spin, $\\tau$: valley)", fontsize=10.0, fontweight="bold", color=SLATE, pad=10)
    cards = [
        (7.6, "#eff6ff", BLUE, "Diagonal: $\\frac{E_Z}{2}\\sigma_z\\otimes I_v - \\frac{\\epsilon_v}{2}I_s\\otimes\\tau_z$",
         "Bare energies of the 4 states (no flip; idx 2 is lowest)"),
        (5.3, "#f0fdfa", TEAL, "Valley-only flip: $\\Delta_v\\, I_s\\otimes\\tau_x$",
         "Flips valley ($0 \\leftrightarrow 1$), keeps spin fixed ($I_s$)"),
        (3.0, "#fffbeb", AMBER, "Spin-only flip: $\\frac{E_x}{2}\\, \\sigma_x\\otimes I_v$",
         "Transverse stray field $B_x(x)$ flips spin ($\\uparrow \\leftrightarrow \\downarrow$), keeps valley fixed ($I_v$)"),
        (0.5, "#fef2f2", RED, "Simultaneous flip: $\\lambda_{sv}(x)\\, \\sigma_x\\otimes\\tau_x$",
         "Flips BOTH spin & valley: $|\\uparrow, 0\\rangle \\leftrightarrow |\\downarrow, 1\\rangle$ (hot-spot pair) & $|\\uparrow, 1\\rangle \\leftrightarrow |\\downarrow, 0\\rangle$"),
    ]
    for y0, bg, ec, title, desc in cards:
        ax2.add_patch(FancyBboxPatch((0.2, y0), 9.6, 1.88, boxstyle="round,pad=0.18", facecolor=bg, edgecolor=ec, lw=1.4))
        ax2.text(0.55, y0 + 1.28, title, fontsize=8.8, color=ec, fontweight="bold")
        ax2.text(0.55, y0 + 0.45, desc, fontsize=8.0, color=SLATE)

    plt.tight_layout(w_pad=1.2)
    fig.savefig(os.path.join(FIG_DIR, "2.2_03_hamiltonian_4x4_matrix.svg"), format="svg", bbox_inches="tight")
    plt.close(fig)

    # --- 2.2_04: Standard Microscopic Si/SiGe vs Paper 2 Response Model ---
    fig, ax = plt.subplots(1, 1, figsize=(11.4, 4.6), dpi=160)
    fig.patch.set_facecolor("white")
    ax.set_xlim(0, 12); ax.set_ylim(0, 10); ax.axis("off")
    ax.set_title("Interview Boundary: Standard Microscopic Si/SiGe Physics vs. Paper 2 Eq. (2)", fontsize=11.0, fontweight="bold", color=SLATE, pad=6)

    ax.add_patch(FancyBboxPatch((0.3, 0.7), 5.3, 8.6, boxstyle="round,pad=0.25", facecolor="#f0fdfa", edgecolor=TEAL, lw=1.8))
    ax.text(2.95, 8.65, "Standard Microscopic Si/SiGe Physics", ha="center", fontsize=10.2, color=TEAL, fontweight="bold")
    ax.add_patch(FancyBboxPatch((0.65, 5.65), 4.6, 2.45, boxstyle="round,pad=0.18", facecolor="white", edgecolor="#99f6e4", lw=1.2))
    ax.text(0.9, 7.6, "1. Valley Block (Bare-Valley Basis)", fontsize=8.9, color=TEAL, fontweight="bold")
    ax.text(0.9, 6.75, "$H_v(x) = \\mathrm{Re}\\,\\Delta(x)\\,\\tau_x - \\mathrm{Im}\\,\\Delta(x)\\,\\tau_y$,  $E_{\\mathrm{VS}} = 2|\\Delta(x)|$", fontsize=8.1, color=SLATE)
    ax.text(0.9, 5.95, "Off-diagonal $\\Delta(x) = |\\Delta(x)|e^{i\\phi_v(x)}$ from interface & alloy disorder", fontsize=7.9, color=MUTED)
    ax.add_patch(FancyBboxPatch((0.65, 2.85), 4.6, 2.45, boxstyle="round,pad=0.18", facecolor="white", edgecolor="#99f6e4", lw=1.2))
    ax.text(0.9, 4.75, "2. Spin–Valley Coupling Origin", fontsize=8.9, color=TEAL, fontweight="bold")
    ax.text(0.9, 3.95, "Can arise from intrinsic or synthetic SOC ($\\partial_x B$)", fontsize=8.3, color=SLATE)
    ax.text(0.9, 3.2, "via valley-dependent orbital states & $g$-tensors", fontsize=8.3, color=SLATE)
    ax.text(2.95, 1.55, "Goal: Predict device physics from microscopic\ninterface, alloy disorder, and orbital matrix elements.",
            ha="center", va="center", fontsize=8.4, color=TEAL, fontweight="bold")

    ax.annotate("", xy=(6.35, 5.0), xytext=(5.65, 5.0), arrowprops=dict(arrowstyle="<->", color=SLATE, lw=1.8))
    ax.text(6.0, 5.55, "vs.", ha="center", fontsize=10, color=SLATE, fontweight="bold")

    ax.add_patch(FancyBboxPatch((6.4, 0.7), 5.3, 8.6, boxstyle="round,pad=0.25", facecolor="#fffbeb", edgecolor=AMBER, lw=1.8))
    ax.text(9.05, 8.65, "Paper 2 Eq. (2): Phenomenological Response Model", ha="center", fontsize=10.2, color=AMBER, fontweight="bold")
    ax.add_patch(FancyBboxPatch((6.75, 5.65), 4.6, 2.45, boxstyle="round,pad=0.18", facecolor="white", edgecolor="#fde68a", lw=1.2))
    ax.text(7.0, 7.6, "1. Valley Block (Generic 2-Level Surrogate)", fontsize=8.9, color=AMBER, fontweight="bold")
    ax.text(7.0, 6.75, "$H_v(x) = -\\frac{1}{2}\\epsilon_v(x)\\tau_z + \\Delta_v\\tau_x$", fontsize=8.5, color=SLATE)
    ax.text(7.0, 5.95, "Gaussian pocket $\\epsilon_v(x)$ + fixed $\\Delta_v = 0.5\\,\\mu\\mathrm{eV}$", fontsize=8.2, color=MUTED)
    ax.add_patch(FancyBboxPatch((6.75, 2.85), 4.6, 2.45, boxstyle="round,pad=0.18", facecolor="white", edgecolor="#fde68a", lw=1.2))
    ax.text(7.0, 4.75, "2. Spin–Valley Coupling (Diagnostic Ansätze)", fontsize=8.9, color=AMBER, fontweight="bold")
    ax.text(7.0, 3.95, "Fixed minimal operator: $\\lambda_{sv}(x)\\,\\sigma_x\\otimes\\tau_x$", fontsize=8.3, color=SLATE)
    ax.text(7.0, 3.2, "4 scalar spatial profiles ($A, A_{\\mathrm{pocket}}, B_z, B_x$)", fontsize=8.3, color=SLATE)
    ax.text(9.05, 1.55, "Goal: Isolate sensitivity of design labels to\ncoupling-profile choice vs. finite sampling.",
            ha="center", va="center", fontsize=8.4, color=AMBER, fontweight="bold")

    plt.tight_layout()
    fig.savefig(os.path.join(FIG_DIR, "2.2_04_standard_vs_paper2.svg"), format="svg", bbox_inches="tight")
    plt.close(fig)

    # --- 2.2_05: Four Coupling Ansatze — Centered vs Edge ---
    L = 150.0
    sigma_p = 30.0
    sigma_E = 10.0

    fig, axes = plt.subplots(2, 2, figsize=(11.6, 5.6), dpi=160, sharex="col", gridspec_kw={"height_ratios": [1.0, 1.32]})
    fig.patch.set_facecolor("white")

    for col_idx, (xc, title_tag) in enumerate([(0.0, "(a) Centered Pocket ($x_c = 0$)"), (25.0, "(b) Edge Pocket ($x_c = 25\\,\\mathrm{nm}$)") ]):
        x = np.linspace(xc - 4*sigma_p, xc + 4*sigma_p, 600)
        eps_v = 100.0 - (100.0 - 5.0) * np.exp(-((x - xc)**2) / (2 * sigma_p**2))
        Ez_x = 57.9 + 3.0 * np.cos(2 * np.pi * x / L)
        dBz_norm = np.abs(np.sin(2 * np.pi * x / L))
        dBx_norm = np.abs(np.cos(2 * np.pi * x / L))
        pocket_env = np.exp(-((x - xc)**2) / (2 * sigma_p**2))
        res_env = np.exp(-((eps_v - Ez_x)**2) / (2 * sigma_E**2))

        prof_A = dBz_norm / np.max(dBz_norm)
        prof_Ap = (dBz_norm * pocket_env) / np.max(dBz_norm * pocket_env)
        prof_Bz = (dBz_norm * res_env) / np.max(dBz_norm * res_env)
        prof_Bx = (dBx_norm * res_env) / np.max(dBx_norm * res_env)

        ax_top = axes[0, col_idx]
        ax_bot = axes[1, col_idx]

        ax_top.plot(x, eps_v, color=SLATE, lw=2.3, label="$\\epsilon_v(x)$ (Eq. 1)")
        ax_top.plot(x, Ez_x, color=RED, lw=1.9, ls="--", label="$E_Z(x)$ (Eq. 3)")
        ax_top.axvspan(xc - sigma_p, xc + sigma_p, color="#94a3b8", alpha=0.14)
        ax_top.axvline(xc, color=MUTED, ls="-", lw=1.0, alpha=0.6)
        ax_bot.axvspan(xc - sigma_p, xc + sigma_p, color="#94a3b8", alpha=0.14)
        ax_bot.axvline(xc, color=MUTED, ls="-", lw=1.0, alpha=0.6)

        cross_i = np.where(np.diff(np.sign(eps_v - Ez_x)))[0]
        for ci in cross_i:
            ax_top.axvline(x[ci], color=RED, ls=":", lw=1.3)
            ax_top.scatter([x[ci]], [Ez_x[ci]], color=RED, s=42, zorder=6)
            ax_bot.axvline(x[ci], color=RED, ls=":", lw=1.3)

        ax_top.set_title(title_tag, fontsize=10.4, fontweight="bold", color=SLATE, pad=6)
        if col_idx == 0:
            ax_top.set_ylabel("Energy ($\\mu\\mathrm{eV}$)", fontsize=9.3, color=SLATE)
            ax_top.legend(loc="lower right", fontsize=8.0, frameon=True, facecolor="white")
            ax_top.text(-114, 15, "Symmetric\nproxy crossings", fontsize=8.1, color=RED, fontweight="bold")
        else:
            ax_top.text(-90, 15, "Asymmetric\nproxy crossings", fontsize=8.1, color=RED, fontweight="bold")
        ax_top.set_ylim(0, 118)
        ax_top.spines["top"].set_visible(False); ax_top.spines["right"].set_visible(False)

        ax_bot.plot(x, prof_A, color=BLUE, lw=2.1, label="$A$: $\\propto |\\partial_x B_z|$")
        ax_bot.plot(x, prof_Ap, color="#0284c7", lw=2.1, ls="--", label="$A_{\\mathrm{pocket}}$: $A \\times$ pocket")
        ax_bot.plot(x, prof_Bz, color=TEAL, lw=2.3, ls="-.", label="$B_z$: $A \\times$ resonance")
        ax_bot.plot(x, prof_Bx, color=AMBER, lw=2.3, ls=":", label="$B_x$: $\\propto |\\partial_x B_x| \\times$ resonance")

        if col_idx == 0:
            ax_bot.set_ylabel("Peak-normalized $\\lambda_{sv}(x)$", fontsize=9.3, color=SLATE)
            ax_bot.annotate("Node of $|\\partial_x B_z|$ at $x=0$\n($A_{\\mathrm{pocket}}$ vanishes at center)",
                            xy=(0, 0.01), xytext=(36, 0.16),
                            fontsize=7.9, color=SLATE, fontweight="bold",
                            bbox=dict(boxstyle="round,pad=0.22", fc=LIGHT_BG, ec=MUTED),
                            arrowprops=dict(arrowstyle="->", color=SLATE, lw=1.2))
        else:
            ax_bot.annotate("$B_z$ & $B_x$ weight the two\ncrossings differently\n(phase shift of $\\partial_x B_z, \\partial_x B_x$)",
                            xy=(x[cross_i[1]], 0.42), xytext=(68, 0.15),
                            fontsize=7.9, color=AMBER, fontweight="bold",
                            bbox=dict(boxstyle="round,pad=0.22", fc="#fffbeb", ec=AMBER),
                            arrowprops=dict(arrowstyle="->", color=AMBER, lw=1.2))

        ax_bot.set_xlabel("Position along shuttling path $x$ (nm)", fontsize=9.3, color=SLATE)
        ax_bot.set_xlim(xc - 4*sigma_p, xc + 4*sigma_p)
        ax_bot.set_ylim(-0.04, 1.16)
        ax_bot.spines["top"].set_visible(False); ax_bot.spines["right"].set_visible(False)

    handles, labels = axes[1, 0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=4, fontsize=8.4, frameon=True,
               facecolor="white", edgecolor="#cbd5e1", bbox_to_anchor=(0.5, -0.02))
    plt.tight_layout(rect=[0, 0.05, 1, 1], h_pad=1.0, w_pad=1.5)
    fig.savefig(os.path.join(FIG_DIR, "2.2_05_four_ansatze_profiles.svg"), format="svg", bbox_inches="tight")
    plt.close(fig)
    print("Generated 5 SVG figures for 2.2 in", FIG_DIR)


if __name__ == "__main__":
    main()
