# devops-starter

A deliberately small task-tracker API used as a vehicle to reinforce
DevOps fundamentals before starting the new role: Linux/CLI, Git,
Docker, scripting, and CI/CD. The app itself is trivial on purpose —
the tooling around it is the point.

## Stack

- FastAPI app (`app/main.py`) — in-memory task store, `/health` + CRUD
- Dockerfile — multi-stage build, non-root user, healthcheck
- docker-compose.yml — local orchestration, with a commented-out
  Postgres service for a later exercise
- GitHub Actions (`.github/workflows/ci.yml`) — lint, test, Docker build
- `scripts/` + `Makefile` — the usual local dev shortcuts

## Run it

```bash
make setup          # venv + deps
make test            # pytest
make lint            # ruff + black --check
make run              # uvicorn, local reload
make docker-run     # build + run in Docker
make compose-up  # same, via docker compose
```

## Exercises (do these yourself, don't skip)

1. **Git** — init the repo, commit in small logical chunks (app, then
   Dockerfile, then CI), open a PR against `main` even solo, and let
   the CI workflow run on it.
2. **Linux/CLI** — `docker exec` into the running container, inspect
   the non-root user, check what processes are running, look at the
   image layers with `docker history task-tracker:local`.
3. **Docker** — shrink the image further; compare `docker images`
   size before/after switching the base to `python:3.12-alpine` (note:
   you'll need to fix `pip install` for musl if you do this).
4. **Scripting** — extend `scripts/` with a `backup.sh` that curls
   `/tasks` and writes the JSON to a timestamped file. Small, but
   real automation.
5. **CI/CD** — uncomment the push step in `ci.yml`, wire up a
   Docker Hub or GHCR token as a repo secret, and get an image
   actually publishing on merge to `main`.
6. **Postgres/compose** — uncomment the `db` service, add a
   `DATABASE_URL`-based store to `app/main.py`, replacing the
   in-memory dict.

## What's next

Once the pipeline reliably builds, tests, and pushes an image:

- **Terraform** — provision somewhere for this image to run (ECS,
  EC2, or an ECR repo to push to) — pairs directly with the AWS SAA
  knowledge.
- **Kubernetes** — write a Deployment + Service manifest for this
  same image, run it locally with kind or minikube first.
- **Monitoring** — add a `/metrics` endpoint (prometheus-client) and
  stand up Prometheus + Grafana via another compose service.
