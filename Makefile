.PHONY: setup test lint dev

setup:
	python -m venv .venv
	.venv/bin/pip install -e ".[dev]"

test:
	pytest -q

lint:
	ruff check .

dev:
	USE_STUB_SERVICE=1 uvicorn intentlock.api.main:app --reload --port 8000

build:
	docker build -t intentlock .
