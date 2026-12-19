
import math

from matrix import (
    translation,
    rotation,
    multiply,
    apply_transform,
    inverse
)


def reflect_about_line(m, c):
    """
    Create a reflection matrix across the line y = mx + c.
    """

    # Find the angle of the line
    angle = math.degrees(math.atan(m))

    # Reflection across the X-axis
    reflect_x = [
        [1, 0, 0],
        [0, -1, 0],
        [0, 0, 1]
    ]

    # Move the line to pass through the origin
    move_to_origin = translation(0, -c)

    # Rotate the line onto the X-axis
    rotate_to_axis = rotation(-angle)

    # Rotate the reflected object back
    rotate_back = rotation(angle)

    # Move the line back to its original position
    move_back = translation(0, c)

    # Combine transformations
    result = multiply(
        move_back,
        multiply(
            rotate_back,
            multiply(
                reflect_x,
                multiply(rotate_to_axis, move_to_origin)
            )
        )
    )

    return result


def reflect_point(point, m, c):
    """Reflect a point across y = mx + c."""

    matrix = reflect_about_line(m, c)

    return apply_transform(matrix, point)


if __name__ == "__main__":
    point = (4, 1)

    reflected = reflect_point(point, 1, 1)

    print("Original point:", point)
    print("Reflected point:", reflected)

    recovered = apply_transform(
        inverse(reflect_about_line(1, 1)),
        reflected
    )

    print("Recovered point:", recovered)
