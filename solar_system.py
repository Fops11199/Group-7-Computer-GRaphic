"""36-frame hierarchical Sun-planet-moon animation using manual rasterisation."""
from pathlib import Path
import math

from transformations import rotation, translation, multiply, apply_matrix
from raster import PixelCanvas

WIDTH, HEIGHT = 640, 480
FRAME_COUNT = 36
BACKGROUND = (255, 255, 255)
SUN = (255, 174, 55)
PLANET = (75, 145, 225)
MOON = (188, 190, 195)
ORBIT = (55, 65, 95)


def draw_shaded_body(canvas, cx, cy, radius, base_colour, body_type):
    """Plot a filled sphere with smooth light shading and no surface patterns."""
    light_x, light_y, light_z = -0.52, 0.58, 0.63
    light_length = math.sqrt(light_x ** 2 + light_y ** 2 + light_z ** 2)
    light_x, light_y, light_z = (
        light_x / light_length, light_y / light_length, light_z / light_length
    )

    for dy in range(-radius, radius + 1):
        for dx in range(-radius, radius + 1):
            nx, ny = dx / radius, dy / radius
            distance_squared = nx * nx + ny * ny
            if distance_squared > 1.0:
                continue

            nz = math.sqrt(1.0 - distance_squared)
            diffuse = max(0.0, nx * light_x + ny * light_y + nz * light_z)
            shade = 0.22 + 0.78 * diffuse

            if body_type == "sun":
                # A smooth warm gradient gives the Sun a softly glowing center.
                shade = 0.72 + 0.28 * diffuse
                core = max(0.0, 1.0 - distance_squared) * 0.20
                colour = (255, min(255, round(base_colour[1] + 65 * core)),
                          min(255, round(base_colour[2] + 85 * core)))
            elif body_type == "planet":
                shade *= 0.72 + 0.28 * nz
                colour = base_colour
            else:
                shade *= 0.70 + 0.30 * nz
                colour = base_colour

            rgb = tuple(
                max(0, min(255, round(channel * shade)))
                for channel in colour
            )
            canvas.set_pixel(cx + dx, cy + dy, rgb)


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

    # Filled spheres use smooth solid-colour lighting plotted pixel by pixel.
    draw_shaded_body(canvas, cx, cy, 24, SUN, "sun")
    draw_shaded_body(canvas, px, py, 13, PLANET, "planet")
    draw_shaded_body(canvas, mx, my, 8, MOON, "moon")
    return canvas


def generate_frames(frame_count=FRAME_COUNT, output_root="output"):
    if frame_count < 36:
        raise ValueError("The assignment requires at least 36 frames.")
    root = Path(output_root)
    png_dir = root / "png"
    png_dir.mkdir(parents=True, exist_ok=True)

    for old in png_dir.glob("frame_*.png"):
        old.unlink()

    for index in range(frame_count):
        canvas = make_frame(index)
        filename = f"frame_{index + 1:03d}"
        canvas.save_png(png_dir / f"{filename}.png")

    print(f"Generated {frame_count} PNG frames in {png_dir}")


if __name__ == "__main__":
    generate_frames()
