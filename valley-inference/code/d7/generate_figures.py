import argparse
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from D7_constrained_laplace import one_sided,normalize,log_interior_mass

def generate(out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    plt.rcParams.update({"svg.hashsalt":"D7-educational-v1","font.size":11,"axes.spines.top":False,"axes.spines.right":False})
    fig,ax=plt.subplots(figsize=(7.5,4.5),layout="constrained")
    p=normalize([log_interior_mass(0,[[100.]]),log_interior_mass(1,[[1.]])])
    for center,h,E,c,i in [(-3,100,0,"#2457a7",0),(3,1,1,"#b26028",1)]:
        x=np.linspace(center-4/np.sqrt(h),center+4/np.sqrt(h),401)
        y=np.exp(-E-h*(x-center)**2/2)
        ax.plot(x,y,color=c,label=f"Basin {i+1}: mass fraction {p[i]:.3f}")
        ax.fill_between(x,y,alpha=.2,color=c)
    ax.set(xlabel="Local coordinate (illustrative separated basins)",ylabel="Unnormalized density",title="Peak density is not integrated mass")
    ax.legend()
    fig.savefig(out/"D7-01_mode_mass.svg",metadata={"Date":None});plt.close(fig)
    fig,ax=plt.subplots(figsize=(7.2,4.5),layout="constrained")
    g=np.linspace(0,12,241)
    mass=np.array([one_sided(v,1) for v in g])/np.sqrt(2*np.pi)
    ax.plot(g,mass,label="One-sided integral / full zero-slope Gaussian")
    ax.axhline(.5,ls="--",color="gray",label="Half-Gaussian")
    ax.plot(g[80:],1/(np.sqrt(2*np.pi)*g[80:]),ls=":",label="Large-slope asymptotic")
    ax.set(xlabel="Dimensionless inward slope (g / sqrt(h))",ylabel="Relative local mass",title="Boundary mass depends on the linear slope")
    ax.legend()
    fig.savefig(out/"D7-02_boundary_mass.svg",metadata={"Date":None});plt.close(fig)
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--output-dir",type=Path,default=Path(__file__).resolve().parents[2]/"figures")
    generate(p.parse_args().output_dir)
