"""Main browser window with navigation and a Chromium WebEngine view."""

from __future__ import annotations

from pathlib import Path

from PySide6.QtCore import QUrl, Qt, Slot
from PySide6.QtGui import QAction, QKeySequence
from PySide6.QtWebEngineCore import QWebEnginePage, QWebEngineProfile, QWebEngineSettings
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QProgressBar,
    QStatusBar,
    QToolButton,
    QVBoxLayout,
    QWidget,
)

HOME_HTML = Path(__file__).with_name("home.html")


def home_url() -> QUrl:
    return QUrl.fromLocalFile(str(HOME_HTML.resolve()))


class BrowserPage(QWebEnginePage):
    """WebEngine page with media playback features enabled."""

    def __init__(self, profile: QWebEngineProfile, parent: QWidget | None = None) -> None:
        super().__init__(profile, parent)
        settings = self.settings()
        settings.setAttribute(QWebEngineSettings.WebAttribute.PlaybackRequiresUserGesture, False)
        settings.setAttribute(QWebEngineSettings.WebAttribute.PluginsEnabled, True)
        settings.setAttribute(QWebEngineSettings.WebAttribute.FullScreenSupportEnabled, True)
        settings.setAttribute(QWebEngineSettings.WebAttribute.JavascriptEnabled, True)
        settings.setAttribute(QWebEngineSettings.WebAttribute.LocalContentCanAccessRemoteUrls, True)
        settings.setAttribute(QWebEngineSettings.WebAttribute.LocalContentCanAccessFileUrls, True)


class BrowserWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Media Browser")
        self.resize(1180, 780)

        self._profile = QWebEngineProfile.defaultProfile()
        self._view = QWebEngineView(self)
        self._view.setPage(BrowserPage(self._profile, self._view))

        self._address = QLineEdit(self)
        self._address.setPlaceholderText("Search or enter address")
        self._address.setClearButtonEnabled(True)
        self._address.returnPressed.connect(self.navigate_from_address)

        self._back = self._tool_button("←", "Back", self._view.back)
        self._forward = self._tool_button("→", "Forward", self._view.forward)
        self._reload = self._tool_button("↻", "Reload", self._view.reload)
        self._home = self._tool_button("⌂", "Home", self.go_home)
        self._stop = self._tool_button("✕", "Stop", self._view.stop)

        nav = QHBoxLayout()
        nav.setContentsMargins(8, 8, 8, 8)
        nav.setSpacing(6)
        for widget in (self._back, self._forward, self._reload, self._home, self._stop):
            nav.addWidget(widget)
        nav.addWidget(self._address, stretch=1)

        self._progress = QProgressBar(self)
        self._progress.setFixedHeight(3)
        self._progress.setTextVisible(False)
        self._progress.setRange(0, 100)
        self._progress.setValue(0)
        self._progress.hide()

        root = QVBoxLayout()
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)
        root.addLayout(nav)
        root.addWidget(self._progress)
        root.addWidget(self._view, stretch=1)

        container = QWidget(self)
        container.setLayout(root)
        self.setCentralWidget(container)

        status = QStatusBar(self)
        self._status_label = QLabel("Ready", self)
        status.addWidget(self._status_label, stretch=1)
        self.setStatusBar(status)

        self._wire_signals()
        self._add_shortcuts()
        self.go_home()

    def _tool_button(self, text: str, tip: str, slot) -> QToolButton:
        button = QToolButton(self)
        button.setText(text)
        button.setToolTip(tip)
        button.setAutoRaise(True)
        button.setFixedSize(34, 34)
        button.clicked.connect(slot)
        return button

    def _wire_signals(self) -> None:
        page = self._view.page()
        assert page is not None

        self._view.urlChanged.connect(self._on_url_changed)
        self._view.titleChanged.connect(self._on_title_changed)
        self._view.loadStarted.connect(self._on_load_started)
        self._view.loadProgress.connect(self._on_load_progress)
        self._view.loadFinished.connect(self._on_load_finished)
        page.fullScreenRequested.connect(self._on_fullscreen_requested)
        page.linkHovered.connect(self._on_link_hovered)
        self._update_nav_buttons()

    def _add_shortcuts(self) -> None:
        for sequence, slot in (
            (QKeySequence.StandardKey.Back, self._view.back),
            (QKeySequence.StandardKey.Forward, self._view.forward),
            (QKeySequence.StandardKey.Refresh, self._view.reload),
            (QKeySequence("Ctrl+L"), self._focus_address),
            (QKeySequence("Alt+Home"), self.go_home),
            (QKeySequence.StandardKey.Quit, self.close),
        ):
            action = QAction(self)
            action.setShortcut(sequence)
            action.triggered.connect(slot)
            self.addAction(action)

    @Slot()
    def _focus_address(self) -> None:
        self._address.setFocus(Qt.FocusReason.ShortcutFocusReason)
        self._address.selectAll()

    @Slot()
    def go_home(self) -> None:
        self._view.setUrl(home_url())

    @Slot()
    def navigate_from_address(self) -> None:
        text = self._address.text().strip()
        if not text:
            return
        url = self._coerce_url(text)
        self._view.setUrl(url)

    @staticmethod
    def _coerce_url(text: str) -> QUrl:
        if "://" in text:
            return QUrl(text)
        if "." in text and " " not in text:
            return QUrl(f"https://{text}")
        # Treat free text as a search query.
        query = QUrl.toPercentEncoding(text).data().decode("ascii")
        return QUrl(f"https://duckduckgo.com/?q={query}")

    @Slot(QUrl)
    def _on_url_changed(self, url: QUrl) -> None:
        if url.isLocalFile() and Path(url.toLocalFile()) == HOME_HTML.resolve():
            self._address.setText("")
            self._address.setPlaceholderText("Search or enter address — home page")
        else:
            self._address.setPlaceholderText("Search or enter address")
            self._address.setText(url.toString())
        self._update_nav_buttons()

    @Slot(str)
    def _on_title_changed(self, title: str) -> None:
        self.setWindowTitle(f"{title} — Media Browser" if title else "Media Browser")

    @Slot()
    def _on_load_started(self) -> None:
        self._progress.setValue(0)
        self._progress.show()
        self._status_label.setText("Loading…")

    @Slot(int)
    def _on_load_progress(self, progress: int) -> None:
        self._progress.setValue(progress)

    @Slot(bool)
    def _on_load_finished(self, ok: bool) -> None:
        self._progress.hide()
        self._status_label.setText("Ready" if ok else "Failed to load page")
        self._update_nav_buttons()

    @Slot()
    def _update_nav_buttons(self) -> None:
        history = self._view.history()
        self._back.setEnabled(history.canGoBack())
        self._forward.setEnabled(history.canGoForward())

    @Slot(str)
    def _on_link_hovered(self, url: str) -> None:
        self._status_label.setText(url or "Ready")

    @Slot(object)
    def _on_fullscreen_requested(self, request) -> None:
        request.accept()
        if request.toggleOn():
            self.showFullScreen()
            self._view.setFocus()
        else:
            self.showNormal()
