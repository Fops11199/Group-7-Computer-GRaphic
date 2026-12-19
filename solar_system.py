"""36-frame hierarchical Sun-planet-moon animation using manual rasterisation."""
from pathlib import Path
import shutil

from transformations import rotation, translation, multiply, apply_matrix
from raster import PixelCanvas

WIDTH, HEIGHT = 640, 480
FRAME_COUNT = 36
BACKGROUND = (7, 10, 25)
SUN = (255, 190, 45)
PLANET = (55, 145, 245)
MOON = (220, 225, 235)
ORBIT = (55, 65, 95)


def draw_filled_body(canvas, cx, cy, rx, ry, colour):
    """Draw a filled ellipse: scanline fill of an ellipse-shaped polygon
    approximated by sampled perimeter points, then midpoint ellipse outline.
    """
    vertices = []
    steps = max(36, 4 * max(rx, ry))
    import math
    for i in range(steps):
        angle = 2 * math.pi * i / steps
        vertices.append((cx + rx * math.cos(angle),
                         cy + ry * math.sin(angle)))
    canvas.fill_polygon(vertices, colour)
    canvas.draw_ellipse(cx, cy, rx, ry, colour)


def make_frame(frame_number):
    canvas = PixelCanvas(WIDTH, HEIGHT, BACKGROUND)
    cx, cy = WIDTH // 2, HEIGHT // 2

    # Sun is at the origin of the scene's mathematical coordinate system.
    canvas.draw_ellipse(cx, cy, 130, 130, ORBIT)

    # Planet hierarchy: Mplanet = R(alpha) * T(Rp, 0).
    alpha = frame_number * (360.0 / FRAME_COUNT)
    planet_matrix = multiply(rotation(alpha), translation(130, 0))
    px, py = apply_matrix(planet_matrix, (0, 0))
    px, py = round(cx + px), round(cy + py)

    # Moon's local orbit is drawn around the planet.
    canvas.draw_ellipse(px, py, 35, 35, ORBIT)

    # Moon hierarchy includes the planet's complete transformation.
    beta = frame_number * 30.0
    moon_matrix = multiply(
        planet_matrix,
        multiply(rotation(beta), translation(35, 0))
    )
    mx, my = apply_matrix(moon_matrix, (0, 0))
    mx, my = round(cx + mx), round(cy + my)

    # Filled elliptical bodies use our own polygon scanline fill and ellipse.
    draw_filled_body(canvas, cx, cy, 22, 22, SUN)
    draw_filled_body(canvas, px, py, 10, 10, PLANET)
    draw_filled_body(canvas, mx, my, 5, 5, MOON)
    return canvas


def generate_frames(frame_count=FRAME_COUNT, output_root="output"):
    if frame_count < 36:
        raise ValueError("The assignment requires at least 36 frames.")
    root = Path(output_root)
    ppm_dir, png_dir = root / "ppm", root / "png"
    ppm_dir.mkdir(parents=True, exist_ok=True)
    png_dir.mkdir(parents=True, exist_ok=True)

    for old in ppm_dir.glob("frame_*.ppm"):
        old.unlink()
    for old in png_dir.glob("frame_*.png"):
        old.unlink()

    for index in range(frame_count):
        canvas = make_frame(index)
        filename = f"frame_{index + 1:03d}"
        canvas.save_ppm(ppm_dir / f"{filename}.ppm")
        canvas.save_png(png_dir / f"{filename}.png")

    print(f"Generated {frame_count} PPM frames in {ppm_dir}")
    print(f"Generated {frame_count} PNG frames in {png_dir}")


if __name__ == "__main__":
    generate_frames()
