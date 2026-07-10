#!/bin/bash
set -euo pipefail

# Placeholder for anything that needs to run before the server starts
# (migrations, waiting on a dependency, etc.) — useful hook once you
# wire up the Postgres service in docker-compose.yml.
echo "Starting task-tracker API..."

exec uvicorn app.main:app --host 0.0.0.0 --port 8000
