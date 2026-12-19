# Task 4 Pseudocode: 2D Transformations

**Course:** COME5101 – Computer Graphics Systems  
**Language:** Python 3

This document describes the algorithms in `transformations.py`, `raster.py`, and `solar_system.py`. Points use homogeneous column coordinates `[x, y, 1]`; therefore, in `A × B`, `B` is applied first. Mathematical y-coordinates increase upwards.

## 1. Transformation Matrices

### Basic matrices

```text
ALGORITHM Translation(tx, ty)
    RETURN [[1, 0, tx], [0, 1, ty], [0, 0, 1]]
END

ALGORITHM Rotation(angle_degrees)
    angle ← convert angle_degrees to radians
    c ← COS(angle)
    s ← SIN(angle)
    RETURN [[c, -s, 0], [s, c, 0], [0, 0, 1]]
END

ALGORITHM Scaling(sx, sy)
    RETURN [[sx, 0, 0], [0, sy, 0], [0, 0, 1]]
END

ALGORITHM Shear(shx, shy)
    RETURN [[1, shx, 0], [shy, 1, 0], [0, 0, 1]]
END
```

### Multiply matrices

```text
ALGORITHM Multiply(A, B)
    Check that A and B are 3 × 3 matrices
    CREATE a 3 × 3 result filled with zeros
    FOR each row i
        FOR each column j
            FOR each index k
                result[i][j] ← result[i][j] + A[i][k] × B[k][j]
    RETURN result
END
```

### Transform a point

```text
ALGORITHM ApplyMatrix(matrix, (x, y))
    Check that matrix is 3 × 3
    point ← [x, y, 1]
    result ← matrix × point
    IF ABS(result[2]) is less than 0.000000000001
        REPORT invalid homogeneous coordinate
    RETURN (result[0] / result[2], result[1] / result[2])
END
```

### Invert a matrix

```text
ALGORITHM InverseMatrix(matrix)
    Check that matrix is 3 × 3
    augmented ← [matrix | identity matrix]
    FOR each column from 0 through 2
        Select the remaining row with the largest absolute pivot
        IF pivot is near zero
            REPORT that matrix is singular
        Swap pivot row into the current row
        Divide current row by its pivot
        FOR every other row
            Subtract a multiple of the current row to make this column zero
    RETURN the right half of augmented
END
```

### Invert a composite

```text
ALGORITHM InverseComposite(M1, M2, ..., Mn)
    IF no matrices were provided
        RETURN identity matrix
    result ← identity matrix
    FOR each matrix M in the provided order
        result ← InverseMatrix(M) × result
    RETURN result
END
```

This produces `Mn⁻¹ × ... × M2⁻¹ × M1⁻¹`, reversing the original transformation order.

## 2. Reflection

### Reflect about `y = mx + c`

```text
ALGORITHM ReflectionMatrixAboutLine(m, c)
    theta ← ARCTAN(m), converted to degrees
    move line down by c
    rotate line by -theta to align it with the x-axis
    reflect across the x-axis
    rotate back by theta
    move line up by c
    COMBINE these transforms in reverse application order
    RETURN composite matrix
END
```

### Reflect about a line through two points

```text
ALGORITHM ReflectionAboutTwoPoints(point, p1, p2)
    dx ← p2.x - p1.x
    dy ← p2.y - p1.y
    IF dx is near zero
        Build reflection matrix across vertical line x = p1.x
    ELSE
        slope ← dy / dx
        intercept ← p1.y - slope × p1.x
        Build reflection matrix for y = slope × x + intercept
    Apply matrix to point
    RETURN reflected point and matrix
END
```

## 3. Pixel Canvas and Raster Algorithms

### Plot a pixel

```text
ALGORITHM SetPixel(x, y, colour)
    Convert x and y to integers
    IF pixel is inside canvas bounds
        image_row ← canvas_height - 1 - y
        Store colour at image_row and x
END
```

### Draw an ellipse outline

```text
ALGORITHM DrawEllipse(center, rx, ry, colour)
    Handle a point or vertical/horizontal line when a radius is zero
    Set (x, y) ← (0, ry)
    Calculate squared radii and first decision parameter
    WHILE in the first midpoint region
        Plot (x, y) and its three symmetric points
        Increase x
        Use decision parameter to decide whether to decrease y
    Calculate the second decision parameter
    WHILE y is non-negative
        Plot (x, y) and its three symmetric points
        Decrease y
        Use decision parameter to decide whether to increase x
END
```

### Fill a polygon using scanlines

```text
ALGORITHM FillPolygon(vertices, colour)
    IF fewer than three vertices
        RETURN
    FOR each scanline within polygon y-bounds
        Use the scanline centre as its y-coordinate
        Find intersections with non-horizontal edges
        Use a half-open edge rule so shared vertices are counted once
        Sort intersections from left to right
        FOR each pair of intersections
            Fill pixels between the left and right intersection
END
```

### Save PNG

```text
ALGORITHM SavePNG(pixel_buffer)
    FOR each image row from top to bottom
        Add the PNG no-filter byte
        Append the row's RGB pixel bytes
    Compress all image data
    Write PNG signature, image header, compressed data, and end chunks
    Include each chunk's length and CRC value
END
```

## 4. Solar-System Animation

### Position the planet and moon

```text
ALGORITHM MakeFrame(frame_number)
    CREATE canvas using configured width, height, and background
    Draw the planet's orbital ellipse

    alpha ← frame_number × (360 / 36)
    planet_matrix ← Rotation(alpha) × Translation(planet_orbit_radius, 0)
    planet_position ← ApplyMatrix(planet_matrix, origin)

    Draw moon's orbital ellipse around the planet
    beta ← frame_number × 30 degrees
    moon_matrix ← planet_matrix × Rotation(beta)
                    × Translation(moon_orbit_radius, 0)
    moon_position ← ApplyMatrix(moon_matrix, origin)

    Fill and outline the Sun, planet, and moon
    RETURN canvas
END
```

The Sun, planet, and moon are filled by plotting pixels inside a circular boundary. Each pixel is shaded from the hemisphere surface normal and a fixed light direction. The colors vary smoothly across each sphere; no surface patterns are added.

### Generate frames

```text
ALGORITHM GenerateFrames(frame_count, output_root)
    IF frame_count is less than 36
        REPORT that at least 36 frames are required
    Create the output/png directory
    Remove old generated frame files from those directories
    FOR each frame index from 0 to frame_count - 1
        canvas ← MakeFrame(index)
        Save a numbered PNG file
    REPORT the number and locations of generated frames
END
```

## 5. Demonstration and Tests

`reflection_demo.py` reflects point `(4, 1)` across `y = x + 1`, prints the result and composite matrix, then reflects the result again to demonstrate recovery of the original point.

Run the automated tests with:

```bash
py -m unittest -v
```

The suite covers transformations, matrix inversion, reflection, pixel coordinates, ellipse and polygon drawing, and minimum animation frame count.
