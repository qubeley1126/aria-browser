"""Stroke icons for Aria's navigation chrome."""

from __future__ import annotations

from PySide6.QtCore import QByteArray, QSize, Qt
from PySide6.QtGui import QIcon, QPainter, QPixmap
from PySide6.QtSvg import QSvgRenderer

# 24×24 lucide-style strokes; fill color via {{color}}.
_SVG = {
    "back": """
<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24"
     fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  <path d="M15 18l-6-6 6-6"/>
</svg>
""",
    "forward": """
<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24"
     fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  <path d="M9 18l6-6-6-6"/>
</svg>
""",
    "reload": """
<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24"
     fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  <path d="M21 12a9 9 0 1 1-3-6.7"/>
  <polyline points="21 3 21 9 15 9"/>
</svg>
""",
    "stop": """
<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24"
     fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  <rect x="7" y="7" width="10" height="10" rx="1.5"/>
</svg>
""",
    "home": """
<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24"
     fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  <path d="M3 10.5L12 3l9 7.5"/>
  <path d="M5 9.5V21h14V9.5"/>
  <path d="M10 21v-7h4v7"/>
</svg>
""",
}

INK = "#1a1f2e"
MUTED = "#5b6478"
DISABLED = "#a8b0c0"


def make_icon(name: str, color: str = MUTED, size: int = 18) -> QIcon:
    """Render a named stroke icon as a QIcon."""
    template = _SVG[name]
    data = QByteArray(template.format(color=color).encode("utf-8"))
    renderer = QSvgRenderer(data)
    pixmap = QPixmap(QSize(size, size))
    pixmap.fill(Qt.GlobalColor.transparent)
    painter = QPainter(pixmap)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    renderer.render(painter)
    painter.end()

    icon = QIcon()
    icon.addPixmap(pixmap, QIcon.Mode.Normal, QIcon.State.Off)

    disabled = QPixmap(QSize(size, size))
    disabled.fill(Qt.GlobalColor.transparent)
    disabled_data = QByteArray(template.format(color=DISABLED).encode("utf-8"))
    disabled_renderer = QSvgRenderer(disabled_data)
    painter = QPainter(disabled)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    disabled_renderer.render(painter)
    painter.end()
    icon.addPixmap(disabled, QIcon.Mode.Disabled, QIcon.State.Off)

    # Slightly darker stroke on active/hover via Active mode.
    active = QPixmap(QSize(size, size))
    active.fill(Qt.GlobalColor.transparent)
    active_data = QByteArray(template.format(color=INK).encode("utf-8"))
    active_renderer = QSvgRenderer(active_data)
    painter = QPainter(active)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    active_renderer.render(painter)
    painter.end()
    icon.addPixmap(active, QIcon.Mode.Active, QIcon.State.Off)
    return icon
