import math
import unittest
from itertools import product

import numpy as np
from numpy.testing import assert_allclose, assert_array_equal

import B1_larmor_phase as b1
import B2_ramsey_measurement as b2
import B3_phase_wrapping as b3
import B4_identifiability as b4
import B5_beam_search as b5
import B6_likelihood_optimization as b6
import B7_results_statistics as b7


class LarmorTests(unittest.TestCase):
    def test_constant_profile_matches_analytic_out_and_back(self):
        x = np.array([2., 5., 10., 15.])
        f_mhz = 50.
        gamma, phase, duration = b1.round_trip_phase(x, np.full_like(x, f_mhz), 20., 50.)
        expected_duration_ns = 2 * (15 - 2) / (20 / 50)
        self.assertAlmostEqual(duration, expected_duration_ns)
        self.assertAlmostEqual(phase, 2 * np.pi * 1e-3 * f_mhz * expected_duration_ns)
        self.assertAlmostEqual(phase, gamma * f_mhz * (15 - 2))

    def test_linear_profile_matches_note(self):
        x, f = b1.example_profile()
        results = b1.round_trip_phase(x, f, b1.REFERENCE_LENGTH_NM, b1.REFERENCE_ONEWAY_NS)
        assert_allclose(results, [0.015514037795505151, 27.925268031909273, 74.07407407407408])


class RamseyTests(unittest.TestCase):
    def test_minus_alpha_quadrature_recovers_positive_phase(self):
        alpha = np.arange(4) * np.pi / 2
        p = b2.ramsey_probability(0.8, alpha)
        self.assertGreater(p[1], p[3])
        self.assertAlmostEqual(b2.quadrature_phase(p, 1), 0.8)
        k = np.rint(1000 * p).astype(int)
        assert_array_equal(k, [744, 751, 256, 249])
        self.assertAlmostEqual(b2.quadrature_phase(k, 1000), 0.799538634987202)

    def test_probability_and_count_nll_are_periodic(self):
        alpha = np.arange(4) * np.pi / 2
        p = b2.ramsey_probability(-0.93, alpha)
        assert_allclose(b2.ramsey_probability(-0.93 + 2 * np.pi, alpha), p)
        k = np.array([744, 751, 256, 249])
        args = (alpha, 0.5, 0.35, 1000, k)
        self.assertAlmostEqual(b2.count_nll(-0.93, *args), b2.count_nll(-0.93 - 2 * np.pi, *args))


class WrappingTests(unittest.TestCase):
    def test_half_open_branch_and_reconstruction(self):
        assert_allclose(b3.wrap([np.pi, -np.pi, 3 * np.pi]), [-np.pi] * 3)
        z = b3.example_targets()
        k = b3.winding(z)
        assert_array_equal(k, [1, 1, 2])
        assert_allclose(b3.wrap(z) + 2 * np.pi * k, z)

    def test_anchor_relative_winding_is_unchanged_by_common_offset(self):
        z = b3.example_targets()
        anchor = int(np.argmin(np.abs(b3.wrap(z))))
        self.assertEqual(anchor, 1)
        assert_array_equal(b3.relative_to_anchor(b3.winding(z), anchor), [0, 0, 1])
        assert_array_equal(
            b3.relative_to_anchor(b3.winding(z - 6 * np.pi), anchor), [0, 0, 1]
        )
        assert_allclose(b3.relative_to_anchor(z, anchor), [-3.844807346410207, 0., 4.])


class IdentifiabilityTests(unittest.TestCase):
    def test_projection_residual_is_orthogonal(self):
        _, A, F = b4.example_designs()[0]
        perp = A - b4.projection(A, F)
        assert_allclose(F.T @ perp, 0, atol=1e-14)
        self.assertAlmostEqual(b4.diagnostics(A, F)[0], 0.05 / np.sqrt(1 + 0.05**2))

    def test_rank_and_svd_for_all_three_designs(self):
        expected = [
            (0.04993761694389223, [1.41377238, 0.03532225], 40.02498439450079),
            (0.6344161798746029, [1.33153733, 0.47645392], 2.79468229060826),
            (0.04993761694389223, [1.41377238, 0.03532225], 40.02498439450079),
        ]
        for (name, A, F), (residual, s, condition) in zip(b4.example_designs(), expected):
            with self.subTest(design=name):
                got_residual, got_s, got_condition, rank = b4.diagnostics(A, F)
                self.assertEqual(rank, 2)
                assert_allclose(got_s, s, atol=1e-8)
                self.assertAlmostEqual(got_residual, residual)
                self.assertAlmostEqual(got_condition, condition)

    def test_rank_deficiency_and_zero_column(self):
        A = np.array([1., 0.])
        F = np.array([[1., 0.], [0., 0.]])
        residual, s, condition, rank = b4.diagnostics(A, F)
        self.assertAlmostEqual(residual, 0.)
        self.assertEqual(rank, 1)
        assert_allclose(s, [np.sqrt(2), 0.])
        self.assertTrue(np.isinf(condition))


