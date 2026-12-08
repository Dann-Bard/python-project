
from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QTextEdit,
    QLineEdit
)
from .styling import TERMINAL_STYLE


class Terminal(QMainWindow):
    def __init__(self):
        super().__init__()

        # Window configuration
        self.setWindowTitle("Terminal")
        self.resize(500, 325)

        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Main layout
        layout = QVBoxLayout()
        central_widget.setLayout(layout)

        # Terminal output
        self.terminal_output = QTextEdit()
        self.terminal_output.setReadOnly(True)

        # Command input
        self.command_input = QLineEdit()
        self.command_input.setPlaceholderText("Enter a command...")

        # Add widgets to layout
        layout.addWidget(self.terminal_output)
        layout.addWidget(self.command_input)

        # Apply styling
        self.setStyleSheet(TERMINAL_STYLE)

        # Connect input to processing function
        self.command_input.returnPressed.connect(self.process_input)
        

    def process_input(self):
        text = self.command_input.text()

        if not text.strip():
            return

        self.terminal_output.append(text)
        self.command_input.clear()
