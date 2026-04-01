# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [Unreleased]

### Added
- Initial project scaffold with `src/`, `tests/`, `configs/`, `data/`, `docs/`, `notebooks/`, `scripts/` directories
- `pyproject.toml` with full dependency specification (`dev`, `test`, `prod` extras)
- `Makefile` with `install`, `test`, `lint`, `run`, and `docker-build` targets
- `.pre-commit-config.yaml` enforcing trailing-whitespace, end-of-file, YAML/TOML validation, merge-conflict detection, large-file guard, Black, Ruff, isort, and Mypy hooks
- `.gitignore` covering Python artifacts, virtual environments, vector DB files, and IDE metadata
- `README.md` with architecture overview, quickstart guide, developer workflow table, and status badges
- `CHANGELOG.md` (this file) following Keep a Changelog conventions
- `CONTRIBUTING.md` with branch strategy, commit conventions, PR checklist, and code-quality standards

---

## [0.1.0] — Unreleased

> First tagged release — pending completion of core RAG pipeline implementation.

### Planned
- Document ingestion pipeline (loaders, chunkers, embedding generation)
- ChromaDB vector store integration and retriever abstraction
- LangChain retrieval-QA chain with OpenAI and Anthropic LLM backends
- FastAPI REST API with `/ingest`, `/query`, and `/health` endpoints
- Structured logging via `structlog` and Prometheus metrics endpoint
- Pytest suite with unit, integration, and end-to-end coverage
- Docker image and `docker-compose` for local development

---

[Unreleased]: https://github.com/pritesh/rag-system/compare/HEAD...HEAD
[0.1.0]: https://github.com/pritesh/rag-system/releases/tag/v0.1.0
