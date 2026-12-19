# Task 4: Pseudocode – 2D Geometric Transformations

**Course:** COME5101 – Computer Graphics Systems  
**Task:** 2D Geometric Transformations  
**Implementation:** Valeuga kelsey
**Team members:** NFORTABU LAWRENCE JUDE SUH and FOPAH PRINCELY TEKWA.

---

## Part A: Homogeneous Transformation Matrices (`matrix.py`)

### A1. Translation

**Objective:** Move a point from one position to another using horizontal and vertical displacement.

```text
ALGORITHM Translation(tx, ty)
    RETURN [
        [1, 0, tx],
        [0, 1, ty],
        [0, 0, 1]
    ]
END ALGORITHM
```

### A2. Rotation

**Objective:** Rotate a point around the origin by a specified angle.

```text
ALGORITHM Rotation(angle)
    radians ← angle × π / 180

    cosA ← COS(radians)
    sinA ← SIN(radians)

    RETURN [
        [cosA, -sinA, 0],
        [sinA,  cosA, 0],
        [0,     0,    1]
    ]
END ALGORITHM
```

### A3. Scaling

**Objective:** Increase or decrease the size of an object along the X and Y axes.

```text
ALGORITHM Scaling(sx, sy)
    RETURN [
        [sx, 0,  0],
        [0,  sy, 0],
        [0,  0,  1]
    ]
END ALGORITHM
```

### A4. Shearing

**Objective:** Slant an object horizontally or vertically.

```text
ALGORITHM Shearing(shx, shy)
    RETURN [
        [1,   shx, 0],
        [shy, 1,   0],
        [0,   0,   1]
    ]
END ALGORITHM
```

### A5. Matrix Multiplication

**Objective:** Combine two transformation matrices into one composite transformation.

```text
ALGORITHM Multiply(A, B)
    CREATE a 3 × 3 result matrix filled with zeros

    FOR i ← 0 TO 2
        FOR j ← 0 TO 2
            FOR k ← 0 TO 2
                result[i][j] ← result[i][j] + A[i][k] × B[k][j]
            END FOR
        END FOR
    END FOR

    RETURN result
END ALGORITHM
```

### A6. Apply Transformation to a Point

**Objective:** Transform a two-dimensional point using a homogeneous transformation matrix.

```text
ALGORITHM ApplyTransform(matrix, point)
    x, y ← point

    homogeneous_point ← [x, y, 1]

    FOR each row i in matrix
        result[i] ← DOT_PRODUCT(matrix[i], homogeneous_point)
    END FOR

    RETURN (result[0], result[1])
END ALGORITHM
```

### A7. Matrix Inverse

**Objective:** Calculate the inverse of a 3 × 3 matrix so that a transformation can be reversed.

```text
ALGORITHM Inverse(matrix)
    Calculate determinant of matrix

    IF ABS(determinant) < 0.000000000001 THEN
        RAISE ValueError "Matrix is singular and cannot be inverted"
    END IF

    Calculate the cofactor matrix

    Calculate the adjugate by transposing the cofactor matrix

    FOR each element in adjugate
        Divide element by determinant
    END FOR

    RETURN inverse matrix
END ALGORITHM
```

---

## Part B: Reflection About a Straight Line (`reflection.py`)

### B1. Reflection Matrix

**Objective:** Reflect a point about a straight line represented by:

\[
y = mx + c
\]

The reflection is performed by translating and rotating the line until it coincides with the X-axis, reflecting across the X-axis, and then reversing the transformations.

```text
ALGORITHM ReflectAboutLine(m, c)

    angle ← ARCTAN(m) converted to degrees

    Define reflection across X-axis:

        RefX ← [
            [1,  0, 0],
            [0, -1, 0],
            [0,  0, 1]
        ]

    move_to_origin ← Translation(0, -c)

    rotate_to_axis ← Rotation(-angle)

    rotate_back ← Rotation(angle)

    move_back ← Translation(0, c)

    reflection_matrix ←
        move_back × rotate_back × RefX
        × rotate_to_axis × move_to_origin

    RETURN reflection_matrix

END ALGORITHM
```

### B2. Reflect a Point

```text
ALGORITHM ReflectPoint(point, m, c)

    matrix ← ReflectAboutLine(m, c)

    reflected_point ← ApplyTransform(matrix, point)

    RETURN reflected_point

END ALGORITHM
```

### B3. Verify Reflection Using the Inverse

