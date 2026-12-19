
from pathlib import Path
from PIL import Image

from canvas import Canvas
from ellipses import draw_ellipse, draw_circle
from matrix import translation, rotation, scaling, multiply, apply_transform


# Animation settings
WIDTH = 600
HEIGHT = 600
TOTAL_FRAMES = 36

CENTER_X = WIDTH // 2
CENTER_Y = HEIGHT // 2

PLANET_ORBIT_X = 190
PLANET_ORBIT_Y = 125
MOON_ORBIT_RADIUS = 32

OUTPUT_DIR = Path(__file__).resolve().parents[1] / "outputs"


def get_planet_position(angle):
    """Calculate planet position on an elliptical orbit."""

    transform = multiply(
        translation(CENTER_X, CENTER_Y),
        multiply(
            scaling(PLANET_ORBIT_X, PLANET_ORBIT_Y),
            rotation(angle)
        )
    )

    return apply_transform(transform, (1, 0))


def get_moon_position(planet_x, planet_y, angle):
    """Calculate moon position relative to the planet."""

    transform = multiply(
        translation(planet_x, planet_y),
        multiply(
            rotation(angle),
            translation(MOON_ORBIT_RADIUS, 0)
        )
    )

    return apply_transform(transform, (0, 0))


def draw_solar_system(frame_number):
    """Draw one frame of the solar system animation."""

    canvas = Canvas(WIDTH, HEIGHT, background="white")

    # Draw the planet's elliptical orbit
    draw_ellipse(
        canvas,
        CENTER_X,
        CENTER_Y,
        PLANET_ORBIT_X,
        PLANET_ORBIT_Y,
        colour=(190, 190, 190)
    )

    # Calculate planet movement: 10 degrees per frame
    planet_angle = frame_number * 10
    planet_x, planet_y = get_planet_position(planet_angle)

    # Calculate moon movement: 20 degrees per frame
    moon_angle = frame_number * 20
    moon_x, moon_y = get_moon_position(
        planet_x,
        planet_y,
        moon_angle
    )

    # Draw the moon's orbit around the planet
    draw_circle(
        canvas,
        round(planet_x),
        round(planet_y),
        MOON_ORBIT_RADIUS,
        colour=(215, 215, 215)
    )

    # Draw the sun
    draw_circle(
        canvas,
        CENTER_X,
        CENTER_Y,
        32,
        colour=(255, 180, 0),
        filled=True
    )

    # Draw the planet
    draw_circle(
        canvas,
        round(planet_x),
        round(planet_y),
        15,
        colour=(35, 110, 220),
        filled=True
    )

    # Draw the moon
    draw_circle(
        canvas,
        round(moon_x),
        round(moon_y),
        6,
        colour=(110, 110, 110),
        filled=True
    )

    return canvas


def generate_animation():
    """Generate 36 PNG frames and combine them into a GIF."""

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    frame_paths = []

    for frame_number in range(TOTAL_FRAMES):
        canvas = draw_solar_system(frame_number)

        filename = OUTPUT_DIR / f"frame_{frame_number + 1:02d}.png"
        canvas.save(str(filename))

        frame_paths.append(filename)

        print(f"Generated frame {frame_number + 1}/{TOTAL_FRAMES}")

    # Load all generated frames
    images = [Image.open(path).copy() for path in frame_paths]

    # Create animated GIF
    gif_path = OUTPUT_DIR / "solar_system.gif"

    images[0].save(
        gif_path,
        save_all=True,
        append_images=images[1:],
        duration=120,
        loop=0
    )

    print("\nAnimation completed successfully!")
    print(f"Frames saved in: {OUTPUT_DIR}")
    print(f"GIF saved as: {gif_path}")


if __name__ == "__main__":
    generate_animation()
