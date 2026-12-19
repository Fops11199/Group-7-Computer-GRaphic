# Task 4: 2D Transformations and Solar-System Animation

**Course:** COME5101 – Computer Graphics Systems  
**Language:** Python 3  
**Team members:** Fopah Princely and Lawrence
**Dependencies:** Python standard library only

## 1. About This Project

This project demonstrates how 2D shapes can be moved and drawn using computer graphics algorithms. It implements homogeneous transformation matrices, reflects points across lines, and creates a 36-frame Sun–planet–moon animation.

The main algorithms are implemented in Python. Pixels are plotted manually; drawing libraries do not perform the graphics operations.

## 2. What the Program Demonstrates

| Part | Purpose |
| --- | --- |
| Transformations | Translate, rotate, scale, shear, and reflect points with 3×3 matrices. |
| Raster canvas | Plot pixels, draw ellipse outlines, and fill polygons. |
| Reflection demo | Reflect `(4, 1)` across `y = x + 1`; the result is `(0, 5)`. |
| Solar-system animation | Move a planet around the Sun and a moon around the planet. |
| Image output | Save each frame as PNG. |

## 3. Project Files

| File or folder | Purpose |
| --- | --- |
| `transformations.py` | Matrix operations and point transformations. |
| `raster.py` | Pixel canvas, midpoint ellipse drawing, polygon filling, and image saving. |
| `solar_system.py` | Builds and saves the hierarchical animation. |
| `reflection_demo.py` | Runs the required reflection example. |
| `test_transformations.py` | Tests matrix and reflection behavior. |
| `test_raster.py` | Tests raster drawing and animation behavior. |
| `output/png/` | Generated PNG animation frames. |
| `animations/` | Animated GIF and MP4 playback files. |
| `PSEUDOCODE.md` | Pseudocode for the implemented algorithms. |
| `COME5101_Task4_Documentation_WhiteBG.docx` | Detailed Task 4 documentation. |
| `Task4_Report_Section_WhiteBG.docx` | Two-page Task 4 section for the group report. |

## 4. How the Animation Works

Points use homogeneous column coordinates, `[x, y, 1]`. In a product `A × B`, matrix `B` acts first.

The planet position uses `Mplanet = R(α) × T(Rp, 0)`. The moon uses `Mmoon = Mplanet × R(β) × T(Rm, 0)`. Including the planet matrix makes the moon orbit the planet as both travel around the Sun.

The animation uses a white canvas. The mathematical y-axis is positive-up and coordinates are converted when plotting into image rows. The Sun, planet, and moon use smooth solid-colour shading calculated per pixel, without surface patterns.

## 5. Run the Project

From the project folder in Windows or Git Bash, run the tests:

```bash
py -m unittest -v
```

Run the reflection example:

```bash
py reflection_demo.py
```

Generate the animation frames:

```bash
py solar_system.py
```

The animation creates 36 PNG frames by default under `output/png/`. View the animation from `animations/solar_system.gif` or `animations/solar_system.mp4`.

## 6. Test Results

Run the complete suite with:

```bash
py -m unittest -v
```

All 16 tests passed on Python 3.14.0.

| Test | Result |
| --- | --- |
| `test_frame_generation` | PASS |
| `test_midpoint_ellipse_plots_extremes` | PASS |
| `test_minimum_frame_count_enforced` | PASS |
| `test_scanline_fill` | PASS |
| `test_set_pixel_uses_y_up` | PASS |
| `test_composite_order` | PASS |
| `test_inverse_composite_reverse_order` | PASS |
| `test_inverse_translation` | PASS |
| `test_point_on_reflection_line` | PASS |
| `test_reflection_round_trip` | PASS |
| `test_required_reflection_point` | PASS |
| `test_rotation` | PASS |
| `test_scaling` | PASS |
| `test_shear` | PASS |
| `test_singular_matrix_rejected` | PASS |
| `test_translation` | PASS |



