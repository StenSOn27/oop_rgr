from abc import ABC, abstractmethod
from PyQt6.QtGui import QColor

class Shape(ABC):
    def __init__(self):
        self.x1 = self.y1 = 0
        self.x2 = self.y2 = 0

        self.pen_color = QColor("black")
        self.brush_color = QColor("white")

    def set_start(self, x, y):
        self.x1 = int(x)
        self.y1 = int(y)

    def set_end(self, x, y):
        self.x2 = int(x)
        self.y2 = int(y)

    def set_colors(self, pen_color, brush_color):
        self.pen_color = pen_color
        self.brush_color = brush_color

    @abstractmethod
    def draw(self, painter, filled=True):
        pass
