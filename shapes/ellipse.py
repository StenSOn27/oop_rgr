from PyQt6.QtGui import QBrush, QPen
from PyQt6.QtCore import Qt
from .shape import Shape

class EllipseShape(Shape):
    def draw(self, painter, filled=True):
        painter.setPen(QPen(self.pen_color, 2, Qt.PenStyle.SolidLine))
        painter.setBrush(QBrush(self.brush_color))
        
        cx, cy = self.x1, self.y1
        ex, ey = self.x2, self.y2
        rx = abs(ex - cx)
        ry = abs(ey - cy)
        
        painter.drawEllipse(cx - rx, cy - ry, rx * 2, ry * 2)
