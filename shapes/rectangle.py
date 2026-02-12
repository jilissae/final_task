from .shape import Shape


class Rectangle(Shape):
    def __init__(self, color, width, height):
        super().__init__(color)

        if width <= 0 or height <= 0:
            raise ValueError("Dimensions must be positive")
        self._width = width
        self._height = height

    def get_area(self):
        area = self._width * self._height
        return area

    def get_perimeter(self):
        perimeter = 2 * (self._width + self._height)
        return perimeter

    def __str__(self):
        return f"Rectangle ({self._color}) | {self._width} x {self._height}"


