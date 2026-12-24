import sys
from pathlib import Path
import unittest
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from D5_inverse_problem_map import example,target,profile,grid_energy,compare

class TestD5(unittest.TestCase):
    def setUp(self):
        self.r,self.m,self.C,self.K=example()
        self.args=(self.r,self.m,self.C,self.K)
    def test_gradient(self):
        x=np.array([.9,2.1]);s=np.array([1,-1])
        _,g=target(x,s,*self.args)
        eps=1e-6
        num=np.array([(target(x+eps*d,s,*self.args)[0]-target(x-eps*d,s,*self.args)[0])/(2*eps) for d in np.eye(2)])
        np.testing.assert_allclose(g,num,rtol=1e-7,atol=1e-7)
    def test_conjugation(self):
        x=np.array([1.3,1.7]);s=np.array([1,-1])
        a,g=target(x,s,*self.args);b,h=target(x,-s,*self.args)
        self.assertAlmostEqual(a,b)
        np.testing.assert_allclose(g,h)
    def test_radius(self):
        p=np.array([.2,2.3]);s=np.array([1,-1])
        np.testing.assert_allclose(abs(self.r*(np.cos(p)+1j*s*np.sin(p))),self.r)
    def test_grid_scalar_agreement(self):
        s=np.array([1,-1]);t,E=grid_energy(s,*self.args,n=9)
        self.assertAlmostEqual(E[3,5],target(np.array([t[5],t[3]]),s,*self.args)[0])
    def test_profile_decreases_and_stationary(self):
        for row in compare():
            self.assertLessEqual(row["profile_energy"],row["plugin_energy"]+1e-12)
            self.assertLessEqual(row["profile_energy"],row["grid_min_energy"]+1e-8)
            self.assertLess(row["projected_gradient_residual"],1e-6)
            self.assertTrue(np.all(np.array(row["profile_phi"])>=0))
            self.assertTrue(np.all(np.array(row["profile_phi"])<=np.pi))
    def test_prior_completion(self):
        r,m,C,K=self.args
        H=np.eye(2)/2;R=.01*np.eye(2);y=np.array([.3,-.1])
        for u in (np.array([.2,-.4]),np.array([1.,1.5])):
            e=lambda v: .5*((y-H@v)@np.linalg.solve(R,y-H@v)+v@np.linalg.solve(K,v))
            d=u-m
            self.assertAlmostEqual(e(u)-e(m),.5*d@np.linalg.solve(C,d),places=10)
    def test_boundary_projected_residual(self):
        p=np.array([0.,np.pi]);g=np.array([1.,-1.])
        np.testing.assert_allclose(p-np.clip(p-g,0,np.pi),0)
if __name__=="__main__":
    unittest.main()
