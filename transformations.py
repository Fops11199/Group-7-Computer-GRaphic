"""2D homogeneous transformation library for COME5101 Task 4.

Convention: points are column vectors [x, y, 1]^T.
For C = A * B, B is applied first.
"""
import math


def _check_3x3(matrix):
    if len(matrix) != 3 or any(len(row) != 3 for row in matrix):
        raise ValueError("A transformation matrix must be 3x3.")


def identity():
    return [[1.0, 0.0, 0.0],
            [0.0, 1.0, 0.0],
            [0.0, 0.0, 1.0]]


def translation(tx, ty):
    return [[1.0, 0.0, float(tx)],
            [0.0, 1.0, float(ty)],
            [0.0, 0.0, 1.0]]


def rotation(angle_degrees):
    angle = math.radians(angle_degrees)
    c, s = math.cos(angle), math.sin(angle)
    return [[c, -s, 0.0],
            [s,  c, 0.0],
            [0.0, 0.0, 1.0]]


def scaling(sx, sy):
    return [[float(sx), 0.0, 0.0],
            [0.0, float(sy), 0.0],
            [0.0, 0.0, 1.0]]


def shear(shx, shy):
    return [[1.0, float(shx), 0.0],
            [float(shy), 1.0, 0.0],
            [0.0, 0.0, 1.0]]


def multiply(a, b):
    _check_3x3(a)
    _check_3x3(b)
    result = [[0.0] * 3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            for k in range(3):
                result[i][j] += a[i][k] * b[k][j]
    return result


def apply_matrix(matrix, point):
    _check_3x3(matrix)
    x, y = point
    p = [float(x), float(y), 1.0]
    q = [sum(matrix[i][j] * p[j] for j in range(3)) for i in range(3)]
    if abs(q[2]) < 1e-12:
        raise ValueError("Invalid homogeneous coordinate (w is zero).")
    return q[0] / q[2], q[1] / q[2]


def inverse_matrix(matrix):
    """Return the inverse of a nonsingular 3x3 matrix (Gauss-Jordan)."""
    _check_3x3(matrix)
    a = [list(map(float, row)) + identity()[i] for i, row in enumerate(matrix)]

    for col in range(3):
        pivot = max(range(col, 3), key=lambda r: abs(a[r][col]))
        if abs(a[pivot][col]) < 1e-12:
            raise ValueError("Matrix is singular and has no inverse.")
        a[col], a[pivot] = a[pivot], a[col]

        divisor = a[col][col]
        a[col] = [value / divisor for value in a[col]]

        for row in range(3):
            if row != col:
                factor = a[row][col]
                a[row] = [
                    a[row][j] - factor * a[col][j]
                    for j in range(6)
                ]

    return [row[3:] for row in a]


def inverse_composite(*matrices):
    """Invert a composite M1*M2*...*Mn as Mn^-1*...*M2^-1*M1^-1."""
    if not matrices:
        return identity()
    result = identity()
    for matrix in matrices:
        result = multiply(inverse_matrix(matrix), result)
    return result


def reflection_matrix_about_line(m, c):
    """Reflection matrix for the line y = m*x + c."""
    theta = math.degrees(math.atan(float(m)))
    reflect_x = [[1.0, 0.0, 0.0],
                 [0.0, -1.0, 0.0],
                 [0.0, 0.0, 1.0]]
    # T(0,c) * R(theta) * Ref_x * R(-theta) * T(0,-c)
    return multiply(
        translation(0, c),
        multiply(
            rotation(theta),
            multiply(
                reflect_x,
                multiply(rotation(-theta), translation(0, -c))
            )
        )
    )


def reflect_about_line(point, m, c):
    matrix = reflection_matrix_about_line(m, c)
    return apply_matrix(matrix, point), matrix


def reflection_about_two_points(point, p1, p2):
    """General helper: reflect a point about a line through p1 and p2."""
    x1, y1 = p1
    x2, y2 = p2
    dx, dy = x2 - x1, y2 - y1
    if abs(dx) < 1e-12:
        # Vertical line x = x1: reflect x and preserve y.
        matrix = multiply(
            translation(x1, 0),
            multiply(scaling(-1, 1), translation(-x1, 0))
        )
        return apply_matrix(matrix, point), matrix
    m = dy / dx
    c = y1 - m * x1
    return reflect_about_line(point, m, c)
