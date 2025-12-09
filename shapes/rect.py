from PyQt6.QtGui import QBrush, QPen
from PyQt6.QtCore import Qt
from .shape import Shape

class RectShape(Shape):
    def draw(self, painter, filled=True):
        painter.setPen(QPen(self.pen_color, 2, Qt.PenStyle.SolidLine))
        painter.setBrush(QBrush(self.brush_color))

        x = min(self.x1, self.x2)
        y = min(self.y1, self.y2)
        w = abs(self.x2 - self.x1)
        h = abs(self.y2 - self.y1)

        painter.drawRect(x, y, w, h)
