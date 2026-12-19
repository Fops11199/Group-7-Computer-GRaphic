from PIL import Image


class Canvas:

    def __init__(self, width, height, background="white"):
        self.width = width
        self.height = height

        # Create a blank image
        self.image = Image.new(
            "RGB", (width, height), background
        )

        # Access individual pixels
        self.pixels = self.image.load()

    def set_pixel(self, x, y, colour):

        # Check canvas boundaries
        if 0 <= x < self.width and 0 <= y < self.height:

            # Convert mathematical y-coordinate to image y-coordinate
            image_y = self.height - 1 - y

            self.pixels[x, image_y] = colour

    def save(self, filename):
        self.image.save(filename)

    def display(self):
        self.image.show()
