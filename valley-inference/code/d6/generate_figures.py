import argparse
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from D6_beam_search import example,compare,contributions

def generate(out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    plt.rcParams.update({"svg.hashsalt":"D6-educational-v1","font.size":11,
                         "axes.spines.top":False,"axes.spines.right":False})
    data=compare();a,A,V,_=example()
    fig,ax=plt.subplots(figsize=(7.4,4.4),layout="constrained")
    w=[r["width"] for r in data["beams"]]
    e=[r["energy"] for r in data["beams"]]
    ax.plot(w,e,"o-",label="Beam search")
    ax.axhline(data["exhaustive"]["energy"],ls="--",color="#24856c",label="Exhaustive / exact DP")
    ax.set(xscale="log",xticks=w,xticklabels=list(map(str,w)),xlabel="Beam width",ylabel="Fixed-angle innovation energy",title="A narrow beam can discard the optimal path")
    ax.legend()
    fig.savefig(out/"D6-01_beam_budget.svg",metadata={"Date":None});plt.close(fig)
    fig,ax=plt.subplots(2,1,figsize=(8,6),sharex=True,layout="constrained")
    x=np.arange(len(a))*10.
    for s,label,color,style in [(data["beams"][0]["sign"],"Beam width 1","#a65a27","--"),(data["exhaustive"]["sign"],"Exact optimum","#2457a7","-")]:
        ax[0].plot(x,a*np.asarray(s),marker="o",label=label,color=color,ls=style)
        ax[1].plot(x,contributions(a,A,V,s),marker="o",label=label,color=color,ls=style)
    ax[0].axhline(0,color="gray",lw=.8)
    ax[0].set(ylabel="Im coupling (micro-eV)",title="Synthetic sign paths")
    ax[1].set(xlabel="Position (nm)",ylabel="Innovation cost per node")
    ax[0].legend();ax[1].legend()
    fig.savefig(out/"D6-02_sign_paths.svg",metadata={"Date":None});plt.close(fig)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--output-dir",type=Path,default=Path(__file__).resolve().parents[2]/"figures")
    generate(p.parse_args().output_dir)
