"""Small manual pixel canvas, midpoint ellipse and scanline polygon filling.

No high-level drawing functions are used. Coordinates use y-up convention.
"""
from pathlib import Path
import struct
import zlib


class PixelCanvas:
    def __init__(self, width, height, background=(0, 0, 0)):
        if width <= 0 or height <= 0:
            raise ValueError("Canvas dimensions must be positive.")
        self.width = width
        self.height = height
        self.pixels = [background] * (width * height)

    def set_pixel(self, x, y, colour):
        x, y = int(x), int(y)
        if 0 <= x < self.width and 0 <= y < self.height:
            # Convert y-up mathematical coordinates to top-down image rows.
            row = self.height - 1 - y
            self.pixels[row * self.width + x] = tuple(colour)

    def get_pixel(self, x, y):
        if not (0 <= x < self.width and 0 <= y < self.height):
            return None
        row = self.height - 1 - y
        return self.pixels[row * self.width + x]

    def draw_ellipse(self, xc, yc, rx, ry, colour):
        """Midpoint ellipse outline algorithm with four-way symmetry."""
        rx, ry = int(abs(rx)), int(abs(ry))
        if rx == 0 and ry == 0:
            self.set_pixel(xc, yc, colour)
            return
        if rx == 0:
            for y in range(yc - ry, yc + ry + 1):
                self.set_pixel(xc, y, colour)
            return
        if ry == 0:
            for x in range(xc - rx, xc + rx + 1):
                self.set_pixel(x, yc, colour)
            return

        x, y = 0, ry
        rx2, ry2 = rx * rx, ry * ry
        dx, dy = 2 * ry2 * x, 2 * rx2 * y
        p1 = ry2 - rx2 * ry + 0.25 * rx2

        def plot_four(px, py):
            self.set_pixel(xc + px, yc + py, colour)
            self.set_pixel(xc - px, yc + py, colour)
            self.set_pixel(xc + px, yc - py, colour)
            self.set_pixel(xc - px, yc - py, colour)

        while dx < dy:
            plot_four(x, y)
            x += 1
            dx += 2 * ry2
            if p1 < 0:
                p1 += dx + ry2
            else:
                y -= 1
                dy -= 2 * rx2
                p1 += dx - dy + ry2

        p2 = (ry2 * (x + 0.5) ** 2 +
              rx2 * (y - 1) ** 2 - rx2 * ry2)
        while y >= 0:
            plot_four(x, y)
            y -= 1
            dy -= 2 * rx2
            if p2 > 0:
                p2 += rx2 - dy
            else:
                x += 1
                dx += 2 * ry2
                p2 += dx - dy + rx2

    def fill_polygon(self, vertices, colour):
        """Solid scanline polygon fill using intersections at scanline centres.

        Horizontal edges are ignored. The half-open edge rule avoids counting
        shared vertices twice.
        """
        if len(vertices) < 3:
            return
        min_y = max(0, int(min(y for _, y in vertices)))
        max_y = min(self.height - 1, int(max(y for _, y in vertices)))
        n = len(vertices)

        for y in range(min_y, max_y + 1):
            scan_y = y + 0.5
            intersections = []
            for i in range(n):
                x1, y1 = vertices[i]
                x2, y2 = vertices[(i + 1) % n]
                if y1 == y2:
                    continue
                if (min(y1, y2) <= scan_y < max(y1, y2)):
                    x = x1 + (scan_y - y1) * (x2 - x1) / (y2 - y1)
                    intersections.append(x)
            intersections.sort()
            for i in range(0, len(intersections) - 1, 2):
                left, right = intersections[i], intersections[i + 1]
                start = max(0, int(left + 0.5))
                end = min(self.width - 1, int(right - 0.5))
                for x in range(start, end + 1):
                    self.set_pixel(x, y, colour)

    def save_ppm(self, path):
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="ascii") as f:
            f.write(f"P3\n{self.width} {self.height}\n255\n")
            for row in range(self.height):
                pixels = self.pixels[row * self.width:(row + 1) * self.width]
                f.write(" ".join(f"{r} {g} {b}" for r, g, b in pixels))
                f.write("\n")

    def save_png(self, path):
        """Write PNG directly from the RGB pixel buffer using stdlib only."""
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        raw = bytearray()
        for row in range(self.height):
            raw.append(0)  # PNG filter: None
            for r, g, b in self.pixels[row * self.width:(row + 1) * self.width]:
                raw.extend((r, g, b))

        def chunk(tag, data):
            return (struct.pack(">I", len(data)) + tag + data +
                    struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff))

        png = (
            b"\x89PNG\r\n\x1a\n" +
            chunk(b"IHDR", struct.pack(">2I5B", self.width, self.height, 8, 2, 0, 0, 0)) +
            chunk(b"IDAT", zlib.compress(bytes(raw))) +
            chunk(b"IEND", b"")
        )
        path.write_bytes(png)
