import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QPushButton, QWidget, QVBoxLayout, QLineEdit
from PySide6.QtCore import Slot, Qt
from qmainwindow_B import MainWindow_B


class MainWindow_A(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PushButton Example")
        self.setGeometry(100, 100, 400, 200)
        
        # Create central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Create layout
        layout = QVBoxLayout()
        central_widget.setLayout(layout)
        
        # Create and add push button
        self.lineedit_A = QLineEdit()
        self.lineedit_A.setText("This is MainWindow A")
        layout.addWidget(self.lineedit_A)
        self.button = QPushButton("Click Me")
        self.button.clicked.connect(self.on_button_clicked)
        layout.addWidget(self.button)
 
    @Slot()
    def on_button_clicked(self):
        text_value = self.lineedit_A.text()
        self.window_b = MainWindow_B(text_value)
        self.window_b.setWindowModality(Qt.WindowModality.ApplicationModal)
        self.window_b.text_signal.connect(self.receive_text_from_b)
        self.window_b.show()

    @Slot(str)
    def receive_text_from_b(self, text):
        self.lineedit_A.setText(text)
        

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow_A()
    window.show()
    sys.exit(app.exec())
