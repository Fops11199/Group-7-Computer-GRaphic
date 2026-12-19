import unittest
from raster import PixelCanvas
from solar_system import make_frame, generate_frames
from pathlib import Path
import tempfile


class RasterTests(unittest.TestCase):
    def test_set_pixel_uses_y_up(self):
        canvas = PixelCanvas(5, 5)
        canvas.set_pixel(1, 0, (255, 0, 0))
        self.assertEqual(canvas.get_pixel(1, 0), (255, 0, 0))

    def test_midpoint_ellipse_plots_extremes(self):
        canvas = PixelCanvas(21, 21)
        canvas.draw_ellipse(10, 10, 5, 3, (255, 255, 255))
        self.assertEqual(canvas.get_pixel(15, 10), (255, 255, 255))
        self.assertEqual(canvas.get_pixel(5, 10), (255, 255, 255))
        self.assertEqual(canvas.get_pixel(10, 13), (255, 255, 255))

    def test_scanline_fill(self):
        canvas = PixelCanvas(10, 10)
        canvas.fill_polygon([(2, 2), (7, 2), (7, 7), (2, 7)], (10, 20, 30))
        self.assertEqual(canvas.get_pixel(4, 4), (10, 20, 30))

    def test_frame_generation(self):
        frame = make_frame(0)
        self.assertEqual(frame.width, 640)
        self.assertEqual(frame.height, 480)

    def test_minimum_frame_count_enforced(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                generate_frames(10, tmp)


if __name__ == "__main__":
    unittest.main(verbosity=2)
