from PyQt6.QtWidgets import (QMainWindow, QFileDialog, QMessageBox,
                             QScrollArea, QInputDialog, QToolBar, QColorDialog)
from PyQt6.QtGui import QAction, QActionGroup
from PyQt6.QtCore import Qt
from canvas import Canvas

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.initUI()
        self.current_file_path = None

    def initUI(self):
        self.setWindowTitle("Графічний редактор (ООП)")
        self.resize(1000, 700)

        self.scroll_area = QScrollArea()
        
        self.canvas = Canvas()
        
        self.scroll_area.setWidget(self.canvas)
        self.scroll_area.setWidgetResizable(True)
        self.canvas.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)
        self.setCentralWidget(self.scroll_area)

        self.create_menus()
        self.create_toolbar()

    def create_menus(self):
        menubar = self.menuBar()
        
        file_menu = menubar.addMenu("Файл")
        
        new_action = QAction("Створити", self)
        new_action.triggered.connect(self.new_file)
        file_menu.addAction(new_action)

        open_action = QAction("Відкрити...", self)
        open_action.triggered.connect(self.open_file)
        file_menu.addAction(open_action)

        save_action = QAction("Записати", self)
        save_action.triggered.connect(self.save_file)
        file_menu.addAction(save_action)

        save_as_action = QAction("Записати як...", self)
        save_as_action.triggered.connect(self.save_file_as)
        file_menu.addAction(save_as_action)

        file_menu.addSeparator()

        exit_action = QAction("Вихід", self)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

    def create_toolbar(self):
        toolbar = QToolBar("Інструменти")
        self.addToolBar(toolbar)

        tool_group = QActionGroup(self)

        tools = [
            ("Олівець", 'pen', "Малювання вільною лінією"),
            ("Лінія", 'line', "Малювання прямої лінії"),
            ("Прямокутник", 'rect', "Малювання прямокутника"),
            ("Еліпс", 'ellipse', "Малювання еліпса"),
        ]

        for name, key, tip in tools:
            action = QAction(name, self)
            action.setCheckable(True)
            if key == 'pen':
                action.setChecked(True)
            action.triggered.connect(lambda checked, t=key: self.canvas.set_tool(t))
            action.setToolTip(tip)
            toolbar.addAction(action)
            tool_group.addAction(action)

        toolbar.addSeparator()

        color_action = QAction("Колір", self)
        color_action.triggered.connect(self.choose_color)
        color_action.setToolTip("Обрати колір малювання")
        toolbar.addAction(color_action)

    def new_file(self):
        width, ok1 = QInputDialog.getInt(self, "Розмір", "Ширина:", 800, 100, 5000)
        if ok1:
            height, ok2 = QInputDialog.getInt(self, "Розмір", "Висота:", 600, 100, 5000)
            if ok2:
                self.canvas.new_image(width, height)
                self.current_file_path = None

    def open_file(self):
        file_name, _ = QFileDialog.getOpenFileName(self, "Відкрити зображення", "", 
                                                   "Images (*.bmp *.png *.jpg);;All Files (*)")
        if file_name:
            if self.canvas.open_image(file_name):
                self.current_file_path = file_name
            else:
                QMessageBox.warning(self, "Помилка", "Не вдалося відкрити файл.")

    def save_file(self):
        if self.current_file_path:
            self.canvas.save_image(self.current_file_path, "BMP")
        else:
            self.save_file_as()

    def save_file_as(self):
        file_name, _ = QFileDialog.getSaveFileName(self, "Записати як...", "", 
                                                   "BMP Files (*.bmp);;PNG Files (*.png);;JPEG Files (*.jpg)")
        if file_name:
            self.current_file_path = file_name
            if file_name.endswith('.png'): fmt = "PNG"
            elif file_name.endswith('.jpg'): fmt = "JPG"
            else: fmt = "BMP"
            self.canvas.save_image(file_name, fmt)

    def choose_color(self):
        color = QColorDialog.getColor()
        if color.isValid():
            self.canvas.set_color(color)