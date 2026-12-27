import math
import unittest
import numpy as np
from scipy.interpolate import PchipInterpolator

class Round2Checks(unittest.TestCase):
    def test_route_scale_and_shot_budget(self):
        self.assertAlmostEqual(2*math.pi*1e-3*192/77.76, 0.015514037795505151)
        self.assertEqual(4*(5+9+9),92)
        self.assertAlmostEqual(131072/92*.27581,392.94530782608695,places=4)
    def test_pchip_integral_derivative(self):
        f=PchipInterpolator([0,1,2,3,4],[40,42,51,52,55],extrapolate=False)
        I=lambda d:f.integrate(.5+d,2.5+d)
        d=.2; h=1e-4
        self.assertAlmostEqual((I(d+h)-I(d-h))/(2*h),f(2.5+d)-f(.5+d),places=6)
        self.assertAlmostEqual((I(d+h)-2*I(d)+I(d-h))/h**2,f.derivative()(2.5+d)-f.derivative()(.5+d),places=4)
    def test_count_nll_scaling_and_periodicity(self):
        nll=lambda k,n,p:-(k*np.log(p)+(n-k)*np.log1p(-p))
        self.assertAlmostEqual(nll(70,100,.3)-nll(70,100,.7),10*(nll(7,10,.3)-nll(7,10,.7)))
        phi=.83; phi0=.21; a=np.arange(4)*np.pi/2
        p=.3858272448979184+.1610013531531465*np.cos(phi+phi0+a)
        self.assertAlmostEqual(np.arctan2(p[3]-p[1],p[0]-p[2])-phi0,phi)
        np.testing.assert_allclose(p,.3858272448979184+.1610013531531465*np.cos(phi+phi0+a+2*np.pi))
    def test_winding_and_score(self):
        z=np.array([3.15,6.26,9.39]); y=(z+np.pi)%(2*np.pi)-np.pi
        np.testing.assert_allclose(z,y+2*np.pi)
        bad=y+2*np.pi*np.array([0,1,1])
        cost=lambda v:1e-4*np.diff(v)[0]**2+np.diff(v,n=2)[0]**2
        self.assertLess(cost(y),cost(bad))
    def test_partial_ridge_and_projection(self):
        D=np.diag([0.,1.]); X=np.array([[1.,1.],[2.,1.]])
        lam=1.; np.testing.assert_allclose((X.T@X+lam*D)-X.T@X,D)
        self.assertFalse(np.allclose(np.linalg.eigvalsh(X.T@X+lam*D)-np.linalg.eigvalsh(X.T@X),lam))
        self.assertAlmostEqual(math.sqrt(1-.024055**2),.9997106366,places=9)
    def test_ridge_offset(self):
        X=np.column_stack([[200.,400.,600.],[.4,.8,1.]])
        y=np.array([3.1,6.21,9.31]); P=np.diag([0.,1.]); shifted=y-2*np.pi
        fit=lambda A,b:np.linalg.pinv(np.vstack([A,P]))@np.r_[b,0.,0.]
        np.testing.assert_allclose(fit(X,y),[.01551761,.00014085],atol=5e-9)
        np.testing.assert_allclose(fit(X,shifted),[.00268575,-.35384143],atol=5e-9)
        M=X[[0,2]]-X[1]
        aa=lambda b:fit(M,b[[0,2]]-b[1])
        np.testing.assert_allclose(aa(y),aa(shifted),atol=1e-14)
        np.testing.assert_allclose(aa(y),[.01552353,.00098039],atol=5e-9)
    def test_paired_counts_and_mcnemar(self):
        a,b,c,d=29,1,12,6
        self.assertEqual(a+b+c+d,48); self.assertEqual(c+d,18);self.assertEqual(b+d,7)
        p=lambda b,c: min(1.,2*sum(math.comb(b+c,k) for k in range(min(b,c)+1))/2**(b+c))
        self.assertAlmostEqual(p(b,c),28/8192);self.assertAlmostEqual(p(0,22),2/2**22)
        self.assertLess(15/24,.8);self.assertGreater(46/48,.8)
if __name__=='__main__':unittest.main()
