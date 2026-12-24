import sys
import unittest
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from D4_gaussian_process import se_cov,condition,innovation_factor,energy,two_point_example

class TestD4(unittest.TestCase):
    def setUp(self):
        self.K=se_cov(np.arange(8)*10.,1,15)+1e-8*np.eye(8)

    def test_kernel_scale(self):
        np.testing.assert_allclose(se_cov([0,20],2,20),4*np.array([[1,np.exp(-.5)],[np.exp(-.5),1]]))
        self.assertGreater(np.linalg.eigvalsh(self.K).min(),0)

    def test_condition_scalar(self):
        m,C,S=condition([[4]],[[.5]],[[.25]],[.2])
        np.testing.assert_allclose(m,[.32])
        np.testing.assert_allclose(C,[[.8]])

    def test_condition_covariance(self):
        H=np.eye(8)/2
        R=se_cov(np.arange(8)*10.,.1,25)+1e-8*np.eye(8)
        m,C,S=condition(self.K,H,R,np.linspace(-.2,.2,8))
        self.assertGreaterEqual(np.linalg.eigvalsh(C).min(),-1e-10)
        self.assertGreaterEqual(np.linalg.eigvalsh(self.K-C).min(),-1e-10)
        np.testing.assert_allclose(m,self.K@H.T@np.linalg.solve(S,np.linspace(-.2,.2,8)))

    def test_noise_limits(self):
        y=np.arange(8)*.1
        m,C,_=condition(self.K,np.eye(8),1e-12*np.eye(8),y)
        np.testing.assert_allclose(m,y,atol=1e-8)
        np.testing.assert_allclose(C,0,atol=1e-8)
        m,C,_=condition(self.K,np.eye(8),1e10*np.eye(8),y)
        np.testing.assert_allclose(m,0,atol=1e-8)
        np.testing.assert_allclose(C,self.K,atol=1e-8)

    def test_full_innovation(self):
        A,V=innovation_factor(self.K)
        np.testing.assert_allclose(A@self.K@A.T,np.diag(V),atol=1e-9)
        v=np.linspace(-.3,.5,8)
        self.assertAlmostEqual(energy(v,A,V),.5*v@np.linalg.solve(self.K,v),places=9)

    def test_lag(self):
        A,V=innovation_factor(self.K,3)
        self.assertTrue(np.all(V>0))
        for j in range(8):
            np.testing.assert_allclose(A[j,:max(0,j-3)],0)
        af,vf=innovation_factor(self.K,8)
        a,v=innovation_factor(self.K)
        np.testing.assert_allclose(af,a)
        np.testing.assert_allclose(vf,v)

    def test_correlated_noise_not_identical(self):
        r=two_point_example()
        self.assertNotAlmostEqual(r["0.0"]["mean"][0],r["0.8"]["mean"][0])
        R=.01*np.array([[1,.8],[.8,1]])
        self.assertAlmostEqual(np.array([1,-1])@R@np.array([1,-1]),.004)
        self.assertAlmostEqual(np.array([.5,.5])@R@np.array([.5,.5]),.009)

if __name__=="__main__":
    unittest.main()
