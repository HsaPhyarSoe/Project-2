import os

os.environ["QT_QPA_PLATFORM"] = "windows:darkmode=0"

from PyQt6.QtWidgets import QApplication
from television import *
import sys

def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    window = Television()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()