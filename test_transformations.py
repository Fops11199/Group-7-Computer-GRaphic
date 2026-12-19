import math
import unittest

from transformations import (
    identity, translation, rotation, scaling, shear, multiply,
    apply_matrix, inverse_matrix, inverse_composite,
    reflect_about_line, reflection_matrix_about_line
)


class TransformationTests(unittest.TestCase):
    def assertPointAlmostEqual(self, actual, expected, places=6):
        self.assertAlmostEqual(actual[0], expected[0], places=places)
        self.assertAlmostEqual(actual[1], expected[1], places=places)

    def assertMatrixAlmostEqual(self, actual, expected, places=6):
        for i in range(3):
            for j in range(3):
                self.assertAlmostEqual(actual[i][j], expected[i][j], places=places)

    def test_translation(self):
        self.assertPointAlmostEqual(apply_matrix(translation(5, 3), (2, 4)), (7, 7))

    def test_rotation(self):
        self.assertPointAlmostEqual(apply_matrix(rotation(90), (2, 0)), (0, 2))

    def test_scaling(self):
        self.assertPointAlmostEqual(apply_matrix(scaling(2, 3), (2, 4)), (4, 12))

    def test_shear(self):
        self.assertPointAlmostEqual(apply_matrix(shear(1, 0), (2, 4)), (6, 4))

    def test_composite_order(self):
        combined = multiply(translation(5, 3), scaling(2, 2))
        self.assertPointAlmostEqual(apply_matrix(combined, (2, 4)), (9, 11))

    def test_inverse_translation(self):
        m = translation(8, -3)
        self.assertMatrixAlmostEqual(multiply(m, inverse_matrix(m)), identity())

    def test_inverse_composite_reverse_order(self):
        a, b, c = translation(3, 4), rotation(30), scaling(2, 5)
        composite = multiply(multiply(a, b), c)
        inv = inverse_composite(a, b, c)
        self.assertMatrixAlmostEqual(multiply(composite, inv), identity())

    def test_singular_matrix_rejected(self):
        with self.assertRaises(ValueError):
            inverse_matrix(scaling(0, 1))

    def test_required_reflection_point(self):
        reflected, matrix = reflect_about_line((4, 1), 1, 1)
        self.assertPointAlmostEqual(reflected, (0, 5))
        expected = [[0, 1, -1], [1, 0, 1], [0, 0, 1]]
        self.assertMatrixAlmostEqual(matrix, expected)

    def test_reflection_round_trip(self):
        reflected, _ = reflect_about_line((4, 1), 1, 1)
        returned, _ = reflect_about_line(reflected, 1, 1)
        self.assertPointAlmostEqual(returned, (4, 1))

    def test_point_on_reflection_line(self):
        reflected, _ = reflect_about_line((2, 3), 1, 1)
        self.assertPointAlmostEqual(reflected, (2, 3))


if __name__ == "__main__":
    unittest.main(verbosity=2)
