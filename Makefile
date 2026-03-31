.PHONY: install test lint run docker-build help

PYTHON := .venv/Scripts/python
PIP := .venv/Scripts/pip
APP_MODULE := src.rag_system.main:app
DOCKER_IMAGE := rag-system
DOCKER_TAG := latest

help:
	@echo "Available commands:"
	@echo "  make install       Install all dependencies and pre-commit hooks"
	@echo "  make test          Run tests with coverage"
	@echo "  make lint          Run ruff linter and mypy type checker"
	@echo "  make run           Start the FastAPI development server"
	@echo "  make docker-build  Build the Docker image"

install:
	$(PYTHON) -m pip install --upgrade pip
	$(PIP) install -e ".[dev,test,prod]"
	$(PYTHON) -m pre_commit install

test:
	$(PYTHON) -m pytest tests/ -v --cov=src --cov-report=term-missing --cov-report=html

lint:
	$(PYTHON) -m ruff check src/ tests/
	$(PYTHON) -m mypy src/

run:
	$(PYTHON) -m uvicorn $(APP_MODULE) --reload --host 0.0.0.0 --port 8000

docker-build:
	docker build -t $(DOCKER_IMAGE):$(DOCKER_TAG) .
