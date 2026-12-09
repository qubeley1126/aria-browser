"""Entry point: python -m browser"""

from __future__ import annotations

import sys

from PySide6.QtCore import Qt, QCoreApplication
from PySide6.QtGui import QFont
from PySide6.QtWidgets import QApplication

from browser.theme import load_fonts
from browser.window import BrowserWindow


def main() -> int:
    # Must be set before QApplication for WebEngine / shared OpenGL contexts.
    QCoreApplication.setAttribute(Qt.ApplicationAttribute.AA_ShareOpenGLContexts)

    app = QApplication(sys.argv)
    app.setApplicationName("Aria")
    app.setOrganizationName("Aria")

    families = load_fonts()
    if "Manrope" in families:
        app.setFont(QFont("Manrope", 10))

    window = BrowserWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
