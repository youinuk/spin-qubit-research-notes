"""D-4 educational GP conditioning and fixed-lag innovations; not research code."""
import argparse
import json
from pathlib import Path
import numpy as np


def se_cov(x, sigma, length):
    x = np.asarray(x, dtype=float)
    if x.ndim != 1 or sigma <= 0 or length <= 0:
        raise ValueError("positive scales and 1D positions required")
    return sigma**2 * np.exp(-0.5*((x[:, None]-x[None, :])/length)**2)


def condition(K, H, R, y):
    """Zero-mean linear Gaussian model; K and R are separate covariances."""
    K, H, R, y = (np.asarray(a, dtype=float) for a in (K, H, R, y))
    S = H @ K @ H.T + R
    L = np.linalg.cholesky(S)
    cross = K @ H.T
    mean = cross @ np.linalg.solve(L.T, np.linalg.solve(L, y))
    V = np.linalg.solve(L, cross.T)
    cov = K - V.T @ V
    return mean, (cov+cov.T)/2, S


def innovation_factor(K, lag=None):
    """Ordered full GP recursion (None) or finite predecessor lag."""
    K = np.asarray(K, dtype=float)
    if K.ndim != 2 or K.shape[0] != K.shape[1]:
        raise ValueError("square covariance required")
    if lag is not None and (not isinstance(lag, int) or lag < 0):
        raise ValueError("nonnegative integer lag or None required")
    n = len(K)
    A = np.eye(n)
    V = np.empty(n)
    for j in range(n):
        p = np.arange(0 if lag is None else max(0,j-lag),j)
        if p.size:
            w = np.linalg.solve(K[np.ix_(p,p)], K[p,j])
            A[j,p] = -w
            V[j] = K[j,j] - K[j,p] @ w
        else:
            V[j] = K[j,j]
        if V[j] <= 0:
            raise ValueError("nonpositive innovation variance; inspect conditioning")
    return A,V


def energy(v, A, V):
    return float(0.5*np.sum((A@v)**2/V))


def two_point_example():
    K = se_cov([0,20], 1, 20)
    H = np.eye(2)/2
    y = np.array([0.3,-0.1])
    out = {}
    for rho in (0.,0.8):
        R = 0.01*np.array([[1,rho],[rho,1]])
        m,C,S = condition(K,H,R,y)
        out[str(rho)] = dict(S=S.tolist(),mean=m.tolist(),covariance=C.tolist(),
                              eigenvalues=np.linalg.eigvalsh(C).tolist())
    return out


def run(output_dir):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    result = two_point_example()
    x = np.arange(8)*10.
    K = se_cov(x,1,15) + 1e-8*np.eye(len(x))
    v = np.array([.2,.4,.7,.8,.5,.1,-.2,-.4])
    af,vf = innovation_factor(K)
    al,vl = innovation_factor(K,3)
    result["innovation_example"] = dict(
        jitter=1e-8, full_energy=energy(v,af,vf),
        direct_energy=float(.5*v@np.linalg.solve(K,v)),
        lag3_energy=energy(v,al,vl))
    s = json.dumps(result, indent=2)+"\n"
    (output_dir/"D4_examples.json").write_text(s,encoding="utf-8")
    print(s,end="")
    return result


if __name__=="__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output-dir",type=Path,default=Path(__file__).parent/"outputs")
    run(p.parse_args().output_dir)
