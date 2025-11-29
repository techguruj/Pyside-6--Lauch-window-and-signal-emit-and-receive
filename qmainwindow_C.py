import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QPushButton, QWidget, QVBoxLayout
from PySide6.QtCore import QTimer, QEvent


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Main Window with Close Button")
        self.setGeometry(100, 100, 400, 300)
        
        # Initialize counter
        self.i = 0
        
        # Create central widget and layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)
        
        # Create push button
        self.close_button = QPushButton("Close Window")
        self.close_button.clicked.connect(self.increment_and_print)
        
        # Add button to layout
        layout.addWidget(self.close_button)
        
        # Timer for auto-click after inactivity
        self.inactivity_timer = QTimer()
        self.inactivity_timer.timeout.connect(self.close_button.click)
        self.inactivity_timer.setSingleShot(True)
        self.inactivity_timer.start(5000)
    
    def increment_and_print(self):
        self.i += 1
        print(self.i)
    
    def event(self, event):
        # Reset timer on user activity
        if event.type() in (QEvent.Type.MouseButtonPress, QEvent.Type.KeyPress, 
                           QEvent.Type.MouseMove, QEvent.Type.Wheel,
                           QEvent.Type.TouchBegin, QEvent.Type.TouchUpdate, QEvent.Type.TouchEnd):
            self.inactivity_timer.start(10000)
        return super().event(event)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
