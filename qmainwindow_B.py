import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QLineEdit, QWidget, QVBoxLayout, QPushButton
from PySide6.QtCore import Signal, Slot, Qt


class MainWindow_B(QMainWindow):
    text_signal = Signal(str)
    
    def __init__(self, text="Hello World"):
        super().__init__()
        self.setWindowTitle("Hello World Example")
        self.setWindowModality(Qt.WindowModality.WindowModal)
        self.setGeometry(100, 100, 400, 200)
        
        # Create central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Create layout
        layout = QVBoxLayout()
        central_widget.setLayout(layout)
        
        # Create and add line edit
        self.line_edit = QLineEdit()
        self.line_edit.setText(text)
        layout.addWidget(self.line_edit)
        self.button_B = QPushButton("Button B")
        self.button_B.clicked.connect(self.on_button_B_clicked)
        layout.addWidget(self.button_B)

    @Slot()    
    def on_button_B_clicked(self):
        text_value = self.line_edit.text()
        self.text_signal.emit(text_value)
        self.close()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow_B()
    window.show()
    sys.exit(app.exec())
