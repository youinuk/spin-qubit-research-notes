import sys
from pathlib import Path
import unittest
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from D3_global_symmetry import (hamiltonian, landscape, observables, propagate,
                                MODES, ROTATION, VELOCITIES)


class TestD3(unittest.TestCase):
    def test_spectrum(self):
        np.testing.assert_allclose(np.linalg.eigvalsh(hamiltonian(18+24j)), [-30,30])

    def test_unitary_conjugation(self):
        X = np.array([[0,1],[1,0]])
        z = 18+24j
        np.testing.assert_allclose(X@hamiltonian(z)@X, hamiltonian(z.conjugate()))

    def test_unitary_rotation(self):
        U = np.diag(np.exp(1j*ROTATION*np.array([1,-1])/2))
        z = 18+24j
        np.testing.assert_allclose(U@hamiltonian(z)@U.conj().T,
                                   hamiltonian(z*np.exp(1j*ROTATION)))

    def test_observation_symmetries(self):
        x = np.linspace(0,120,481)
        ref = observables(landscape(x))
        for mode in ('global_conjugation','local_reflection'):
            np.testing.assert_allclose(observables(landscape(x,mode)),ref, atol=1e-14)
        rotated = observables(landscape(x,'global_rotation'))
        np.testing.assert_allclose(rotated[0],ref[0],atol=1e-14)
        self.assertGreater(np.max(np.abs(rotated[1]-ref[1])),0.1)

    def test_dynamics_global_invariance(self):
        for v in VELOCITIES:
            ref,_ = propagate(v,2400)
            for mode in ('global_conjugation','global_rotation'):
                q,norm = propagate(v,2400,mode)
                self.assertLess(abs(q-ref),1e-11)
                self.assertAlmostEqual(norm,1,places=10)

    def test_local_difference(self):
        ref,_ = propagate(20,4800)
        local,_ = propagate(20,4800,'local_reflection')
        self.assertGreater(abs(ref-local),0.02)

    def test_convergence_and_norm(self):
        for v in VELOCITIES:
            for mode in MODES:
                q1,n1 = propagate(v,2400,mode)
                q2,n2 = propagate(v,4800,mode)
                self.assertLess(abs(q1-q2),2e-6)
                self.assertTrue(0 <= q2 <= 1)
                self.assertAlmostEqual(n2,1,places=10)

if __name__ == '__main__':
    unittest.main()
