import unittest

import sympy as sp

from main import _build_systems
from ts_helper.analysis.root_locus import analyze_root_locus
from ts_helper.analysis.steady_state_error import analyze_steady_state_error
from ts_helper.analysis.stability import analyze_stability
from ts_helper.models.system import System, s
from ts_helper.output.plot_gen import get_rlocus_data
from ts_helper.parser.matlab_parser import parse_text


class ProcessingRegressionTests(unittest.TestCase):
    def test_multiline_tf_with_comments_and_two_vectors(self):
        parsed = parse_text(
            "H = tf([1 % numerator\n 2], ...\n [1 3]);"
        )
        self.assertFalse(parsed.warnings)
        systems = _build_systems(parsed.statements)
        self.assertEqual(len(systems), 1)
        self.assertEqual(systems[0].num_coeffs, [1, 2])
        self.assertEqual(systems[0].den_coeffs, [1, 3])

    def test_symbolic_vector_entries_are_resolved(self):
        parsed = parse_text("k = 5\nH = tf([k 1], [1 k]);")
        systems = _build_systems(parsed.statements)
        self.assertEqual(len(systems), 1)
        self.assertEqual(systems[0].num_coeffs, [5, 1])
        self.assertEqual(systems[0].den_coeffs, [1, 5])

    def test_zpk_with_poles_only_accepts_empty_zero_list(self):
        parsed = parse_text("H = zpk([], [0 -1 -3], 5);")
        systems = _build_systems(parsed.statements)
        self.assertEqual(len(systems), 1)
        self.assertEqual(systems[0].zeros, [])
        self.assertEqual(set(systems[0].poles), {sp.Integer(-3), sp.Integer(-1), sp.Integer(0)})

    def test_invalid_transfer_function_is_rejected(self):
        with self.assertRaises(Exception):
            System.from_tf([], [1, 2])
        with self.assertRaises(Exception):
            System.from_tf([1], [0, 0])

    def test_fcc_round_trip_preserves_direct_feedthrough(self):
        system = System.from_tf([1, 2], [1, 1])
        A, B, C, D = system.to_ss_fcc()
        realized = System.from_ss(A, B, C, D)
        self.assertEqual(sp.cancel(realized.tf_expr - system.tf_expr), 0)

    def test_routh_classifies_imaginary_axis_system_as_not_stable(self):
        result = analyze_stability(System.from_tf([1], [1, 0, 1]))
        self.assertIn("marginal", result.conclusion.lower())
        self.assertNotIn("Sistemul este **stabil**.", result.conclusion)

    def test_root_locus_uses_constant_numerator_at_constant_term(self):
        data = get_rlocus_data(System.from_tf([1], [1, 2, 1]))
        # At k=0.01, the closed-loop polynomial is s^2 + 2s + 1.01.
        expected = sorted(sp.nroots(s**2 + 2*s + sp.Rational(101, 100)), key=lambda z: float(sp.re(z)))
        actual = sorted(
            [complex(data["branches_real"][0][0], data["branches_imag"][0][0]),
             complex(data["branches_real"][1][0], data["branches_imag"][1][0])],
            key=lambda z: z.real,
        )
        for got, want in zip(actual, expected):
            self.assertAlmostEqual(got.real, float(sp.re(want)), places=6)
            self.assertAlmostEqual(got.imag, float(sp.im(want)), places=6)

    def test_steady_state_error_rejects_unstable_closed_loop_limit(self):
        system = System.from_tf([-1, -10], [1, 6, 11, 6])
        result = analyze_steady_state_error(system)

        self.assertIn("instabil", result.conclusion.lower())
        self.assertIn("nu converge", result.conclusion.lower())

    def test_root_locus_reports_exact_crossing_and_positive_gain_candidates(self):
        system = System.from_tf([-1, -10], [1, 6, 11, 6])
        result = analyze_root_locus(system)

        crossings = result.imaginaryAxisCrossings
        self.assertEqual(len(crossings), 1)
        self.assertEqual(crossings[0][0], sp.Rational(3, 5))
        self.assertEqual(crossings[0][1], 0)

        valid_points = result.validBreakawayPoints
        self.assertEqual(len(valid_points), 2)
        self.assertEqual(
            sorted(round(float(point), 6) for point, _ in valid_points),
            [-13.972093, -2.592145],
        )


if __name__ == "__main__":
    unittest.main()