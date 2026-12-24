"""Generate new educational D-3 figures, not manuscript Fig. 2."""
import argparse
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from D3_global_symmetry import landscape, observables, MODES, VELOCITIES, propagate


def generate(output_dir):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({'svg.hashsalt':'D3-educational-v1','font.size':11,
                         'axes.spines.top':False,'axes.spines.right':False})
    def save(fig,name):
        fig.savefig(output_dir/name, format='svg', metadata={'Date':None})
        plt.close(fig)
    colors = ['#2457a7','#e67e22','#7d4db1','#26946e']
    x = np.linspace(0,120,481)
    fig, ax = plt.subplots(2,1,figsize=(8,6),sharex=True,layout='constrained')
    for mode,c in zip(MODES,colors):
        z = landscape(x,mode)
        ax[0].plot(x,z.imag,label=mode.replace('_',' '),color=c,ls='--' if mode=='global_conjugation' else '-')
        ax[1].plot(x,observables(z)[1],color=c,ls='--' if mode=='global_conjugation' else '-')
    for a in ax:
        a.axvspan(0,45,alpha=.08,color='gray'); a.axvline(45,color='gray',lw=.7)
    ax[0].set(ylabel=r'Im $\Delta$ ($\mu$eV)',title='Synthetic landscape: global and local transformations')
    ax[1].set(xlabel='Position (nm)',ylabel=r'$\cos\phi$')
    ax[0].legend(ncol=2,fontsize=9)
    save(fig,'D3-01_landscape_symmetries.svg')
    fig, ax = plt.subplots(figsize=(8,4.7),layout='constrained')
    for mode,c,marker in zip(MODES,colors,['o','x','+','s']):
        qs=[propagate(v,4800,mode)[0] for v in VELOCITIES]
        ax.plot(VELOCITIES,qs,label=mode.replace('_',' '),color=c,marker=marker,ls='--' if mode=='local_reflection' else '-')
    ax.set(yscale='log',xlabel='Velocity (m/s)',ylabel=r'Final upper-valley probability $Q_v$',title='Synthetic example: identical measurements need not imply identical dynamics')
    ax.legend(fontsize=9)
    save(fig,'D3-02_dynamics_comparison.svg')
    fig,ax=plt.subplots(figsize=(5.2,5),layout='constrained')
    z=18+24j
    a=np.linspace(0,2*np.pi,300)
    ax.plot(30*np.cos(a),30*np.sin(a),ls=':',color='gray')
    for q,c,label in [(z,colors[0],r'$\Delta$'),(z.conjugate(),colors[1],r'$\Delta^*$')]:
        ax.annotate('',xy=(q.real,q.imag),xytext=(0,0),arrowprops=dict(arrowstyle='->',color=c,lw=2))
        ax.scatter(q.real,q.imag,color=c);ax.text(q.real+2,q.imag,label,color=c)
    ax.axhline(0,color='gray',lw=.8);ax.axvline(0,color='gray',lw=.8)
    ax.set(xlabel=r'Re $\Delta$ ($\mu$eV)',ylabel=r'Im $\Delta$ ($\mu$eV)',aspect='equal',xlim=(-35,38),ylim=(-35,35),title='Same magnitude and cosine, opposite sign')
    save(fig,'D3-03_folded_candidates.svg')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output-dir',type=Path,default=Path(__file__).resolve().parents[2]/'figures')
    generate(p.parse_args().output_dir)
