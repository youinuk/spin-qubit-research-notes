import sys
from pathlib import Path
import unittest
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from D6_beam_search import example,node_cost,energy,beam,exhaustive,dynamic_programming,reflection_descent,compare

class TestD6(unittest.TestCase):
    def setUp(self):
        self.a,self.A,self.V,self.L=example()
        self.args=(self.a,self.A,self.V)
    def test_energy_factorization(self):
        s=(1,-1,1,1,-1,1,1,-1,1,1)
        self.assertAlmostEqual(energy(*self.args,s),sum(node_cost(*self.args,s[:j+1]) for j in range(len(s))),places=11)
    def test_conjugation(self):
        s=np.array([1,-1,1,1,-1,1,1,-1,1,1])
        self.assertAlmostEqual(energy(*self.args,s),energy(*self.args,-s))
    def test_exact_dp_and_full_beam(self):
        e,s=exhaustive(*self.args)
        for f,t in (dynamic_programming(*self.args,self.L),beam(*self.args,512)[0]):
            self.assertAlmostEqual(f,e,places=11)
            self.assertEqual(t,s)
    def test_dp_random_fixed_angles(self):
        rng=np.random.default_rng(17)
        for _ in range(5):
            a=rng.uniform(.1,2,len(self.a))
            e,_=exhaustive(a,self.A,self.V)
            f,_=dynamic_programming(a,self.A,self.V,self.L)
            self.assertAlmostEqual(e,f,places=10)
    def test_narrow_beam_counterexample(self):
        e,_=exhaustive(*self.args)
        self.assertGreater(beam(*self.args,1)[0][0]-e,.2)
        self.assertGreater(beam(*self.args,2)[0][0]-e,.05)
        self.assertAlmostEqual(beam(*self.args,4)[0][0],e,places=11)
        self.assertIsNotNone(compare()["beams"][0]["first_pruned_node"])
    def test_reflection_descent(self):
        start=beam(*self.args,1)[0][1]
        best,hist=reflection_descent(*self.args,start)
        self.assertEqual(best[1][0],1)
        self.assertTrue(all(e1>e2 for (e1,_),(e2,_) in zip(hist,hist[1:])))
        self.assertGreaterEqual(best[0]+1e-10,exhaustive(*self.args)[0])
    def test_invalid_lag(self):
        with self.assertRaises(ValueError):
            dynamic_programming(*self.args,1)
    def test_width_validation(self):
        with self.assertRaises(ValueError):
            beam(*self.args,0)
if __name__=="__main__":
    unittest.main()
