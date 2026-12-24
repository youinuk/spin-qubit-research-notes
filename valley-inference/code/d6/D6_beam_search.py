"""Fixed-angle, finite-lag sign search: independent educational counterexample."""
from pathlib import Path
import argparse
import itertools
import json
import numpy as np

def example():
    a=np.array([1.16,.52,.12,.08,1.47,1.65,1.11,1.33,1.,1.69])
    x=np.arange(len(a))*10.
    K=np.exp(-.5*((x[:,None]-x[None,:])/15.)**2)+1e-8*np.eye(len(a))
    lag=3
    A=np.eye(len(a)); V=np.empty(len(a))
    for j in range(len(a)):
        p=np.arange(max(0,j-lag),j)
        w=np.linalg.solve(K[np.ix_(p,p)],K[p,j]) if p.size else np.empty(0)
        A[j,p]=-w
        V[j]=K[j,j]-K[j,p]@w
    return a,A,V,lag

def node_cost(a,A,V,s):
    j=len(s)-1
    return float(.5*(A[j,:j+1]@(a[:j+1]*np.asarray(s)))**2/V[j])

def contributions(a,A,V,s):
    return .5*(A@(a*np.asarray(s)))**2/V

def energy(a,A,V,s):
    return float(np.sum(contributions(a,A,V,s)))

def beam(a,A,V,width):
    if width<1: raise ValueError("positive width required")
    rows=[(0.,())]
    history=[]
    for j in range(len(a)):
        rows=sorted((e+node_cost(a,A,V,s+(t,)),s+(t,)) for e,s in rows
                    for t in ((1,) if j==0 else (-1,1)))[:width]
        history.append(rows.copy())
    return rows[0],history

def exhaustive(a,A,V):
    return min((energy(a,A,V,(1,)+s),(1,)+s)
               for s in itertools.product((-1,1),repeat=len(a)-1))

def dynamic_programming(a,A,V,lag):
    if lag<0 or any(np.any(A[j,:max(0,j-lag)]!=0) for j in range(len(a))):
        raise ValueError("innovation matrix must respect declared lag")
    states={(): (0.,())}
    for j in range(len(a)):
        new={}
        for e,s in states.values():
            for t in ((1,) if j==0 else (-1,1)):
                p=s+(t,)
                key=p[-lag:] if lag else ()
                candidate=(e+node_cost(a,A,V,p),p)
                if key not in new or candidate<new[key]:
                    new[key]=candidate
        states=new
    return min(states.values())

def reflection_descent(a,A,V,start,max_moves=6):
    s=tuple(start)
    if s[0]!=1 or max_moves<0: raise ValueError("quotient representative required")
    best=(energy(a,A,V,s),s)
    history=[best]
    for _ in range(max_moves):
        e,s=best
        # Enumerate simple contiguous reflections without flipping the fixed first sign.
        candidate=min((energy(a,A,V,p),p) for i in range(1,len(s))
                      for j in range(i+1,len(s)+1)
                      for p in [s[:i]+tuple(-t for t in s[i:j])+s[j:]])
        if candidate[0]>=e-1e-12: break
        best=candidate
        history.append(best)
    return best,history

def compare():
    a,A,V,L=example()
    exact=exhaustive(a,A,V); dp=dynamic_programming(a,A,V,L)
    rows=[]
    for width in (1,2,4,8,16,512):
        (e,s),hist=beam(a,A,V,width)
        pruned=next((j for j,layer in enumerate(hist) if not any(p==exact[1][:j+1] for _,p in layer)),None)
        rows.append(dict(width=width,energy=e,sign=s,first_pruned_node=pruned))
    improved,history=reflection_descent(a,A,V,rows[0]["sign"])
    return dict(amplitudes=a.tolist(),lag=L,quotient_paths=2**(len(a)-1),
                exhaustive=dict(energy=exact[0],sign=exact[1]),
                dp=dict(energy=dp[0],sign=dp[1]),beams=rows,
                reflection=dict(energy=improved[0],sign=improved[1],history=[{"energy":e,"sign":s} for e,s in history]))

def run(out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    result=compare();s=json.dumps(result,indent=2)+"\n"
    (out/"D6_examples.json").write_text(s,encoding="utf-8")
    print(s,end="")

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output-dir",type=Path,default=Path(__file__).parent/"outputs")
    run(p.parse_args().output_dir)
