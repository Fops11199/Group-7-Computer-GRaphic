
import math

from matrix import translation, rotation, multiply, apply_transform


def rotation_about_point_matrix(angle_deg, xc, yc):
    """Build a rotation matrix around an arbitrary centre."""
    return multiply(
        translation(xc, yc),
        multiply(
            rotation(angle_deg),
            translation(-xc, -yc)
        )
    )


def transform_points(points, matrix):
    """Transform a list of (x, y) points."""
    transformed = []

    for point in points:
        x, y = apply_transform(matrix, point)
        transformed.append((round(x), round(y)))

    return transformed
