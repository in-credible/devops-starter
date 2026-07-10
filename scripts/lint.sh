#!/bin/bash
set -euo pipefail

ruff check app tests
black --check app tests
