from PyQt6.QtWidgets import QLabel
from PyQt6.QtGui import QImage, QPixmap, QPainter, QColor
from PyQt6.QtCore import Qt, QPoint
from shape_factory import ShapeFactory

class Canvas(QLabel):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.image = QImage(800, 600, QImage.Format.Format_RGB888)
        self.image.fill(Qt.GlobalColor.white)
        self.setPixmap(QPixmap.fromImage(self.image))
        
        self.brush_color = QColor("black")
        self.fill_color = QColor("white")
        self.brush_size = 3
        self.current_tool = 'pen'
        
        self.is_drawing = False
        self.temp_image = None
        self.current_shape_obj = None

    def new_image(self, width, height):
        self.image = QImage(width, height, QImage.Format.Format_RGB888)
        self.image.fill(Qt.GlobalColor.white)
        self.setPixmap(QPixmap.fromImage(self.image))
        self.resize(width, height)

    def open_image(self, file_path):
        loaded_image = QImage()
        if loaded_image.load(file_path):
            self.image = loaded_image.convertToFormat(QImage.Format.Format_RGB888)
            self.setPixmap(QPixmap.fromImage(self.image))
            self.resize(self.image.width(), self.image.height())
            return True
        return False

    def save_image(self, file_path, file_format):
        return self.image.save(file_path, file_format)

    def set_tool(self, tool_name):
        self.current_tool = tool_name

    def set_color(self, color):
        self.brush_color = color

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.is_drawing = True
            self.temp_image = self.image.copy()
            
            self.current_shape_obj = ShapeFactory.create_shape(self.current_tool)
            
            if self.current_shape_obj:
                self.current_shape_obj.pen_color = self.brush_color
                self.current_shape_obj.brush_color = self.fill_color
                self.current_shape_obj.pen_width = self.brush_size
                self.current_shape_obj.set_start(event.pos().x(), event.pos().y())

    def mouseMoveEvent(self, event):
        if (event.buttons() & Qt.MouseButton.LeftButton) and self.is_drawing:
            if self.current_shape_obj:
                self.current_shape_obj.set_end(event.pos().x(), event.pos().y())
                self.update_canvas_preview()

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton and self.is_drawing:
            if self.current_shape_obj:
                self.current_shape_obj.set_end(event.pos().x(), event.pos().y())
                
                painter = QPainter(self.image)
                painter.setRenderHint(QPainter.RenderHint.Antialiasing)
                self.current_shape_obj.draw(painter)
                painter.end()
                
                self.setPixmap(QPixmap.fromImage(self.image))
            
            self.is_drawing = False
            self.temp_image = None
            self.current_shape_obj = None

    def update_canvas_preview(self):
        preview_image = self.image.copy()
        painter = QPainter(preview_image)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        self.current_shape_obj.draw(painter)
        painter.end()
        self.setPixmap(QPixmap.fromImage(preview_image))