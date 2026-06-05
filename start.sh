#!/bin/bash
echo ""
echo " Starting SHLOKA..."
echo ""
PYTHON=$(command -v python3 || command -v python)
if [ -z "$PYTHON" ]; then
  echo " ERROR: Python not found. Install from https://python.org"
  exit 1
fi
$PYTHON -c "import flask" 2>/dev/null || $PYTHON -m pip install -r requirements.txt
$PYTHON run.py
