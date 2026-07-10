#!/bin/bash
# Creates a local venv and installs dev dependencies.
set -euo pipefail

python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements-dev.txt

echo "Done. Activate with: source .venv/bin/activate"
