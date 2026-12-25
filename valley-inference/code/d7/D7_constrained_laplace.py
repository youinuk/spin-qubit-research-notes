"""Independent educational exact-Hessian and local mass calculations."""
import argparse
import json
import math
from pathlib import Path
import numpy as np

def example():
    r=np.array([2.,2.])
    K=np.array([[1.,np.exp(-.5)],[np.exp(-.5),1.]])
    H=np.eye(2)/2; R=.01*np.eye(2); y=np.array([.3,-.1])
    S=H@K@H.T+R
    m=K@H.T@np.linalg.solve(S,y)
    C=K-K@H.T@np.linalg.solve(S,H@K)
    return r,m,np.linalg.solve(C,np.eye(2)),np.linalg.solve(K,np.eye(2))

def derivatives(phi,s,r,m,P,Q):
    u=r*np.cos(phi); v=s*r*np.sin(phi)
    du=-r*np.sin(phi); dv=s*r*np.cos(phi)
    a=P@(u-m); b=Q@v
    energy=.5*((u-m)@a+v@b)
    grad=du*a+dv*b
    hess=du[:,None]*P*du[None,:]+dv[:,None]*Q*dv[None,:]-np.diag(u*a+v*b)
    return float(energy),grad,hess

def log_interior_mass(E,H):
    L=np.linalg.cholesky(H)
    return float(-E+len(H)/2*math.log(2*math.pi)-np.log(np.diag(L)).sum())

def erfcx_positive(x):
    if x<0: raise ValueError("nonnegative argument required")
    if x<20: return math.exp(x*x)*math.erfc(x)
    # Alternating asymptotic series, six corrections; x>=20.
    term=total=1.
    for k in range(1,7):
        term*=-(2*k-1)/(2*x*x)
        total+=term
    return total/(math.sqrt(math.pi)*x)

def one_sided(g,h):
    if g<0 or h<=0: raise ValueError("nonnegative slope and positive curvature required")
    return math.sqrt(math.pi/(2*h))*erfcx_positive(g/math.sqrt(2*h))

def one_boundary_mass(E,g,H):
    H=np.asarray(H,dtype=float)
    np.linalg.cholesky(H)
    if len(H)==1: return math.exp(-E)*one_sided(g,H[0,0])
    M=H[1:,1:]; b=H[1:,0]
    h=H[0,0]-b@np.linalg.solve(M,b)
    return math.exp(log_interior_mass(E,M))*one_sided(g,h)

def quadrature_nodes(a,b,n=160):
    x,w=np.polynomial.legendre.leggauss(n)
    return (a+b)/2+(b-a)*x/2,w*(b-a)/2

def direct_one_sided(g,h):
    # Tail beyond 14 natural decay scales is negligible for these toy comparisons.
    scale=1/max(g,math.sqrt(h))
    z,w=quadrature_nodes(0,40*scale)
    return float(w@np.exp(-g*z-.5*h*z*z))

def direct_two_dimensional(g,H):
    # Independent integration over a bounded rectangle with negligible tail here.
    z,w=quadrature_nodes(0,12)
    t,v=quadrature_nodes(-16,16)
    energy=g*z[:,None]+.5*(H[0,0]*z[:,None]**2+2*H[0,1]*z[:,None]*t[None,:]+H[1,1]*t[None,:]**2)
    return float(w@np.exp(-energy)@v)

def normalize(logw):
    x=np.asarray(logw,dtype=float)
    q=np.exp(x-np.max(x))
    return q/q.sum()

def run(out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    r,m,P,Q=example();phi=np.array([.9,2.1]);s=np.array([1,-1])
    E,g,H=derivatives(phi,s,r,m,P,Q)
    eps=1e-5
    numerical=np.column_stack([(derivatives(phi+eps*d,s,r,m,P,Q)[1]-derivatives(phi-eps*d,s,r,m,P,Q)[1])/(2*eps) for d in np.eye(2)])
    logs=[log_interior_mass(0,[[100.]]),log_interior_mass(1,[[1.]])]
    matrix=np.array([[4.,1.2],[1.2,2.]])
    rows=[dict(slope=g,analytic=one_sided(g,1),quadrature=direct_one_sided(g,1)) for g in (0.,1.,3.,10.,100.)]
    result=dict(hessian=H.tolist(),max_hessian_difference=float(np.max(abs(H-numerical))),
        interior_probabilities=normalize(logs).tolist(),mass_ratio=math.exp(logs[1]-logs[0]),
        boundary_1d=rows,boundary_2d=dict(analytic=one_boundary_mass(0,3,matrix),quadrature=direct_two_dimensional(3,matrix)))
    data=json.dumps(result,indent=2)+"\n"
    (out/"D7_examples.json").write_text(data,encoding="utf-8")
    print(data,end="")
    return result

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output-dir",type=Path,default=Path(__file__).parent/"outputs")
    run(p.parse_args().output_dir)
