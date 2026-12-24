"""Generate all 9 SVG figures for Paper 2, Section 2.1 (Silicon Valley)."""
import os
import numpy as np
from scipy.linalg import eigh_tridiagonal
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Ellipse, Circle, Rectangle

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
    # --- 2.1_01: Band structure (GaAs vs Bulk Si 6 valleys) ---
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(11.5, 3.8), dpi=160)
    fig.patch.set_facecolor("white")

    k = np.linspace(-1.0, 1.0, 300)
    E_cb_gaas = 1.4 + 1.2 * k**2
    E_vb_gaas = -0.9 * k**2
    ax1.plot(k, E_cb_gaas, color=BLUE, lw=2.5)
    ax1.plot(k, E_vb_gaas, color=MUTED, lw=2.0)
    ax1.fill_between(k, E_vb_gaas, -1.2, color="#cbd5e1", alpha=0.35)
    ax1.scatter([0], [1.4], color=AMBER, s=65, zorder=5)
    ax1.annotate("1 minimum\n($k = 0$)", xy=(0, 1.4), xytext=(0.25, 2.05),
                 fontsize=9.5, color=SLATE, fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color=AMBER, lw=1.5))
    ax1.set_title("(a) Direct-gap (e.g., GaAs)", fontsize=10.5, fontweight="bold", color=SLATE, pad=8)
    ax1.set_xlabel("Wavevector $k$", fontsize=9.5, color=SLATE)
    ax1.set_ylabel("Energy $E$", fontsize=9.5, color=SLATE)
    ax1.set_xlim(-1.05, 1.05); ax1.set_ylim(-1.1, 2.8)
    ax1.set_xticks([-0.85, 0, 0.85]); ax1.set_xticklabels(["$-k_0$", "$0$", "$+k_0$"], fontsize=8.5)
    ax1.set_yticks([])
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)

    E_cb_si = 1.15 + 1.55 * (k**2 - 0.85**2)**2
    E_vb_si = -0.85 * k**2
    ax2.plot(k, E_cb_si, color=BLUE, lw=2.5)
    ax2.plot(k, E_vb_si, color=MUTED, lw=2.0)
    ax2.fill_between(k, E_vb_si, -1.2, color="#cbd5e1", alpha=0.35)
    ax2.scatter([-0.85, 0.85], [1.15, 1.15], color=TEAL, s=65, zorder=5)
    ax2.annotate("$-z$ valley", xy=(-0.85, 1.15), xytext=(-0.98, 0.35),
                 fontsize=9, color=TEAL, fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.4))
    ax2.annotate("$+z$ valley", xy=(0.85, 1.15), xytext=(0.35, 0.35),
                 fontsize=9, color=TEAL, fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.4))
    ax2.axhline(1.15, ls="--", color=TEAL, alpha=0.35, lw=1.1)
    ax2.text(0, 2.38, "Degenerate minima\nat $\\pm k_0 \\approx \\pm 0.85\\,k_{\\max}$",
             ha="center", fontsize=8.5, color=SLATE,
             bbox=dict(boxstyle="round,pad=0.3", fc=LIGHT_BG, ec="#cbd5e1"))
    ax2.set_title("(b) Indirect-gap Silicon (1D slice)", fontsize=10.5, fontweight="bold", color=SLATE, pad=8)
    ax2.set_xlabel("Wavevector $k_z$", fontsize=9.5, color=SLATE)
    ax2.set_xlim(-1.1, 1.1); ax2.set_ylim(-1.1, 2.8)
    ax2.set_xticks([-0.85, 0, 0.85]); ax2.set_xticklabels(["$-k_0$", "$0$", "$+k_0$"], fontsize=8.5)
    ax2.set_yticks([])
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)

    ax3.set_xlim(-1.45, 1.45); ax3.set_ylim(-1.35, 1.45); ax3.set_aspect("equal"); ax3.axis("off")
    ax3.set_title("(c) Bulk Si: 6 valleys in $k$-space", fontsize=10.5, fontweight="bold", color=SLATE, pad=8)
    ax3.annotate("", xy=(1.25, 0), xytext=(-1.25, 0), arrowprops=dict(arrowstyle="->", color=MUTED, lw=1.1))
    ax3.annotate("", xy=(0, 1.25), xytext=(0, -1.25), arrowprops=dict(arrowstyle="->", color=MUTED, lw=1.1))
    ax3.annotate("", xy=(0.82, 0.62), xytext=(-0.82, -0.62), arrowprops=dict(arrowstyle="->", color=MUTED, lw=1.1))
    ax3.text(1.28, -0.1, "$k_x$", fontsize=9.5, color=MUTED)
    ax3.text(0.08, 1.24, "$k_z$", fontsize=9.5, color=MUTED)
    ax3.text(0.84, 0.67, "$k_y$", fontsize=9.5, color=MUTED)
    ell_specs = [
        (0.82, 0, 0.36, 0.20, 0, AMBER, "$+x$", (0.85, -0.32)),
        (-0.82, 0, 0.36, 0.20, 0, AMBER, "$-x$", (-0.85, -0.32)),
        (0.46, 0.35, 0.34, 0.18, 37, AMBER, "$+y$", (0.76, 0.34)),
        (-0.46, -0.35, 0.34, 0.18, 37, AMBER, "$-y$", (-0.84, -0.64)),
        (0, 0.82, 0.20, 0.36, 0, TEAL, "$+z$", (0.28, 0.86)),
        (0, -0.82, 0.20, 0.36, 0, TEAL, "$-z$", (0.28, -0.88)),
    ]
    for cx, cy, w, h, ang, col, lbl, tpos in ell_specs:
        ax3.add_patch(Ellipse((cx, cy), w, h, angle=ang, facecolor=col, edgecolor=col, alpha=0.28, lw=1.8))
        ax3.add_patch(Ellipse((cx, cy), w, h, angle=ang, facecolor="none", edgecolor=col, lw=1.8))
        ax3.text(tpos[0], tpos[1], lbl, fontsize=8.8, color=col, fontweight="bold", ha="center")

    plt.tight_layout(w_pad=2.0)
    fig.savefig(os.path.join(FIG_DIR, "2.1_01_band_structure.svg"), format="svg", bbox_inches="tight")
    plt.close(fig)

    # --- 2.1_02: Strain & confinement (6 -> 2 valleys) ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.8, 4.0), dpi=160, gridspec_kw={"width_ratios": [0.95, 1.45]})
    fig.patch.set_facecolor("white")

    ax1.set_xlim(0, 10); ax1.set_ylim(0, 10); ax1.axis("off")
    ax1.set_title("(a) Si/SiGe Quantum Well", fontsize=10.5, fontweight="bold", color=SLATE, pad=6)
    ax1.add_patch(Rectangle((1.2, 6.4), 7.6, 2.3, facecolor="#e2e8f0", edgecolor=MUTED, lw=1.2))
    ax1.add_patch(Rectangle((1.2, 4.2), 7.6, 2.2, facecolor="#dbeafe", edgecolor=BLUE, lw=1.6))
    ax1.add_patch(Rectangle((1.2, 1.4), 7.6, 2.8, facecolor="#e2e8f0", edgecolor=MUTED, lw=1.2))
    ax1.text(5.0, 7.55, "SiGe barrier (larger lattice)", ha="center", va="center", fontsize=9.3, color=SLATE)
    ax1.text(5.0, 5.55, "Strained Si quantum well (~8–10 nm)", ha="center", va="center", fontsize=9.2, color=BLUE, fontweight="bold")
    ax1.text(5.0, 2.8, "SiGe buffer (larger lattice)", ha="center", va="center", fontsize=9.3, color=SLATE)
    ax1.annotate("", xy=(2.0, 4.75), xytext=(3.6, 4.75), arrowprops=dict(arrowstyle="->", color=AMBER, lw=2.0))
    ax1.annotate("", xy=(8.0, 4.75), xytext=(6.4, 4.75), arrowprops=dict(arrowstyle="->", color=AMBER, lw=2.0))
    ax1.text(5.0, 4.75, "tensile strain", ha="center", va="center", fontsize=8.4, color=AMBER, fontweight="bold")
    ax1.annotate("", xy=(0.55, 8.6), xytext=(0.55, 1.5), arrowprops=dict(arrowstyle="->", color=SLATE, lw=1.4))
    ax1.text(0.55, 9.0, "$z$", ha="center", fontsize=10.5, color=SLATE, fontweight="bold")
    ax1.plot([1.2, 8.8], [6.4, 6.4], color=RED, lw=2.2, ls="--")
    ax1.text(5.0, 6.62, "top Si/SiGe interface", ha="center", fontsize=8.3, color=RED, fontweight="bold")

    ax2.set_xlim(0, 11.2); ax2.set_ylim(0, 10); ax2.axis("off")
    ax2.set_title("(b) Valley Degeneracy Lifting", fontsize=10.5, fontweight="bold", color=SLATE, pad=6)
    ax2.annotate("", xy=(0.55, 9.1), xytext=(0.55, 1.0), arrowprops=dict(arrowstyle="->", color=SLATE, lw=1.4))
    ax2.text(0.55, 9.45, "$E$", ha="center", fontsize=11, color=SLATE, fontweight="bold")
    ax2.plot([1.2, 3.2], [4.6, 4.6], color=SLATE, lw=3.2)
    ax2.text(2.2, 5.05, "6 valleys\n($\\pm x, \\pm y, \\pm z$)", ha="center", fontsize=9, color=SLATE, fontweight="bold")
    ax2.text(2.2, 1.0, "Bulk Si", ha="center", fontsize=9.5, color=MUTED, fontweight="bold")
    ax2.plot([3.2, 5.1], [4.6, 7.6], color=MUTED, ls="--", lw=1.2)
    ax2.plot([3.2, 5.1], [4.6, 2.7], color=MUTED, ls="--", lw=1.2)
    ax2.plot([5.1, 8.3], [7.6, 7.6], color=AMBER, lw=3.2)
    ax2.text(6.7, 8.05, "4 in-plane valleys ($\\pm x, \\pm y$)", ha="center", fontsize=8.8, color=AMBER, fontweight="bold")
    ax2.text(6.7, 6.95, "inaccessible at $T < 1\\,\\mathrm{K}$", ha="center", fontsize=8.2, color=MUTED)
    ax2.add_patch(FancyBboxPatch((4.5, 1.85), 4.4, 2.05, boxstyle="round,pad=0.15",
                                 facecolor=TEAL, edgecolor=TEAL, alpha=0.10, lw=1.3))
    ax2.plot([5.1, 8.3], [2.7, 2.7], color=TEAL, lw=3.4)
    ax2.text(6.7, 3.15, "2 out-of-plane valleys ($|+z\\rangle, |-z\\rangle$)", ha="center", fontsize=8.5, color=TEAL, fontweight="bold")
    ax2.text(6.7, 2.1, "$k_B T < 0.1\\,\\mathrm{meV}$: active subspace", ha="center", fontsize=8.0, color=TEAL)
    ax2.text(6.7, 1.0, "Strained Si/SiGe QW", ha="center", fontsize=9.5, color=TEAL, fontweight="bold")
    ax2.annotate("", xy=(9.3, 7.6), xytext=(9.3, 2.7), arrowprops=dict(arrowstyle="<->", color=SLATE, lw=1.5))
    ax2.text(9.5, 5.15, "Device-dependent\n(strain +\nconfinement)", va="center", fontsize=8.5, color=SLATE)

    plt.tight_layout(w_pad=1.2)
    fig.savefig(os.path.join(FIG_DIR, "2.1_02_strain_confinement.svg"), format="svg", bbox_inches="tight")
    plt.close(fig)

    # --- 2.1_03: Standard bare-valley mixing -> E_VS = 2|Delta| ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.0), dpi=160, gridspec_kw={"width_ratios": [1.05, 1.25]})
    fig.patch.set_facecolor("white")

    z_s = np.linspace(-2.5, 1.0, 400)
    V_s = np.where(z_s > 0, 2.4, -0.55 * z_s)
    psi_s = np.where(z_s > 0, 0.08 * np.exp(-8 * z_s), (-z_s) * np.exp(1.6 * z_s) * 4.2)
    psi_osc = psi_s * np.cos(16 * z_s)

    ax1.plot(z_s, V_s, color=SLATE, lw=2.3, label="Potential $V(z)$")
    ax1.fill_between(z_s, 0, psi_s * 0.9, where=(z_s <= 0), color=BLUE, alpha=0.14)
    ax1.plot(z_s, psi_s * 0.9, color=BLUE, lw=2.0, label="Envelope $|F(z)|^2$")
    ax1.plot(z_s, 0.45 + 0.35 * psi_osc, color=TEAL, lw=1.1, alpha=0.85, label="Fast $\\pm k_0$ oscillation")
    ax1.axvline(0, color=RED, ls="--", lw=1.6)
    ax1.annotate("Sharp interface\nprovides $2k_0$ kick\n($|+z\\rangle \\leftrightarrow |-z\\rangle$)",
                 xy=(0.0, 1.45), xytext=(-2.35, 1.85),
                 fontsize=8.8, color=RED, fontweight="bold",
                 bbox=dict(boxstyle="round,pad=0.3", fc="#fef2f2", ec=RED, alpha=0.92),
                 arrowprops=dict(arrowstyle="->", color=RED, lw=1.5))
    ax1.text(-1.25, 0.12, "Si well", fontsize=9, color=BLUE, fontweight="bold")
    ax1.text(0.18, 0.12, "SiGe", fontsize=9, color=SLATE, fontweight="bold")
    ax1.set_title("(a) Interface-Induced Intervalley Mixing", fontsize=10.5, fontweight="bold", color=SLATE, pad=6)
    ax1.set_xlabel("Growth direction $z$", fontsize=9.5, color=SLATE)
    ax1.set_ylabel("Potential / Amplitude", fontsize=9.5, color=SLATE)
    ax1.set_xlim(-2.5, 0.9); ax1.set_ylim(-0.1, 2.75)
    ax1.set_xticks([0]); ax1.set_xticklabels(["$z_{\\mathrm{int}}$"], fontsize=9)
    ax1.set_yticks([])
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)

    ax2.set_xlim(0, 10.2); ax2.set_ylim(0, 10); ax2.axis("off")
    ax2.set_title("(b) Standard Bare-Valley Model: $E_{\\mathrm{VS}} = 2|\\Delta|$", fontsize=10.5, fontweight="bold", color=SLATE, pad=6)
    ax2.annotate("", xy=(0.6, 9.0), xytext=(0.6, 1.0), arrowprops=dict(arrowstyle="->", color=SLATE, lw=1.3))
    ax2.text(0.6, 9.35, "$E$", ha="center", fontsize=11, color=SLATE, fontweight="bold")
    ax2.plot([1.3, 3.5], [5.0, 5.0], color=MUTED, lw=3.0)
    ax2.text(2.4, 5.5, "$|+z\\rangle,\\ |-z\\rangle$", ha="center", fontsize=10, color=SLATE, fontweight="bold")
    ax2.text(2.4, 4.2, "$E = 0$ (degenerate)", ha="center", fontsize=8.5, color=MUTED)
    ax2.text(2.4, 1.0, "$\\Delta = 0$\n(no interface mixing)", ha="center", fontsize=8.8, color=MUTED)
    ax2.plot([3.5, 5.8], [5.0, 7.6], color=MUTED, ls=":", lw=1.2)
    ax2.plot([3.5, 5.8], [5.0, 2.4], color=MUTED, ls=":", lw=1.2)
    ax2.annotate("", xy=(5.55, 5.0), xytext=(3.75, 5.0), arrowprops=dict(arrowstyle="->", color=AMBER, lw=2.2))
    ax2.text(4.65, 5.75, "coupling\n$\\Delta = |\\Delta|e^{i\\phi_v}$", ha="center", fontsize=8.6, color=AMBER, fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.92))
    ax2.plot([5.8, 8.3], [7.6, 7.6], color=AMBER, lw=3.2)
    ax2.plot([5.8, 8.3], [2.4, 2.4], color=BLUE, lw=3.2)
    ax2.text(7.05, 8.05, "$|v_+\\rangle$  ($E_+ = +|\\Delta|$)", ha="center", fontsize=9.5, color=AMBER, fontweight="bold")
    ax2.text(7.05, 1.65, "$|v_-\\rangle$  ($E_- = -|\\Delta|$)", ha="center", fontsize=9.5, color=BLUE, fontweight="bold")
    ax2.text(7.05, 0.5, "$|v_\\pm\\rangle = \\frac{1}{\\sqrt{2}}(|+z\\rangle \\pm e^{-i\\phi_v}|-z\\rangle)$",
             ha="center", fontsize=9, color=SLATE)
    ax2.annotate("", xy=(8.85, 7.6), xytext=(8.85, 2.4), arrowprops=dict(arrowstyle="<->", color=TEAL, lw=1.8))
    ax2.text(9.05, 5.0, "$E_{\\mathrm{VS}}$\n$= 2|\\Delta|$", va="center", fontsize=10, color=TEAL, fontweight="bold")

    plt.tight_layout(w_pad=1.4)
    fig.savefig(os.path.join(FIG_DIR, "2.1_03_interface_mixing.svg"), format="svg", bbox_inches="tight")
    plt.close(fig)

    # --- 1D Schrodinger numerical setup for Figs 04, 05, 07 ---
    hbar = 1.0545718e-34
    m0 = 9.1093837e-31
    eV = 1.6021766e-19
    m_l = 0.916 * m0
    a0_nm = 0.543
    k0 = 0.85 * 2 * np.pi / a0_nm
    C_kin = (hbar**2 / (2 * m_l)) / (1e-3 * eV) * 1e18

    def solve_ground_envelope(z_grid, V_meV):
        dz = z_grid[1] - z_grid[0]
        t = C_kin / (dz**2)
        diag = 2 * t + V_meV
        off = -t * np.ones(len(z_grid) - 1)
        evals, evecs = eigh_tridiagonal(diag, off, select="i", select_range=(0, 0))
        F = evecs[:, 0]
        if F[np.argmax(np.abs(F))] < 0:
            F = -F
        norm = np.sqrt(np.trapz(F**2, z_grid))
        return evals[0], F / norm

    z = np.linspace(-8.0, 2.5, 4201)
    V0 = 150.0
    E_field = 10.0

    def make_potential(z_grid, z_int=0.0, width=0.04, V_barrier=150.0):
        step = 0.5 * (1.0 + np.tanh((z_grid - z_int) / width))
        V_well = np.maximum(-E_field * (z_grid - z_int), 0.0) * (1.0 - step)
        return V_well + V_barrier * step

    V_sharp = make_potential(z, z_int=0.0, width=0.04, V_barrier=V0)
    V_smooth = make_potential(z, z_int=0.0, width=0.80, V_barrier=V0)
    V_inf = make_potential(z, z_int=0.0, width=0.02, V_barrier=1e5)

    _, F_sharp = solve_ground_envelope(z, V_sharp)
    _, F_smooth = solve_ground_envelope(z, V_smooth)
    _, F_inf = solve_ground_envelope(z, V_inf)

    Delta_sharp = np.trapz((F_sharp**2) * V_sharp * np.exp(-2j * k0 * z), z)
    Delta_smooth = np.trapz((F_smooth**2) * V_smooth * np.exp(-2j * k0 * z), z)
    phi_sharp = np.angle(Delta_sharp)
    ratio_val = abs(Delta_sharp) / abs(Delta_smooth)

    # --- 2.1_04: Smooth vs Sharp Interface (2k0 Fourier integrand) ---
    fig, axes = plt.subplots(2, 2, figsize=(11.2, 6.4), dpi=160, sharex="col")
    fig.patch.set_facecolor("white")
    mask = (z >= -2.5) & (z <= 1.2)
    zm = z[mask]

    ax = axes[0, 0]
    ax.plot(zm, V_smooth[mask], color=SLATE, lw=2.3, label="$V(z)$ (left axis)")
    ax.fill_between(zm, 0, V_smooth[mask], color="#e2e8f0", alpha=0.45)
    ax_r = ax.twinx()
    ax_r.plot(zm, F_smooth[mask]**2, color=BLUE, lw=2.2, label="$|F(z)|^2$ (right axis)")
    ax_r.fill_between(zm, 0, F_smooth[mask]**2, color=BLUE, alpha=0.12)
    ax_r.set_ylim(0, 0.72); ax_r.set_yticks([])
    ax.axvline(0, color=MUTED, ls="--", lw=1.2)
    ax.set_ylim(-5, 178); ax.set_ylabel("Potential $V(z)$ (meV)", fontsize=9.5, color=SLATE)
    ax.set_title("(a) Smooth Interface ($W = 0.80\\,\\mathrm{nm} \\gg \\lambda_{2k_0}$)", fontsize=10.5, fontweight="bold", color=SLATE, pad=7)
    ax.text(-2.35, 145, "Gradual transition\nacross ~6 atomic layers", fontsize=8.8, color=SLATE,
            bbox=dict(boxstyle="round,pad=0.3", fc=LIGHT_BG, ec="#cbd5e1"))
    ax.text(-1.8, 30, "$|F(z)|^2$ (blue curve)", fontsize=9.0, color=BLUE, fontweight="bold")
    ax.spines["top"].set_visible(False); ax_r.spines["top"].set_visible(False); ax_r.spines["right"].set_visible(False)

    ax = axes[1, 0]
    integrand_smooth = (F_smooth[mask]**2) * V_smooth[mask] * np.cos(2 * k0 * zm + np.angle(Delta_smooth))
    ax.plot(zm, integrand_smooth, color=SLATE, lw=1.3)
    ax.fill_between(zm, 0, integrand_smooth, where=(integrand_smooth >= 0), color=TEAL, alpha=0.55, label="$+$ lobe")
    ax.fill_between(zm, 0, integrand_smooth, where=(integrand_smooth < 0), color=RED, alpha=0.45, label="$-$ lobe")
    ax.axhline(0, color=MUTED, lw=0.9)
    ax.axvline(0, color=MUTED, ls="--", lw=1.2)
    ax.set_ylim(-13, 16.5)
    ax.set_xlabel("Growth direction $z$ (nm)", fontsize=9.5, color=SLATE)
    ax.set_ylabel("Integrand $|F|^2 V \\cos(2k_0 z + \\phi_v)$", fontsize=9, color=SLATE)
    ax.text(-2.35, 11.2, "$+$ and $-$ lobes nearly cancel\n$\\Rightarrow\\ |\\Delta_{\\mathrm{smooth}}| \\approx 0$",
            fontsize=8.8, color=SLATE, fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.3", fc="#f8fafc", ec=MUTED))
    ax.legend(loc="lower left", fontsize=8.3, frameon=True)
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)

    ax = axes[0, 1]
    ax.plot(zm, V_sharp[mask], color=SLATE, lw=2.3)
    ax.fill_between(zm, 0, V_sharp[mask], color="#e2e8f0", alpha=0.45)
    ax_r2 = ax.twinx()
    ax_r2.plot(zm, F_sharp[mask]**2, color=BLUE, lw=2.2)
    ax_r2.fill_between(zm, 0, F_sharp[mask]**2, color=BLUE, alpha=0.12)
    ax_r2.set_ylim(0, 0.72); ax_r2.set_yticks([])
    ax.axvline(0, color=RED, ls="--", lw=1.5)
    ax.set_ylim(-5, 178)
    ax.set_title("(b) Sharp Interface ($W = 0.04\\,\\mathrm{nm} \\ll \\lambda_{2k_0}$)", fontsize=10.5, fontweight="bold", color=SLATE, pad=7)
    ax.text(-2.35, 145, "Abrupt jump ($0 \\to 150\\,\\mathrm{meV}$)\nwithin 1 atomic layer", fontsize=8.8, color=RED, fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.3", fc="#fef2f2", ec=RED))
    ax.text(0.12, 115, "SiGe barrier\n($V_0 = 150\\,\\mathrm{meV}$)", fontsize=8.5, color=SLATE)
    ax.text(-1.8, 30, "$|F(z)|^2$ (blue curve)", fontsize=9.0, color=BLUE, fontweight="bold")
    ax.spines["top"].set_visible(False); ax_r2.spines["top"].set_visible(False); ax_r2.spines["right"].set_visible(False)

    ax = axes[1, 1]
    integrand_sharp = (F_sharp[mask]**2) * V_sharp[mask] * np.cos(2 * k0 * zm + phi_sharp)
    ax.plot(zm, integrand_sharp, color=SLATE, lw=1.3)
    ax.fill_between(zm, 0, integrand_sharp, where=(integrand_sharp >= 0), color=TEAL, alpha=0.65)
    ax.fill_between(zm, 0, integrand_sharp, where=(integrand_sharp < 0), color=RED, alpha=0.45)
    ax.axhline(0, color=MUTED, lw=0.9)
    ax.axvline(0, color=RED, ls="--", lw=1.5)
    ax.set_ylim(-13, 16.5)
    ax.set_xlabel("Growth direction $z$ (nm)", fontsize=9.5, color=SLATE)
    ax.text(-2.35, 11.0, f"Asymmetric jump at $z=0$ breaks cancellation\n$\\Rightarrow$ large $2k_0$ Fourier component ($|\\Delta|$ {ratio_val:.0f}$\\times$ larger)",
            fontsize=8.6, color=TEAL, fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.3", fc="#f0fdfa", ec=TEAL))
    ax.annotate("First $+$ peak survives\ninside finite barrier", xy=(0.07, 5.0), xytext=(0.24, -10.0),
                fontsize=8.4, color=TEAL, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.4))
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)

    plt.tight_layout(h_pad=1.0, w_pad=1.6)
    fig.savefig(os.path.join(FIG_DIR, "2.1_04_smooth_vs_sharp.svg"), format="svg", bbox_inches="tight")
    plt.close(fig)

    # --- 2.1_05: Infinite vs Finite Barrier & Standing Waves ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.9), dpi=160, gridspec_kw={"width_ratios": [1.0, 1.35]})
    fig.patch.set_facecolor("white")

    m1 = (z >= -2.2) & (z <= 0.9)
    z1 = z[m1]
    ax1.axvspan(0, 0.9, color="#e2e8f0", alpha=0.6)
    ax1.axvline(0, color=RED, ls="--", lw=1.6)
    ax1.plot(z1, F_inf[m1], color=MUTED, lw=2.1, ls="--", label="Infinite barrier ($V_0 = \\infty$): $F(0) = 0$")
    ax1.plot(z1, F_sharp[m1], color=BLUE, lw=2.6, label="Finite Si/SiGe ($V_0 = 150\\,\\mathrm{meV}$): $F(0) > 0$")
    ax1.fill_between(z1, 0, F_sharp[m1], where=(z1 >= 0), color=BLUE, alpha=0.25)
    f0_val = F_sharp[np.argmin(np.abs(z))]
    ax1.scatter([0], [0], color=MUTED, s=45, zorder=5)
    ax1.scatter([0], [f0_val], color=BLUE, s=55, zorder=6)
    ax1.annotate("Strict node\nonly if $V_0 = \\infty$", xy=(0, 0.005), xytext=(-1.95, 0.14),
                 fontsize=8.5, color=MUTED, fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color=MUTED, lw=1.3))
    ax1.annotate("Nonzero penetration\ninto SiGe ($e^{-\\kappa z}$)\n$1/(2\\kappa) \\approx 0.29\\,\\mathrm{nm}$",
                 xy=(0.12, F_sharp[np.argmin(np.abs(z - 0.12))]), xytext=(0.14, 0.49),
                 fontsize=8.4, color=BLUE, fontweight="bold",
                 bbox=dict(boxstyle="round,pad=0.28", fc="#eff6ff", ec=BLUE),
                 arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.4))
    ax1.text(-1.25, 0.69, "Si well", fontsize=9.5, color=SLATE, fontweight="bold")
    ax1.text(0.28, 0.69, "SiGe\nbarrier", fontsize=9.2, color=SLATE, fontweight="bold")
    ax1.set_title("(a) Envelope $F(z)$: Infinite vs. Finite Barrier", fontsize=10.5, fontweight="bold", color=SLATE, pad=7)
    ax1.set_xlabel("Growth direction $z$ (nm)", fontsize=9.5, color=SLATE)
    ax1.set_ylabel("Envelope amplitude $F(z)$", fontsize=9.5, color=SLATE)
    ax1.set_xlim(-2.2, 0.9); ax1.set_ylim(-0.03, 0.90)
    ax1.legend(loc="upper left", fontsize=8.0, frameon=True, facecolor="white")
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)

    m2 = (z >= -0.65) & (z <= 0.55)
    z2 = z[m2]
    F2 = F_sharp[m2]**2
    psi_plus2 = F2 * (1.0 + np.cos(2 * k0 * z2 + phi_sharp))
    psi_minus2 = F2 * (1.0 - np.cos(2 * k0 * z2 + phi_sharp))

    ax2.axvspan(0, 0.55, color="#e2e8f0", alpha=0.65, label="SiGe barrier ($V_0 = 150\\,\\mathrm{meV}$)")
    ax2.axvline(0, color=RED, ls="--", lw=1.6)
    ax2.plot(z2, 2 * F2, color=SLATE, lw=1.3, ls=":", label="Envelope $2|F(z)|^2$")
    ax2.plot(z2, psi_plus2, color=AMBER, lw=2.5, label="Excited $|\\Psi_+(z)|^2$ ($E_+$: antinode in barrier)")
    ax2.plot(z2, psi_minus2, color=BLUE, lw=2.5, label="Ground $|\\Psi_-(z)|^2$ ($E_-$: node in barrier)")
    ax2.fill_between(z2, 0, psi_plus2, where=(z2 >= 0), color=AMBER, alpha=0.28)
    ax2.fill_between(z2, 0, psi_minus2, where=(z2 >= 0), color=BLUE, alpha=0.22)
    z_bar = z2[z2 >= 0]
    idx_peak = np.argmax(psi_plus2[z2 >= 0])
    zp = z_bar[idx_peak]
    ax2.scatter([zp], [psi_plus2[z2 >= 0][idx_peak]], color=AMBER, s=60, zorder=6)
    ax2.scatter([zp], [psi_minus2[z2 >= 0][idx_peak]], color=BLUE, s=60, zorder=6)
    ax2.annotate("Antinode inside barrier\n(larger $\\int |\\Psi_+|^2 V\\,dz \\Rightarrow E_+$)",
                 xy=(zp, psi_plus2[z2 >= 0][idx_peak]), xytext=(0.12, 0.36),
                 fontsize=8.3, color=AMBER, fontweight="bold",
                 bbox=dict(boxstyle="round,pad=0.25", fc="#fffbeb", ec=AMBER),
                 arrowprops=dict(arrowstyle="->", color=AMBER, lw=1.4))
    ax2.annotate("Node inside barrier\n(smaller $\\int |\\Psi_-|^2 V\\,dz \\Rightarrow E_-$)",
                 xy=(zp + 0.01, 0.008), xytext=(0.12, 0.17),
                 fontsize=8.3, color=BLUE, fontweight="bold",
                 bbox=dict(boxstyle="round,pad=0.25", fc="#eff6ff", ec=BLUE),
                 arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.4))
    p1_x = -0.415
    p2_x = p1_x + np.pi / k0
    ax2.annotate("", xy=(p2_x, 0.385), xytext=(p1_x, 0.385), arrowprops=dict(arrowstyle="<->", color=SLATE, lw=1.3))
    ax2.text(0.5*(p1_x + p2_x), 0.402, "$\\lambda_{2k_0} = \\pi/k_0 \\approx 0.32\\,\\mathrm{nm}$",
             ha="center", fontsize=8.0, color=SLATE, fontweight="bold")
    ax2.set_title("(b) Zoom at Interface: Standing Waves Inside Finite Barrier", fontsize=10.5, fontweight="bold", color=SLATE, pad=7)
    ax2.set_xlabel("Growth direction $z$ (nm)  [$z_{\\mathrm{int}} = 0$]", fontsize=9.5, color=SLATE)
    ax2.set_ylabel("Probability density $|\\Psi(z)|^2$", fontsize=9.5, color=SLATE)
    ax2.set_xlim(-0.65, 0.55); ax2.set_ylim(-0.015, 0.64)
    ax2.legend(loc="upper left", fontsize=7.8, frameon=True, facecolor="white")
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)

    plt.tight_layout(w_pad=1.5)
    fig.savefig(os.path.join(FIG_DIR, "2.1_05_finite_barrier_standing_waves.svg"), format="svg", bbox_inches="tight")
    plt.close(fig)

    # --- 2.1_06: Complex Delta plane ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.8, 4.3), dpi=160, gridspec_kw={"width_ratios": [1.15, 1.1]})
    fig.patch.set_facecolor("white")

    ax1.set_xlim(-84, 88); ax1.set_ylim(-82, 82); ax1.set_aspect("equal")
    ax1.axhline(0, color=MUTED, lw=1.0, alpha=0.6)
    ax1.axvline(0, color=MUTED, lw=1.0, alpha=0.6)
    ax1.add_patch(Circle((0, 0), 50, facecolor="none", edgecolor=TEAL, ls="--", lw=1.6, alpha=0.8))
    ax1.annotate("", xy=(30, 40), xytext=(0, 0), arrowprops=dict(arrowstyle="->", color=BLUE, lw=2.4))
    ax1.scatter([30], [40], color=BLUE, s=55, zorder=5)
    ax1.text(32, 54, "$\\Delta_1 = 30 + 40i\\,\\mu\\mathrm{eV}$\n($|\\Delta_1| = 50\\,\\mu\\mathrm{eV}$)",
             fontsize=8.6, color=BLUE, fontweight="bold")
    ax1.annotate("", xy=(-40, 30), xytext=(0, 0), arrowprops=dict(arrowstyle="->", color=AMBER, lw=2.4))
    ax1.scatter([-40], [30], color=AMBER, s=55, zorder=5)
    ax1.text(-80, 54, "$\\Delta_2$ (phase $+\\pi/2$)\nsame $|\\Delta| = 50\\,\\mu\\mathrm{eV}$",
             fontsize=8.4, color=AMBER, fontweight="bold")
    theta1 = np.linspace(0, np.arctan2(40, 30), 40)
    ax1.plot(18 * np.cos(theta1), 18 * np.sin(theta1), color=BLUE, lw=1.6)
    ax1.text(21, 9, "$\\phi_v$", fontsize=10, color=BLUE, fontweight="bold")
    theta12 = np.linspace(np.arctan2(40, 30), np.arctan2(30, -40), 40)
    ax1.plot(28 * np.cos(theta12), 28 * np.sin(theta12), color=PURPLE, lw=1.6, ls=":")
    ax1.text(-4, 34, "$+\\pi/2$", fontsize=8.5, color=PURPLE, fontweight="bold", ha="center",
             bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.9))
    ax1.text(46, -63, "Same circle: $|\\Delta| = 50\\,\\mu\\mathrm{eV}$\n$\\Rightarrow\\ E_{\\mathrm{VS}} = 2|\\Delta| = 100\\,\\mu\\mathrm{eV}$",
             fontsize=8.2, color=TEAL, ha="center",
             bbox=dict(boxstyle="round,pad=0.28", fc="#f0fdfa", ec=TEAL, alpha=0.95))
    ax1.set_xlabel("$\\mathrm{Re}\\,\\Delta\\ (\\mu\\mathrm{eV})$", fontsize=9.5, color=SLATE)
    ax1.set_ylabel("$\\mathrm{Im}\\,\\Delta\\ (\\mu\\mathrm{eV})$", fontsize=9.5, color=SLATE)
    ax1.set_title("(a) Complex $\\Delta$-Plane", fontsize=10.5, fontweight="bold", color=SLATE, pad=6)
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)

    ax2.set_xlim(0, 10); ax2.set_ylim(0, 10); ax2.axis("off")
    ax2.set_title("(b) What $|\\Delta|$ and $\\phi_v$ Control", fontsize=10.5, fontweight="bold", color=SLATE, pad=6)
    ax2.add_patch(FancyBboxPatch((0.4, 5.5), 9.2, 3.4, boxstyle="round,pad=0.25",
                                 facecolor="#eff6ff", edgecolor=BLUE, lw=1.5))
    ax2.text(0.9, 8.2, "1. Magnitude $|\\Delta|$  (radius)", fontsize=10, color=BLUE, fontweight="bold")
    ax2.text(0.9, 7.1, "$\\bullet$ Controls the energy gap:  $E_{\\mathrm{VS}} = 2|\\Delta|$", fontsize=9, color=SLATE)
    ax2.text(0.9, 6.1, "$\\bullet$ Small $|\\Delta|$  $\\Rightarrow$  narrow gap, high excitation risk", fontsize=9, color=SLATE)
    ax2.add_patch(FancyBboxPatch((0.4, 1.1), 9.2, 3.6, boxstyle="round,pad=0.25",
                                 facecolor="#fffbeb", edgecolor=AMBER, lw=1.5))
    ax2.text(0.9, 4.0, "2. Valley phase $\\phi_v$  (angle)", fontsize=10, color=AMBER, fontweight="bold")
    ax2.text(0.9, 2.95, "$\\bullet$ Does NOT change $E_{\\mathrm{VS}}$ at a single point", fontsize=9, color=SLATE)
    ax2.text(0.9, 2.05, "$\\bullet$ Rotates eigenstate basis $|v_\\pm\\rangle = (|+z\\rangle \\pm e^{-i\\phi_v}|-z\\rangle)/\\sqrt{2}$", fontsize=8.5, color=SLATE)
    ax2.text(0.9, 1.35, "$\\bullet$ Fast spatial change $\\partial_x \\phi_v$ drives valley transitions!", fontsize=8.8, color=RED, fontweight="bold")

    plt.tight_layout(w_pad=1.4)
    fig.savefig(os.path.join(FIG_DIR, "2.1_06_complex_delta.svg"), format="svg", bbox_inches="tight")
    plt.close(fig)

    # --- 2.1_07: Atomic step x1 -> x2 standing-wave role swap ---
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10.2, 5.5), dpi=160, sharex=True)
    fig.patch.set_facecolor("white")

    dz_step = np.pi / (2 * k0)
    V_step2 = make_potential(z, z_int=dz_step, width=0.04, V_barrier=V0)
    _, F_step2 = solve_ground_envelope(z, V_step2)
    m3 = (z >= -0.55) & (z <= 0.65)
    z3 = z[m3]

    F2_1 = F_sharp[m3]**2
    wA_1 = F2_1 * (1.0 - np.cos(2 * k0 * z3 + phi_sharp))
    wB_1 = F2_1 * (1.0 + np.cos(2 * k0 * z3 + phi_sharp))

    ax1.axvspan(0.0, 0.65, color="#e2e8f0", alpha=0.65)
    ax1.axvline(0.0, color=RED, ls="--", lw=1.8)
    ax1.plot(z3, wA_1, color=BLUE, lw=2.5, label="Fixed standing wave A: $(|+z\\rangle - e^{-i\\phi_1}|-z\\rangle)/\\sqrt{2}$")
    ax1.plot(z3, wB_1, color=AMBER, lw=2.5, label="Fixed standing wave B: $(|+z\\rangle + e^{-i\\phi_1}|-z\\rangle)/\\sqrt{2}$")
    ax1.fill_between(z3, 0, wB_1, where=(z3 >= 0.0), color=AMBER, alpha=0.25)
    ax1.fill_between(z3, 0, wA_1, where=(z3 >= 0.0), color=BLUE, alpha=0.20)
    ax1.text(0.02, 0.43, "Interface at $z_1 = 0$ ($\\phi_v = \\phi_1$)", fontsize=8.8, color=RED, fontweight="bold")
    ax1.text(0.16, 0.24, "Illustrative phase choice at $x_1$:\n$\\bullet$ Wave A: NODE in barrier $\\Rightarrow |v_-(x_1)\\rangle$\n$\\bullet$ Wave B: ANTINODE in barrier $\\Rightarrow |v_+(x_1)\\rangle$",
             fontsize=8.3, color=SLATE, bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="#cbd5e1"))
    ax1.set_title("(a) Position $x_1$: Interface at $z_1 = 0$", fontsize=10.5, fontweight="bold", color=SLATE, pad=6)
    ax1.set_ylabel("$|\\Psi(z)|^2$", fontsize=9.5, color=SLATE)
    ax1.set_ylim(-0.015, 0.53)
    ax1.legend(loc="upper left", fontsize=8.0, frameon=True, facecolor="white")
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)

    F2_2 = F_step2[m3]**2
    wA_2 = F2_2 * (1.0 - np.cos(2 * k0 * z3 + phi_sharp))
    wB_2 = F2_2 * (1.0 + np.cos(2 * k0 * z3 + phi_sharp))

    ax2.axvspan(dz_step, 0.65, color="#e2e8f0", alpha=0.65)
    ax2.axvline(0.0, color=MUTED, ls=":", lw=1.2)
    ax2.axvline(dz_step, color=RED, ls="--", lw=1.8)
    ax2.annotate("", xy=(dz_step, 0.45), xytext=(0.0, 0.45), arrowprops=dict(arrowstyle="<->", color=RED, lw=1.5))
    ax2.text(dz_step/2, 0.475, "$\\Delta z \\approx 0.16\\,\\mathrm{nm}$", ha="center", fontsize=8.2, color=RED, fontweight="bold")
    ax2.plot(z3, wA_2, color=BLUE, lw=2.5, label="Same wave A $\\rightarrow$ ANTINODE in barrier = Excited $|v_+(x_2)\\rangle$")
    ax2.plot(z3, wB_2, color=AMBER, lw=2.5, label="Same wave B $\\rightarrow$ NODE in barrier = Ground $|v_-(x_2)\\rangle$")
    ax2.fill_between(z3, 0, wA_2, where=(z3 >= dz_step), color=BLUE, alpha=0.28)
    ax2.fill_between(z3, 0, wB_2, where=(z3 >= dz_step), color=AMBER, alpha=0.20)
    ax2.text(0.21, 0.23, "At $x_2$ (ideal half-period shift):\nThe SAME wave A (ground at $x_1$)\nnow has an ANTINODE inside the barrier\n$\\Rightarrow |v_-(x_1)\\rangle = |v_+(x_2)\\rangle$",
             fontsize=8.3, color=SLATE, bbox=dict(boxstyle="round,pad=0.3", fc="#fef2f2", ec=RED))
    ax2.set_title("(b) Position $x_2$: Atomic Step Shifts Interface by $\\Delta z = \\pi/(2k_0)$ ($\\Delta\\phi_v = \\pi$)", fontsize=10.5, fontweight="bold", color=SLATE, pad=6)
    ax2.set_xlabel("Growth direction $z$ (nm)", fontsize=9.5, color=SLATE)
    ax2.set_ylabel("$|\\Psi(z)|^2$", fontsize=9.5, color=SLATE)
    ax2.set_xlim(-0.55, 0.65); ax2.set_ylim(-0.015, 0.55)
    ax2.legend(loc="upper left", fontsize=7.9, frameon=True, facecolor="white")
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)

    plt.tight_layout(h_pad=1.2)
    fig.savefig(os.path.join(FIG_DIR, "2.1_07_step_x1_x2_swap.svg"), format="svg", bbox_inches="tight")
    plt.close(fig)

    # --- 2.1_08: Isolated valley vs Coupled 4-level ---
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(12.0, 4.3), dpi=160)
    fig.patch.set_facecolor("white")

    xs = np.linspace(-100, 100, 300)
    E_vs_curve = 110 - 95 * np.exp(-(xs / 32.0)**2)

    ax1.plot(xs, +E_vs_curve/2, color=AMBER, lw=2.4)
    ax1.plot(xs, -E_vs_curve/2, color=BLUE, lw=2.4)
    ax1.annotate("", xy=(75, -E_vs_curve[262]/2 + 6), xytext=(-75, -E_vs_curve[37]/2 + 6),
                 arrowprops=dict(arrowstyle="->", color=BLUE, lw=2.0, connectionstyle="arc3,rad=-0.20"))
    ax1.text(0, 56, "Isolated valley ($H_{sv}=0$)\n$\\phi_v(x) = \\mathrm{const.}$", ha="center", fontsize=8.6, color=SLATE, fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.28", fc=LIGHT_BG, ec="#cbd5e1"))
    ax1.text(0, -82, "$[H_v(x_1), H_v(x_2)] = 0$\nEigenstates NEVER rotate\n$\\Rightarrow P_{\\mathrm{ex}} = 0$ (NO transition)",
             ha="center", fontsize=8.3, color=BLUE, fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.28", fc="#eff6ff", ec=BLUE))
    ax1.set_title("(a) Isolated Valley: $\\phi_v = \\mathrm{const}$", fontsize=10.2, fontweight="bold", color=SLATE, pad=7)
    ax1.set_xlabel("Position $x$ (nm)", fontsize=9.2, color=SLATE)
    ax1.set_ylabel("Energy ($\\mu\\mathrm{eV}$)", fontsize=9.2, color=SLATE)
    ax1.set_ylim(-102, 84)
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)

    ax2.plot(xs, +E_vs_curve/2, color=AMBER, lw=2.4)
    ax2.plot(xs, -E_vs_curve/2, color=BLUE, lw=2.4)
    ax2.axvspan(-26, 26, color=RED, alpha=0.09)
    ax2.annotate("", xy=(14, +14), xytext=(-14, -14), arrowprops=dict(arrowstyle="->", color=RED, lw=2.4))
    ax2.text(0, 56, "Isolated valley ($H_{sv}=0$)\n$\\dot{\\phi}_v = v\\,\\partial_x \\phi_v \\neq 0$", ha="center", fontsize=8.6, color=RED, fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.28", fc="#fef2f2", ec=RED))
    ax2.text(0, -82, "$[H_v(x_1), H_v(x_2)] \\neq 0$\nOff-diagonal $\\frac{\\hbar}{2}\\dot{\\phi}_v$ can drive $|v_-\\rangle \\to |v_+\\rangle$\n(amplified at small $E_{\\mathrm{VS}}$)",
             ha="center", fontsize=8.2, color=RED, fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.28", fc="#fef2f2", ec=RED))
    ax2.set_title("(b) Isolated Valley: $\\phi_v(x)$ Varies", fontsize=10.2, fontweight="bold", color=SLATE, pad=7)
    ax2.set_xlabel("Position $x$ (nm)", fontsize=9.2, color=SLATE)
    ax2.set_ylim(-102, 84)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)

    Ez = 62.0
    E_dn_vm = -E_vs_curve/2 - Ez/2
    E_up_vm = -E_vs_curve/2 + Ez/2
    E_dn_vp = +E_vs_curve/2 - Ez/2
    E_up_vp = +E_vs_curve/2 + Ez/2
    lam_sv = 7.0
    avg_mid = 0.5 * (E_up_vm + E_dn_vp)
    diff_mid = 0.5 * (E_up_vm - E_dn_vp)
    E_mid_hi = avg_mid + np.sqrt(diff_mid**2 + lam_sv**2)
    E_mid_lo = avg_mid - np.sqrt(diff_mid**2 + lam_sv**2)

    ax3.plot(xs, E_dn_vm, color=BLUE, lw=1.8, alpha=0.7)
    ax3.plot(xs, E_up_vp, color=AMBER, lw=1.8, alpha=0.7)
    ax3.plot(xs, E_up_vm, color=MUTED, lw=1.1, ls=":")
    ax3.plot(xs, E_dn_vp, color=MUTED, lw=1.1, ls=":")
    ax3.plot(xs, E_mid_lo, color=TEAL, lw=2.5)
    ax3.plot(xs, E_mid_hi, color=PURPLE, lw=2.5)
    cross_i = np.where(np.diff(np.sign(E_vs_curve - Ez)))[0]
    for ci in cross_i:
        ax3.scatter([xs[ci]], [0.0], color=RED, s=55, zorder=6)
    ax3.text(-96, -72, "$|\\downarrow, v_-\\rangle$", fontsize=8.2, color=BLUE, fontweight="bold")
    ax3.text(-96, 65, "$|\\uparrow, v_+\\rangle$", fontsize=8.2, color=AMBER, fontweight="bold")
    ax3.text(-96, -15, "$|\\uparrow, v_-\\rangle$", fontsize=8.2, color=TEAL, fontweight="bold")
    ax3.text(-96, 17, "$|\\downarrow, v_+\\rangle$", fontsize=8.2, color=PURPLE, fontweight="bold")
    ax3.annotate("Spin–valley hot spot\n($E_{\\mathrm{VS}} \\approx E_Z$)", xy=(xs[cross_i[0]], 0), xytext=(-72, 36),
                 fontsize=8.2, color=RED, fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color=RED, lw=1.4))
    ax3.text(0, -104, "Even if $\\phi_v = \\mathrm{const}$, a nonzero resonant matrix element\n$\\Rightarrow |\\uparrow, v_-\\rangle \\leftrightarrow |\\downarrow, v_+\\rangle$ mixing!",
             ha="center", fontsize=8.1, color=PURPLE, fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.25", fc="#f5f3ff", ec=PURPLE))
    ax3.set_title("(c) Coupled 4-Level ($H_{sv} \\neq 0$)", fontsize=10.2, fontweight="bold", color=SLATE, pad=7)
    ax3.set_xlabel("Position $x$ (nm)", fontsize=9.2, color=SLATE)
    ax3.set_ylim(-122, 102)
    ax3.spines["top"].set_visible(False); ax3.spines["right"].set_visible(False)

    plt.tight_layout(w_pad=1.3)
    fig.savefig(os.path.join(FIG_DIR, "2.1_08_isolated_vs_coupled.svg"), format="svg", bbox_inches="tight")
    plt.close(fig)

    # --- 2.1_09: Shuttling channel & E_VS(x) vs E_Z energy scales ---
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10.2, 5.4), dpi=160, sharex=True, gridspec_kw={"height_ratios": [1.0, 1.65]})
    fig.patch.set_facecolor("white")

    x = np.linspace(0, 240, 400)
    ax1.set_ylim(0, 3.2); ax1.set_yticks([])
    ax1.fill_between(x, 0.4, 2.0, color="#dbeafe", alpha=0.55)
    y_int = np.where(x < 85, 2.0, np.where(x < 165, 2.25, 1.95))
    ax1.fill_between(x, y_int, 3.1, color="#e2e8f0", alpha=0.75)
    ax1.plot(x, y_int, color=RED, lw=2.0)
    rng = np.random.default_rng(7)
    gx = rng.uniform(5, 235, 55)
    gy = np.interp(gx, x, y_int) + rng.uniform(-0.18, 0.35, 55)
    ax1.scatter(gx, gy, s=14, color=SLATE, alpha=0.45)
    ax1.add_patch(Ellipse((42, 1.25), 22, 0.48, facecolor=BLUE, edgecolor="white", lw=1.2, alpha=0.92, zorder=5))
    ax1.text(42, 1.25, "$e^-$", ha="center", va="center", color="white", fontsize=9.5, fontweight="bold", zorder=6)
    ax1.annotate("", xy=(205, 1.25), xytext=(60, 1.25), arrowprops=dict(arrowstyle="->", color=BLUE, lw=2.0))
    ax1.text(132, 0.72, "Electron shuttling at velocity $v$ through disordered interface",
             ha="center", fontsize=9, color=BLUE, fontweight="bold")
    ax1.text(125, 2.65, "Atomic steps & SiGe alloy disorder  $\\Rightarrow$  $\\Delta(x) = |\\Delta(x)|e^{i\\phi_v(x)}$ varies with $x$",
             ha="center", fontsize=9, color=SLATE, fontweight="bold")
    ax1.set_title("(a) Physical Shuttling Channel in Si/SiGe", fontsize=10.5, fontweight="bold", color=SLATE, pad=6)
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False); ax1.spines["left"].set_visible(False)

    E_VS = 135 - 110 * np.exp(-((x - 120) / 34.0)**2) + 12 * np.sin(x / 19.0)
    E_Z = np.full_like(x, 82.0)
    ax2.plot(x, E_VS, color=TEAL, lw=2.6, label="$E_{\\mathrm{VS}}(x) = 2|\\Delta(x)|$ (valley splitting)")
    ax2.plot(x, E_Z, color=AMBER, lw=2.2, ls="--", label="$E_Z = g\\mu_B B$ (Zeeman splitting, ~80–100 $\\mu\\mathrm{eV}$)")
    ax2.axvspan(88, 152, color=RED, alpha=0.07)
    diff = E_VS - E_Z
    cross_idx = np.where(np.diff(np.sign(diff)))[0]
    for ci in cross_idx:
        ax2.scatter([x[ci]], [82.0], color=RED, s=55, zorder=6)
    ax2.annotate("Spin–valley hot spots\n($E_{\\mathrm{VS}}(x) \\approx E_Z$)",
                 xy=(x[cross_idx[0]], 82), xytext=(14, 40),
                 fontsize=9, color=RED, fontweight="bold",
                 bbox=dict(boxstyle="round,pad=0.3", fc="#fef2f2", ec=RED),
                 arrowprops=dict(arrowstyle="->", color=RED, lw=1.4))
    ax2.annotate("Low-$E_{\\mathrm{VS}}$ pocket +\nfast $\\phi_v(x)$ rotation\n$\\Rightarrow$ valley leakage to $|v_+\\rangle$",
                 xy=(120, 26), xytext=(156, 20),
                 fontsize=8.8, color=SLATE, fontweight="bold",
                 bbox=dict(boxstyle="round,pad=0.3", fc=LIGHT_BG, ec=MUTED),
                 arrowprops=dict(arrowstyle="->", color=SLATE, lw=1.4))
    ax2.set_title("(b) Why Spin Alone Is Not Enough: Comparable Energy Scales Along Path", fontsize=10.5, fontweight="bold", color=SLATE, pad=6)
    ax2.set_xlabel("Position along shuttling path $x$ (nm)", fontsize=9.5, color=SLATE)
    ax2.set_ylabel("Energy ($\\mu\\mathrm{eV}$)", fontsize=9.5, color=SLATE)
    ax2.set_xlim(0, 240); ax2.set_ylim(0, 190)
    ax2.legend(loc="upper right", fontsize=8.8, frameon=True, facecolor="white", edgecolor="#cbd5e1")
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)

    plt.tight_layout(h_pad=1.3)
    fig.savefig(os.path.join(FIG_DIR, "2.1_09_energy_scales_shuttling.svg"), format="svg", bbox_inches="tight")
    plt.close(fig)
    print("Generated 9 SVG figures for 2.1 in", FIG_DIR)


if __name__ == "__main__":
    main()
