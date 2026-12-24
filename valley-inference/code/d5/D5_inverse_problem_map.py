"""Synthetic two-node constrained MAP example, independent of research implementation."""
import argparse
import json
from pathlib import Path
import numpy as np

def example():
    r=np.array([2.,2.])
    K=np.array([[1.,np.exp(-.5)],[np.exp(-.5),1.]])
    H=np.eye(2)/2
    R=.01*np.eye(2)
    y=np.array([.3,-.1])
    S=H@K@H.T+R
    m=K@H.T@np.linalg.solve(S,y)
    C=K-K@H.T@np.linalg.solve(S,H@K)
    return r,m,C,K

def target(phi,s,r,m,C,K):
    u=r*np.cos(phi); v=s*r*np.sin(phi)
    a=np.linalg.solve(C,u-m); b=np.linalg.solve(K,v)
    return float(.5*((u-m)@a+v@b)), -r*np.sin(phi)*a+s*r*np.cos(phi)*b

def profile(start,s,r,m,C,K,max_steps=10000):
    phi=np.clip(np.asarray(start,dtype=float),0,np.pi)
    for k in range(max_steps):
        e,g=target(phi,s,r,m,C,K)
        if np.linalg.norm(phi-np.clip(phi-g,0,np.pi),ord=np.inf)<1e-9:
            break
        step=1.
        for _ in range(60):
            p=np.clip(phi-step*g,0,np.pi)
            ep,_=target(p,s,r,m,C,K)
            if ep<=e+1e-4*g@(p-phi)+1e-15:
                break
            step*=.5
        else:
            break
        phi=p
    e,g=target(phi,s,r,m,C,K)
    residual=np.linalg.norm(phi-np.clip(phi-g,0,np.pi),ord=np.inf)
    return phi,e,float(residual)

def grid_energy(s,r,m,C,K,n=161):
    theta=np.linspace(0,np.pi,n)
    a,b=np.meshgrid(theta,theta,indexing="xy")
    u=np.stack([r[0]*np.cos(a),r[1]*np.cos(b)],axis=-1)-m
    v=np.stack([s[0]*r[0]*np.sin(a),s[1]*r[1]*np.sin(b)],axis=-1)
    P=np.linalg.solve(C,np.eye(2)); Q=np.linalg.solve(K,np.eye(2))
    E=.5*(np.einsum("...i,ij,...j->...",u,P,u)+np.einsum("...i,ij,...j->...",v,Q,v))
    return theta,E

def compare():
    r,m,C,K=example()
    initial=np.arccos(np.clip(m/r,-1,1))
    result=[]
    for s in (np.array([1,1]),np.array([1,-1])):
        theta,E=grid_energy(s,r,m,C,K)
        j,i=np.unravel_index(E.argmin(),E.shape)
        starts=[initial,np.array([theta[i],theta[j]])]
        starts += [np.array([a,b]) for a in (.25,1.5,2.9) for b in (.25,1.5,2.9)]
        p,e,res=min((profile(t,s,r,m,C,K) for t in starts),key=lambda x:x[1])
        result.append(dict(sign=s.tolist(),plugin_phi=initial.tolist(),plugin_energy=target(initial,s,r,m,C,K)[0],
                           grid_min_energy=float(E.min()),profile_phi=p.tolist(),profile_energy=e,
                           projected_gradient_residual=res))
    return result

def run(out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    result=compare()
    data=json.dumps(result,indent=2)+"\n"
    (out/"D5_examples.json").write_text(data,encoding="utf-8")
    print(data,end="")
    return result

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--output-dir",type=Path,default=Path(__file__).parent/"outputs")
    run(p.parse_args().output_dir)
