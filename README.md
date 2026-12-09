# Aria

A small desktop browser built with **Python** and **PySide6** (Qt WebEngine). It embeds Chromium, so HTML5 audio and video on web pages play the same way they do in Chrome.

## Why Python?

Python is a good fit for a simple custom browser:

- **Qt WebEngine** gives you a real Chromium engine (JS, CSS, media codecs, fullscreen video).
- The UI (address bar, navigation) is quick to write in PySide6.
- You stay in one language for window chrome and page loading.

Trade-offs: the app is heavier than a pure web toy (Qt + Chromium), and packaging for end users needs tools like PyInstaller. For learning or a personal tool, Python is fine. For a product-grade browser, Electron/Tauri or Chromium itself are more common.

## Features

- **Resonance** theme — cool mist chrome, Syne + Manrope type, jade/coral accents
- Soft circular stroke icons for back, forward, home
- Reload / stop swap on one button while pages load
- Address bar with URL / search (DuckDuckGo)
- Fullscreen video support
- Atmospheric start page with HTML5 audio/video samples

## Requirements

- Python 3.10+
- A desktop display (Linux, macOS, or Windows)
- On Linux, typical Qt/WebEngine packages (OpenGL, NSS, ALSA/Pulse)

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -U pip
pip install -r requirements.txt
```

## Run

```bash
./run.sh          # macOS / Linux
run.bat           # Windows
```

Or with the venv activated:

```bash
python main.py
# or
python -m browser
```

Open the home page and press play on the sample video/audio, or type a site like `youtube.com` in the address bar.

## Troubleshooting

### `ModuleNotFoundError: No module named '_distutils_hack'`

This comes from a leftover setuptools file (`distutils-precedence.pth`) without a working `setuptools` install. Fix it with:

```bash
pip install -U setuptools
```

Then reinstall app deps (`pip install -r requirements.txt`) or start via `./run.sh` / `run.bat`, which set `SETUPTOOLS_USE_DISTUTILS=stdlib` so the broken hook is skipped.

## Project layout

```
browser/
  __main__.py   # app entry
  window.py     # main window + WebEngine view
  home.html     # atmospheric start page
  theme.py      # Resonance color tokens + fonts
  icons.py      # toolbar SVG icons
  chrome.qss    # window chrome styles
  fonts/        # Syne + Manrope (OFL)
main.py
run.sh / run.bat
requirements.txt
```
