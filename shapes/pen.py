from PyQt6.QtGui import QPainterPath, QPen
from PyQt6.QtCore import Qt
from .shape import Shape

class PenShape(Shape):
    def __init__(self):
        super().__init__()
        self.path = QPainterPath()
        self.started = False

    def set_start(self, x, y):
        self.path.moveTo(x, y)
        self.started = True

    def set_end(self, x, y):
        if self.started:
            self.path.lineTo(x, y)

    def draw(self, painter):
        pen = QPen(self.pen_color, 2, Qt.PenStyle.SolidLine)
        pen.setCapStyle(Qt.PenCapStyle.RoundCap)
        pen.setJoinStyle(Qt.PenJoinStyle.RoundJoin)

        painter.setPen(pen)
        painter.setBrush(Qt.BrushStyle.NoBrush)

        painter.drawPath(self.path)