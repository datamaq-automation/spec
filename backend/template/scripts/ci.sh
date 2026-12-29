#!/usr/bin/env bash
# scripts/ci.sh — Pipeline de CI del backend con pytest aislado.
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

if [[ -x "$ROOT_DIR/.venv/bin/python" ]]; then
  PYTHON_BIN="$ROOT_DIR/.venv/bin/python"
  export PATH="$ROOT_DIR/.venv/bin:$PATH"
else
  PYTHON_BIN="$(command -v python3)"
fi

echo "==> ruff check"
ruff check .

echo "==> ruff format --check"
ruff format --check .

echo "==> test_architecture.py"
"$PYTHON_BIN" tests/test_architecture.py

echo "==> test_god_components.py --strict"
"$PYTHON_BIN" tests/test_god_components.py --strict

echo "==> test_clean_design.py --strict"
"$PYTHON_BIN" tests/test_clean_design.py --strict

if command -v pyright >/dev/null 2>&1; then
  echo "==> pyright"
  pyright
fi

if command -v mypy >/dev/null 2>&1; then
  echo "==> mypy"
  mypy
fi

echo "==> pytest (entorno aislado con env -i)"
env -i \
  PATH="$PATH" \
  HOME="$HOME" \
  TERM="${TERM:-xterm-256color}" \
  LANG="${LANG:-C.UTF-8}" \
  "$PYTHON_BIN" -m pytest -q
