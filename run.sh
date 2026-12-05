#!/usr/bin/env bash
# Launch Aria. SETUPTOOLS_USE_DISTUTILS avoids a noisy ModuleNotFoundError
# from a stale distutils-precedence.pth when setuptools is incomplete.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
export SETUPTOOLS_USE_DISTUTILS="${SETUPTOOLS_USE_DISTUTILS:-stdlib}"
cd "$ROOT"
if [[ -x "$ROOT/.venv/bin/python" ]]; then
  exec "$ROOT/.venv/bin/python" "$ROOT/main.py" "$@"
fi
exec python3 "$ROOT/main.py" "$@"
