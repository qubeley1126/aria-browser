"""Entry point: python -m browser"""

from __future__ import annotations

import sys

from PySide6.QtCore import Qt, QCoreApplication
from PySide6.QtWidgets import QApplication

from browser.window import BrowserWindow


def main() -> int:
    # Must be set before QApplication for WebEngine / shared OpenGL contexts.
    QCoreApplication.setAttribute(Qt.ApplicationAttribute.AA_ShareOpenGLContexts)

    app = QApplication(sys.argv)
    app.setApplicationName("Aria")
    app.setOrganizationName("Aria")

    window = BrowserWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
