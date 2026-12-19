
import sys
import os
import unittest

sys.path.insert(
    0,
    os.path.abspath(os.path.join(os.path.dirname(__file__), "../code"))
)

from reflection import reflect_point, reflect_about_line
from matrix import apply_transform, inverse


def close_point(actual, expected, places=6):
    return (
        abs(actual[0] - expected[0]) < 10 ** -places
        and abs(actual[1] - expected[1]) < 10 ** -places
    )


class TestReflection(unittest.TestCase):

    def test_reflection_across_y_equals_x_plus_one(self):
        result = reflect_point((4, 1), 1, 1)
        self.assertTrue(close_point(result, (0, 5)))

    def test_reflection_across_x_axis(self):
        result = reflect_point((3, 4), 0, 0)
        self.assertTrue(close_point(result, (3, -4)))

    def test_reflection_across_y_equals_x(self):
        result = reflect_point((2, 5), 1, 0)
        self.assertTrue(close_point(result, (5, 2)))

    def test_point_on_line_remains_unchanged(self):
        point = (3, 4)
        result = reflect_point(point, 1, 1)
        self.assertTrue(close_point(result, point))

    def test_reflection_is_reversible(self):
        point = (4, 1)
        matrix = reflect_about_line(1, 1)

        reflected = apply_transform(matrix, point)
        recovered = apply_transform(inverse(matrix), reflected)

        self.assertTrue(close_point(recovered, point))


if __name__ == "__main__":
    unittest.main(verbosity=2)
