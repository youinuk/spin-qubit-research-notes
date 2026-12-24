"""New educational example for Paper 3 D-3; not the frozen research propagator."""
import argparse
import csv
from pathlib import Path
import numpy as np

HBAR = 0.6582119569  # micro-eV ns
LENGTH = 120.0  # nm
CROSSING = 45.0  # nm
RADIUS = 2.0  # micro-eV, deliberately synthetic
ROTATION = 0.73  # rad
VELOCITIES = (1.0, 5.6, 10.0, 20.0)  # m/s
MODES = ('reference', 'global_conjugation', 'global_rotation', 'local_reflection')


def hamiltonian(delta):
    return np.array([[0, delta], [np.conj(delta), 0]], dtype=complex)


def landscape(x, mode='reference'):
    x = np.asarray(x, dtype=float)
    if mode not in MODES:
        raise ValueError(f'unknown mode: {mode}')
    phi = np.where(x < CROSSING,
                   1.7*np.sin(np.pi*x/CROSSING)**2,
                   -1.2*np.sin(np.pi*(x-CROSSING)/(LENGTH-CROSSING))**2)
    delta = RADIUS*np.exp(1j*phi)
    if mode == 'global_conjugation':
        return np.conj(delta)
    if mode == 'global_rotation':
        return delta*np.exp(1j*ROTATION)
    if mode == 'local_reflection':
        return np.where(x < CROSSING, np.conj(delta), delta)
    return delta


def observables(delta):
    r = np.abs(delta)
    return 2*r, np.real(delta)/r


def propagate(velocity, n_steps=4800, mode='reference'):
    """Constant-speed midpoint evolution, instantaneous ground -> upper population."""
    if velocity <= 0 or n_steps < 1:
        raise ValueError('positive velocity and number of steps required')
    x = np.linspace(0, LENGTH, n_steps+1)
    mid = (x[1:]+x[:-1])/2
    dt = LENGTH/n_steps/velocity  # nm/(m/s) = ns
    _, vi = np.linalg.eigh(hamiltonian(landscape(0., mode)))
    _, vf = np.linalg.eigh(hamiltonian(landscape(LENGTH, mode)))
    psi = vi[:, 0]
    for delta in landscape(mid, mode):
        r = abs(delta)
        a = r*dt/HBAR
        # H^2=r^2 I: exact step exponential for constant midpoint H.
        psi = np.cos(a)*psi - 1j*np.sin(a)*(hamiltonian(delta)@psi)/r
    return float(abs(np.vdot(vf[:, 1], psi))**2), float(np.vdot(psi, psi).real)


def run(output_dir, n_steps=4800):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    rows = []
    for speed in VELOCITIES:
        for mode in MODES:
            q, norm = propagate(speed, n_steps, mode)
            rows.append({'velocity_m_s':speed, 'mode':mode, 'Qv':q, 'norm':norm})
    with (output_dir/'D3_probabilities.csv').open('w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader(); writer.writerows(rows)
    for row in rows:
        print(f"{row['velocity_m_s']:4g} {row['mode']:20s} {row['Qv']:.12g} norm={row['norm']:.12g}")
    return rows


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output-dir', type=Path, default=Path(__file__).parent/'outputs')
    p.add_argument('--steps', type=int, default=4800)
    args = p.parse_args()
    run(args.output_dir, args.steps)