class BeamTests(unittest.TestCase):
    def test_differenced_fit_invariant_to_distinct_family_offsets(self):
        X = np.array([[1., 0.], [2., 0.], [3., 0.], [0., 1.], [0., 2.]])
        y = X @ [1., 0.5]
        D = b5.difference_matrix((3, 2), (1, 0))
        family_offsets = 2 * np.pi * np.array([2, 2, 2, -1, -1])
        assert_allclose(D @ family_offsets, 0)
        absolute, differenced = b5.offset_fits(X, y + family_offsets, D)
        assert_allclose(differenced, [1., 0.5])
        self.assertFalse(np.allclose(absolute, differenced))

    def test_wide_beam_matches_independent_exhaustive_search(self):
        x, wrapped, _ = b5.beam_example()
        max_winding = 3
        all_paths = {}
        for tail in product(range(-2, max_winding + 1), repeat=x.size - 1):
            candidate = wrapped + 2 * np.pi * np.array((0, *tail))
            steps = np.diff(candidate)
            if np.any(steps < -0.10):
                continue
            slopes = steps / np.diff(x)
            score = 1e-4 * slopes[0]**2 + np.sum(np.diff(slopes)**2)
            all_paths[tuple(candidate)] = score
        _, *_, final = b5.beam_search(x, wrapped, width=6**3, max_winding=max_winding)
        self.assertEqual(set(all_paths), {c.phases for c in final})
        assert_allclose([c.score for c in final], sorted(all_paths.values()), atol=1e-15)

    def test_narrow_beam_reproduces_documented_paths_and_scores(self):
        _, wrapped, stages = b5.beam_example()
        self.assertEqual([len(stage) for stage in stages], [1, 2, 2, 2])
        assert_allclose([c.score for c in stages[-1]], [7.16699997e-6, 0.394791343], rtol=1e-8)
        assert_allclose(stages[-1][1].phases[-1] - stages[-1][0].phases[-1], 2 * np.pi)
        for candidate in stages[-1]:
            assert_allclose(b3.wrap(candidate.phases), wrapped)

    def test_infeasible_stage_is_visible(self):
        stages = b5.beam_search([0., 1.], [3., -3.], width=2, max_winding=-2)
        self.assertEqual(stages[-1], ())


class LikelihoodTests(unittest.TestCase):
    def test_plus_alpha_count_likelihood(self):
        phases = np.array([0.8])
        p = b6.readout_probability(phases)
        self.assertLess(p[0, 1], p[0, 3])
        k = np.array([[11, 8, 4, 10]])
        n = 20
        expected = float(-np.sum(np.log(p**k * (1 - p)**(n - k))))
        self.assertAlmostEqual(b6.count_nll(phases, n, k), expected)
        self.assertAlmostEqual(b6.count_nll(phases + 2 * np.pi, n, k), expected)

    def test_ridge_penalizes_correction_only(self):
        X = np.array([[1., 0.], [1.7, 1.]])
        n = 1000
        k = np.rint(n * b6.readout_probability([0.8, 1.4])).astype(int)
        for beta in [np.array([0.8, -0.4]), np.array([1.5, -0.4]), np.array([0.8, 0.])]:
            pure = b6.ridge_objective(beta, X, n, k, 0.)
            self.assertAlmostEqual(b6.ridge_objective(beta, X, n, k, 5.) - pure, 5 * beta[1]**2)

    def test_documented_multistart_keeps_distinct_optima_and_boundary(self):
        objective, fits = b6.scalar_example()
        assert_allclose([fit.x[0] for _, fit in fits], [0.799556, 12., 12., 7.938873], atol=5e-5)
        assert_allclose([fit.fun for _, fit in fits], [5112.002810, 5293.090395, 5293.090395, 5209.494406],
                        atol=5e-5, rtol=0)
        for start, fit in fits:
            self.assertTrue(fit.success)
            self.assertLessEqual(fit.fun, objective([start]))

    def test_beam_to_ridge_runs_all_four_pairs_and_recovers_teaching_scale(self):
        fits = b6.ridge_beam_example()
        self.assertEqual([row.pair for row in fits], [(0, 0), (0, 1), (1, 0), (1, 1)])
        best = min(fits, key=lambda row: row.fit.fun)
        self.assertTrue(best.fit.success)
        assert_allclose(best.fit.x, [0.8, 0.3], atol=0.04)
        self.assertGreater(max(row.fit.fun for row in fits) - best.fit.fun, 100.)


class StatisticsTests(unittest.TestCase):
    def test_exact_mcnemar_matches_independent_binomial_tail(self):
        for b, c in b7.REPORTED_DISCORDANCE:
            with self.subTest(b=b, c=c):
                n = b + c
                tail = sum(math.comb(n, k) for k in range(min(b, c) + 1))
                expected = min(1.0, 2 * tail / 2**n)
                self.assertAlmostEqual(b7.exact_mcnemar(b, c), expected)
        self.assertIsNone(b7.exact_mcnemar(0, 0))

    def test_seed_and_discordance_denominators_are_distinct(self):
        counts = b7.E3_PAIRED
        self.assertEqual(counts.pairs, 48)
        self.assertEqual(counts.discordant, 13)
        self.assertEqual(counts.failures, (18, 7))
        self.assertAlmostEqual(b7.exact_mcnemar(counts.b, counts.c), 0.00341796875)

    def test_realization_rmse_uses_four_circular_errors(self):
        errors = np.array(b7.SYNTHETIC_ERRORS)
        expected = math.sqrt(sum(errors**2) / 4)
        self.assertAlmostEqual(b7.circular_rmse(errors + 2 * np.pi), expected)
        self.assertGreater(expected, 0.3)
