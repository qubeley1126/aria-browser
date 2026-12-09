"""Aria Resonance theme tokens shared by chrome and icons."""

from __future__ import annotations

from pathlib import Path

from PySide6.QtGui import QFontDatabase

FONTS_DIR = Path(__file__).with_name("fonts")

# Cool mist + jade signal + coral spark — musical without going dark/purple.
INK = "#14212b"
MUTED = "#5a6b78"
DISABLED = "#9aabba"
ACCENT = "#0e7c6b"
ACCENT_SOFT = "#c6ebe3"
ACCENT_PRESS = "#9ad4c8"
CORAL = "#ff5a3d"
MIST = "#dfe8ef"
PAPER = "#eef3f6"
LINE = "#c5d0da"
ADDRESS_BG = "#f7fafc"
ADDRESS_FOCUS = "#ffffff"


def load_fonts() -> list[str]:
    """Register bundled variable fonts; return family names that loaded."""
    loaded: list[str] = []
    for path in (
        FONTS_DIR / "Syne-Variable.ttf",
        FONTS_DIR / "Manrope-Variable.ttf",
    ):
        if not path.exists():
            continue
        font_id = QFontDatabase.addApplicationFont(str(path))
        if font_id == -1:
            continue
        loaded.extend(QFontDatabase.applicationFontFamilies(font_id))
    return loaded