```text
ALGORITHM VerifyReflection(point, m, c)

    matrix ← ReflectAboutLine(m, c)

    reflected ← ApplyTransform(matrix, point)

    inverse_matrix ← Inverse(matrix)

    recovered ← ApplyTransform(inverse_matrix, reflected)

    RETURN recovered

END ALGORITHM
```

---

## Part C: Solar System Animation (`solar_system.py`)

### C1. Calculate Planet Position

**Objective:** Calculate the planet's position as it moves around the sun along an elliptical orbit.

```text
ALGORITHM GetPlanetPosition(angle)

    orbit_transform ←
        Translation(center_x, center_y)
        × Scaling(planet_orbit_x, planet_orbit_y)
        × Rotation(angle)

    planet_position ← ApplyTransform(orbit_transform, (1, 0))

    RETURN planet_position

END ALGORITHM
```

### C2. Calculate Moon Position

**Objective:** Calculate the moon's position relative to the planet.

```text
ALGORITHM GetMoonPosition(planet_x, planet_y, angle)

    moon_transform ←
        Translation(planet_x, planet_y)
        × Rotation(angle)
        × Translation(moon_orbit_radius, 0)

    moon_position ← ApplyTransform(moon_transform, (0, 0))

    RETURN moon_position

END ALGORITHM
```

### C3. Draw One Solar System Frame

```text
ALGORITHM DrawSolarSystem(frame_number)

    CREATE a 600 × 600 canvas with white background

    Draw the planet's elliptical orbit

    planet_angle ← frame_number × 10

    planet_x, planet_y ← GetPlanetPosition(planet_angle)

    moon_angle ← frame_number × 20

    moon_x, moon_y ←
        GetMoonPosition(planet_x, planet_y, moon_angle)

    Draw the moon's circular orbit around the planet

    Draw the sun at the centre of the canvas

    Draw the planet at (planet_x, planet_y)

    Draw the moon at (moon_x, moon_y)

    RETURN canvas

END ALGORITHM
```

### C4. Generate the 36-Frame Animation

```text
ALGORITHM GenerateAnimation()

    total_frames ← 36

    CREATE output directory if it does not exist

    CREATE empty list frame_paths

    FOR frame_number ← 0 TO total_frames - 1

        canvas ← DrawSolarSystem(frame_number)

        filename ← "frame_" + (frame_number + 1) formatted to 2 digits + ".png"

        SAVE canvas as filename

        ADD filename to frame_paths

    END FOR

    LOAD all saved PNG frames

    CREATE animated GIF using the loaded frames

    SET frame duration to 120 milliseconds

    SET animation loop to continuous

    SAVE GIF as "solar_system.gif"

END ALGORITHM
```

---

## Part D: Testing and Verification

### D1. Matrix Testing

The following operations were tested:

1. Translation of a point.
2. Rotation of a point by 90 degrees.
3. Scaling along both axes.
4. Horizontal and vertical shearing.
5. Matrix multiplication.
6. Applying an inverse transformation.
7. Handling singular matrices.

### D2. Reflection Testing

The following cases were tested:

1. Reflection about the line \(y=x+1\).
2. Reflection about the X-axis.
3. Reflection about the line \(y=x\).
4. A point already on the reflection line remains unchanged.
5. Applying the inverse reflection recovers the original point.

### D3. Animation Testing

The solar system animation was verified by checking:

1. The sun remains at the centre.
2. The planet moves along an elliptical orbit.
3. The moon moves around the planet.
4. All 36 PNG frames are generated.
5. The animated GIF is created successfully.
6. The animation displays correctly.

**Test result:** All implemented matrix and reflection tests passed, and the solar system animation was generated and visually verified.

---

## Signs and Symbols Used

| Symbol | Meaning |
|---|---|
| \(tx, ty\) | Horizontal and vertical translation |
| \(sx, sy\) | Horizontal and vertical scaling factors |
| \(shx, shy\) | Horizontal and vertical shear factors |
| \(m\) | Slope of the reflection line |
| \(c\) | Y-intercept of the reflection line |
| \(\theta\) | Rotation angle |
| \(A, B\) | Transformation matrices |
| \(\pi\) | Mathematical constant pi |
| \(T\) | Translation matrix |
| \(R\) | Rotation matrix |
| \(RefX\) | Reflection across the X-axis |
| \(×\) | Matrix multiplication |

**End of Task 4 Pseudocode**
