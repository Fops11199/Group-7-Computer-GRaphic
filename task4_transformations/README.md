# Task 4: 2D Geometric Transformations

**Course:** COME5101 – Computer Graphics Systems  
**Task:** 2D Geometric Transformations  
**Implementation:**Valeuga  Kelsey

## 1. Introduction

This task implements two-dimensional geometric transformations using homogeneous 3 × 3 matrices.

The implementation supports translation, rotation, scaling, shearing, matrix multiplication, matrix inversion and reflection about a straight line.

It also demonstrates the practical application of transformations through a 36-frame solar system animation in which a planet revolves around the sun while a moon revolves around the planet.

## 2. Objectives

The objectives are to:

- Implement homogeneous transformation matrices.
- Apply geometric transformations to 2D points.
- Combine multiple transformations using matrix multiplication.
- Calculate inverse transformation matrices.
- Reflect points about a straight line represented by \(y = mx + c\).
- Apply hierarchical transformations in an animated solar system.
- Generate and save 36 animation frames and an animated GIF.

## 3. Project Structure

```text
task4_transformations/
│
├── code/
│   ├── matrix.py
│   ├── reflection.py
│   ├── ellipse_adapter.py
│   ├── ellipses.py
│   ├── canvas.py
│   └── solar_system.py
│
├── tests/
│   ├── test_matrix.py
│   └── test_reflection.py
│
├── outputs/
│   ├── frame_01.png
│   ├── frame_02.png
│   ├── ...
│   ├── frame_36.png
│   └── solar_system.gif
│
├── PSEUDOCODE.md
└── README.md
```

## 4. Implementation Details

### 4.1 Homogeneous Transformation Matrices

The `matrix.py` module implements:

- **Translation:** Moves an object by specified horizontal and vertical distances.
- **Rotation:** Rotates an object around the origin.
- **Scaling:** Changes the size of an object.
- **Shearing:** Slants an object along the X or Y axis.
- **Matrix multiplication:** Combines multiple transformations.
- **Matrix inverse:** Reverses an invertible transformation.
- **Apply transformation:** Applies a matrix to a 2D point.

A point is represented using homogeneous coordinates:

\[
P = \begin{bmatrix}x\\y\\1\end{bmatrix}
\]

### 4.2 Reflection

The `reflection.py` module implements reflection about a straight line:

\[
y = mx+c
\]

The algorithm uses translation, rotation and reflection across the X-axis to obtain the required reflection matrix.

It also supports reflecting individual points and verifying the result using the inverse matrix.

### 4.3 Solar System Animation

The `solar_system.py` module demonstrates hierarchical transformations.

The animation contains:

- A stationary sun at the centre.
- A planet moving along an elliptical orbit.
- A moon moving around the planet.
- 36 generated PNG frames.
- An animated GIF with continuous looping.

The animation uses transformation matrices to calculate the positions of the planet and moon for each frame.

## 5. Requirements

The implementation requires:

- Python 3
- Pillow
- NumPy (required by the reused Task 2 ellipse implementation's original environment only if that implementation is used; the adapted Task 4 ellipse code uses the Task 4 matrix adapter).

Install Pillow using:

```bash
python3 -m pip install Pillow
```

## 6. How to Run the Program

Run the matrix implementation:

```bash
cd task4_transformations/code
python3 matrix.py
```

Run the reflection implementation:

```bash
python3 reflection.py
```

Generate the solar system animation from the project root:

```bash
python3 task4_transformations/code/solar_system.py
```

The generated images and GIF are saved in:

```text
task4_transformations/outputs/
```

## 7. Running the Tests

From the project root, run:

```bash
python3 task4_transformations/tests/test_matrix.py
```

Then run:

```bash
python3 task4_transformations/tests/test_reflection.py
```

The tests verify transformation results, matrix multiplication, inverse operations, reflection behaviour and singular matrix handling.

## 8. Results

The implementation was tested successfully.

| Component | Result |
|---|---|
| Translation | PASS |
| Rotation | PASS |
| Scaling | PASS |
| Shearing | PASS |
| Matrix multiplication | PASS |
| Matrix inverse | PASS |
| Reflection | PASS |
| Reflection verification | PASS |
| Solar system animation | PASS |
| 36 PNG frames | Generated |
| Animated GIF | Generated |

## 9. Conclusion

Task 4 successfully demonstrates the application of homogeneous transformation matrices in two-dimensional computer graphics.

The implementation provides fundamental geometric transformations, reflection about a straight line and a practical animation demonstrating hierarchical transformations.

The successful tests and generated animation confirm that the implemented components operate as expected.

**End of Task 4 README.**
