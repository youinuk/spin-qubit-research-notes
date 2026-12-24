import argparse
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from D5_inverse_problem_map import example,grid_energy,compare

def generate(out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    plt.rcParams.update({"svg.hashsalt":"D5-educational-v1","font.size":10,"axes.spines.top":False,"axes.spines.right":False})
    rows=compare()
    r,m,C,K=example()
    fig,axes=plt.subplots(1,2,figsize=(9.6,4.4),layout="constrained",sharex=True,sharey=True)
    grids=[grid_energy(np.array(row["sign"]),r,m,C,K) for row in rows]
    levels=np.linspace(0,max(float(E.max()) for _,E in grids),40)
    for ax,row,(t,E) in zip(axes,rows,grids):
        im=ax.contourf(t,t,E,levels=levels,cmap="viridis")
        ax.plot(*row["plugin_phi"],"wo",markeredgecolor="black",label="plug-in")
        ax.plot(*row["profile_phi"],"r*",markersize=11,label="profile")
        ax.set(title=str(row["sign"]),xlabel="Folded angle 1 (rad)",aspect="equal")
        ax.legend(loc="upper right",fontsize=8)
    axes[0].set_ylabel("Folded angle 2 (rad)")
    fig.colorbar(im,ax=axes,label="Energy")
    fig.savefig(out/"D5-01_profile_landscape.svg",metadata={"Date":None})
    plt.close(fig)
    fig,ax=plt.subplots(figsize=(6.6,4.2),layout="constrained")
    x=np.arange(2)
    ax.bar(x-.18,[r["plugin_energy"] for r in rows],.36,label="plug-in")
    ax.bar(x+.18,[r["profile_energy"] for r in rows],.36,label="profile")
    ax.set(xticks=x,xticklabels=["(+,+)","(+,-)"],ylabel="Energy (common constant omitted)",title="Same observations, different joint energies")
    ax.legend()
    fig.savefig(out/"D5-02_energy_comparison.svg",metadata={"Date":None})
    plt.close(fig)
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--output-dir",type=Path,default=Path(__file__).resolve().parents[2]/"figures")
    generate(p.parse_args().output_dir)
