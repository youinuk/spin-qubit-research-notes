import sys
import math
from pathlib import Path
import unittest
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from D7_constrained_laplace import example,derivatives,log_interior_mass,one_sided,one_boundary_mass,direct_one_sided,direct_two_dimensional,normalize

class TestD7(unittest.TestCase):
    def test_exact_hessian(self):
        r,m,P,Q=example()
        for phi in (np.array([.9,2.1]),np.array([1.5,1.8])):
            s=np.array([1,-1]);eps=1e-5
            _,g,H=derivatives(phi,s,r,m,P,Q)
            num=np.column_stack([(derivatives(phi+eps*d,s,r,m,P,Q)[1]-derivatives(phi-eps*d,s,r,m,P,Q)[1])/(2*eps) for d in np.eye(2)])
            np.testing.assert_allclose(H,num,atol=1e-7,rtol=1e-8)
            np.testing.assert_allclose(H,H.T,atol=1e-12)
    def test_conjugation(self):
        r,m,P,Q=example();p=np.array([.9,2.1]);s=np.array([1,-1])
        a=derivatives(p,s,r,m,P,Q);b=derivatives(p,-s,r,m,P,Q)
        for x,y in zip(a,b):np.testing.assert_allclose(x,y)
    def test_interior_mass(self):
        self.assertAlmostEqual(math.exp(log_interior_mass(0,[[100.]])),math.sqrt(2*math.pi)/10)
        self.assertAlmostEqual(math.exp(log_interior_mass(1,[[1.]])-log_interior_mass(0,[[100.]])),10/math.e)
    def test_indefinite_rejected(self):
        with self.assertRaises(np.linalg.LinAlgError):log_interior_mass(0,[[1.,0.],[0.,-1.]])
    def test_zero_slope(self):
        self.assertAlmostEqual(one_sided(0,2),.5*math.sqrt(2*math.pi/2))
    def test_boundary_integral(self):
        for g in (0.,1.,3.,10.,100.):
            np.testing.assert_allclose(one_sided(g,1),direct_one_sided(g,1),rtol=1e-10)
    def test_large_slope(self):
        self.assertAlmostEqual(1000*one_sided(1000,1),1,places=5)
    def test_correlated_boundary(self):
        H=np.array([[4.,1.2],[1.2,2.]])
        np.testing.assert_allclose(one_boundary_mass(0,3,H),direct_two_dimensional(3,H),rtol=1e-10)
    def test_log_normalization(self):
        p=normalize([-10000,-10001])
        np.testing.assert_allclose(p,[1/(1+math.exp(-1)),1/(1+math.exp(1))])
        self.assertAlmostEqual(p.sum(),1)
if __name__=="__main__":
    unittest.main()
