"""Deterministic educational D-4 plots."""
import argparse
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from D4_gaussian_process import se_cov, condition, innovation_factor, energy

def generate(output_dir):
    out=Path(output_dir); out.mkdir(parents=True,exist_ok=True)
    plt.rcParams.update({"svg.hashsalt":"D4-educational-v1","font.size":10,
                         "axes.spines.top":False,"axes.spines.right":False})
    def save(fig,name):
        fig.savefig(out/name,format="svg",metadata={"Date":None})
        plt.close(fig)
    x=np.linspace(0,100,101)
    rng=np.random.default_rng(20261224)
    z=rng.normal(size=len(x))
    fig,ax=plt.subplots(2,1,figsize=(7.5,6),layout="constrained")
    for ell in (8.,20.,40.):
        K=se_cov(x,1,ell)
        f=np.linalg.cholesky(K+1e-8*np.eye(len(x)))@z
        ax[0].plot(x,np.exp(-.5*(x/ell)**2),label=f"ell = {ell:g} nm")
        ax[1].plot(x,f,label=f"ell = {ell:g} nm")
    ax[0].set(xlabel="Separation (nm)",ylabel="Correlation",title="Squared-exponential kernel")
    ax[1].set(xlabel="Position (nm)",ylabel="Sample f (micro-eV)",title="Same standard-normal draw, different covariance")
    for a in ax:a.legend()
    save(fig,"D4-01_gp_prior.svg")
    x=np.arange(0,101,5.)
    K=se_cov(x,1,20)
    H=np.eye(len(x))/2
    y=.3*np.cos(x/23)+.08*np.sin(x/6)
    fig,ax=plt.subplots(1,2,figsize=(10,4.1),sharey=True,layout="constrained")
    for a,R,title in zip(ax,(.01*np.eye(len(x)),se_cov(x,.1,25)+1e-8*np.eye(len(x))),
                        ("Independent noise","Correlated noise")):
        m,C,S=condition(K,H,R,y)
        sd=np.sqrt(np.maximum(np.diag(C),0))
        a.plot(x,2*y,".",color="0.5",label="scaled observations")
        a.plot(x,m,label="conditional mean")
        a.fill_between(x,m-1.96*sd,m+1.96*sd,alpha=.2,label="pointwise 95%")
        a.set(xlabel="Position (nm)",title=title);a.legend(fontsize=8)
    ax[0].set_ylabel("Re coupling (micro-eV)")
    save(fig,"D4-02_conditioning.svg")
    K=se_cov(np.arange(8)*10.,1,15)+1e-8*np.eye(8)
    v=np.array([.2,.4,.7,.8,.5,.1,-.2,-.4])
    factors=[innovation_factor(K),innovation_factor(K,3)]
    fig,ax=plt.subplots(1,2,figsize=(8.5,4.3),layout="constrained")
    scale=max(np.max(np.abs(a)) for a,_ in factors)
    for a,(A,V),title in zip(ax,factors,("Full predecessor","Lag 3")):
        im=a.imshow(A,cmap="RdBu_r",vmin=-scale,vmax=scale)
        a.set(xlabel="Column",ylabel="Innovation row",title=f"{title}\nenergy = {energy(v,A,V):.3g}")
    fig.colorbar(im,ax=ax,shrink=.8,label="A coefficient")
    save(fig,"D4-03_innovations.svg")

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--output-dir",type=Path,default=Path(__file__).resolve().parents[2]/"figures")
    generate(p.parse_args().output_dir)
