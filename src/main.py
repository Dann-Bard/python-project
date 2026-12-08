
import sys

from PySide6.QtWidgets import QApplication
from terminal import Terminal


def main():
    app = QApplication(sys.argv)

    window = Terminal()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
