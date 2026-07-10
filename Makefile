.PHONY: setup lint test run docker-build docker-run compose-up compose-down clean

setup:
	bash scripts/setup.sh

lint:
	bash scripts/lint.sh

test:
	bash scripts/test.sh

run:
	uvicorn app.main:app --reload

docker-build:
	docker build -t task-tracker:local .

docker-run: docker-build
	docker run --rm -p 8000:8000 task-tracker:local

compose-up:
	docker compose up --build

compose-down:
	docker compose down -v

clean:
	rm -rf .venv .pytest_cache **/__pycache__
