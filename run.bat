@echo off
REM Launch Aria. Avoids ModuleNotFoundError: _distutils_hack from a stale setuptools .pth.
set SETUPTOOLS_USE_DISTUTILS=stdlib
cd /d "%~dp0"
if exist ".venv\Scripts\python.exe" (
  ".venv\Scripts\python.exe" main.py %*
) else (
  python main.py %*
)
