import math
from .shape import Shape


class Circle(Shape):
    def __init__(self, color, radius):
        super().__init__(color)

        if radius <= 0:
            raise ValueError("Radius must be positive")
        self._radius = radius

    def get_area(self):
        area = math.pi * self._radius ** 2
        return area

    def get_perimeter(self):
        perimeter = 2 * math.pi * self._radius
        return perimeter

    def __str__(self):
        return f"Circle ({self._color}) | R: {self._radius}"


