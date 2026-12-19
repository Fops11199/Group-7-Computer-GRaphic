
import sys
import os
import unittest

sys.path.insert(
    0,
    os.path.abspath(os.path.join(os.path.dirname(__file__), "../code"))
)

from matrix import (
    translation,
    rotation,
    scaling,
    shearing,
    multiply,
    apply_transform,
    inverse
)


def close_point(actual, expected, places=6):
    return (
        abs(actual[0] - expected[0]) < 10 ** -places
        and abs(actual[1] - expected[1]) < 10 ** -places
    )


class TestTransformations(unittest.TestCase):

    def test_translation(self):
        result = apply_transform(translation(5, 3), (2, 3))
        self.assertTrue(close_point(result, (7, 6)))

    def test_rotation(self):
        result = apply_transform(rotation(90), (1, 0))
        self.assertTrue(close_point(result, (0, 1)))

    def test_scaling(self):
        result = apply_transform(scaling(2, 3), (2, 3))
        self.assertTrue(close_point(result, (4, 9)))

    def test_shearing(self):
        result = apply_transform(shearing(1, 0.5), (2, 3))
        self.assertTrue(close_point(result, (5, 4)))

    def test_matrix_multiplication(self):
        combined = multiply(
            translation(5, 3),
            scaling(2, 2)
        )

        result = apply_transform(combined, (2, 3))

        self.assertTrue(close_point(result, (9, 9)))

    def test_inverse(self):
        matrix = translation(5, 3)
        reverse = inverse(matrix)

        original = (2, 3)
        transformed = apply_transform(matrix, original)
        recovered = apply_transform(reverse, transformed)

        self.assertTrue(close_point(recovered, original))

    def test_singular_matrix(self):
        with self.assertRaises(ValueError):
            inverse(scaling(0, 1))


if __name__ == "__main__":
    unittest.main(verbosity=2)

