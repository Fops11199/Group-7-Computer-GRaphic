
import math


def translation(tx, ty):
    """Create a 2D translation matrix."""
    return [
        [1, 0, tx],
        [0, 1, ty],
        [0, 0, 1]
    ]


def rotation(angle):
    """Create a rotation matrix using an angle in degrees."""
    radians = math.radians(angle)

    cos_a = math.cos(radians)
    sin_a = math.sin(radians)

    return [
        [cos_a, -sin_a, 0],
        [sin_a,  cos_a, 0],
        [0, 0, 1]
    ]


def scaling(sx, sy):
    """Create a scaling matrix."""
    return [
        [sx, 0, 0],
        [0, sy, 0],
        [0, 0, 1]
    ]


def shearing(shx, shy):
    """Create a shearing matrix."""
    return [
        [1, shx, 0],
        [shy, 1, 0],
        [0, 0, 1]
    ]


def multiply(A, B):
    """Multiply two 3x3 matrices."""
    result = [[0 for _ in range(3)] for _ in range(3)]

    for i in range(3):
        for j in range(3):
            for k in range(3):
                result[i][j] += A[i][k] * B[k][j]

    return result


def apply_transform(matrix, point):
    """Apply a transformation matrix to a 2D point."""
    x, y = point

    vector = [x, y, 1]

    result = [
        sum(matrix[i][j] * vector[j] for j in range(3))
        for i in range(3)
    ]

    return result[0], result[1]


def inverse(matrix):
    """Calculate the inverse of a 3x3 matrix."""
    a, b, c = matrix[0]
    d, e, f = matrix[1]
    g, h, i = matrix[2]

    determinant = (
        a * (e * i - f * h)
        - b * (d * i - f * g)
        + c * (d * h - e * g)
    )

    if abs(determinant) < 1e-12:
        raise ValueError("Matrix is singular and has no inverse")

    cofactors = [
        [e * i - f * h, -(d * i - f * g), d * h - e * g],
        [-(b * i - c * h), a * i - c * g, -(a * h - b * g)],
        [b * f - c * e, -(a * f - c * d), a * e - b * d]
    ]

    adjugate = [
        [cofactors[j][k] for j in range(3)]
        for k in range(3)
    ]

    return [
        [value / determinant for value in row]
        for row in adjugate
    ]


if __name__ == "__main__":
    print("Translation:", translation(5, 3))
    print("Rotation:", rotation(90))
    print("Scaling:", scaling(2, 3))
    print("Shearing:", shearing(1, 0.5))

    point = (2, 3)
    transformed = apply_transform(translation(5, 3), point)

    print("Original point:", point)
    print("Translated point:", transformed)
