# RAG System

![Python](https://img.shields.io/badge/python-3.11%2B-blue?logo=python&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-green)
![Code Style](https://img.shields.io/badge/code%20style-ruff-black)
![Type Checked](https://img.shields.io/badge/type%20checked-mypy-blue)
![Build](https://img.shields.io/badge/build-passing-brightgreen)
![Coverage](https://img.shields.io/badge/coverage-pytest--cov-yellowgreen)

A **production-grade Retrieval-Augmented Generation (RAG) system** built with LangChain, ChromaDB, and FastAPI. Designed for accuracy, observability, and extensibility across enterprise document Q&A workloads.

---

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                        Client / API Layer                       │
│                   FastAPI  ·  REST  ·  Swagger UI               │
└───────────────────────────┬─────────────────────────────────────┘
                            │
┌───────────────────────────▼─────────────────────────────────────┐
│                       Orchestration Layer                       │
│              LangChain Chains  ·  Prompt Templates              │
│              Retrieval QA  ·  Conversation Memory               │
└──────────┬────────────────────────────────────┬─────────────────┘
           │                                    │
┌──────────▼──────────┐              ┌──────────▼──────────────────┐
│   Retrieval Layer   │              │       LLM Layer             │
│  ChromaDB (vector)  │              │  OpenAI GPT-4 / Anthropic   │
│  Sentence Transf.   │              │  Claude  ·  Tenacity retry  │
│  Semantic search    │              └─────────────────────────────┘
└──────────┬──────────┘
           │
┌──────────▼──────────┐
│   Ingestion Layer   │
│  Document loaders   │
│  Text splitters     │
│  Embedding models   │
└─────────────────────┘
```

### Component Responsibilities

| Layer | Technology | Purpose |
|---|---|---|
| API | FastAPI + Uvicorn/Gunicorn | REST endpoints, request validation |
| Orchestration | LangChain | Chain composition, memory, prompt management |
| Vector Store | ChromaDB | Embedding storage and ANN retrieval |
| Embeddings | Sentence Transformers | Local embedding generation |
| LLM | OpenAI / Anthropic | Answer synthesis |
| Observability | structlog + Prometheus | Structured logs and metrics |
| Config | Pydantic Settings | Environment-based configuration |

---

## Quickstart

### Prerequisites

- Python 3.11+
- `make` (comes with Git for Windows / Linux / macOS)
- (Optional) Docker for containerised deployment

### 1. Clone & set up the virtual environment

```bash
git clone <repo-url>
cd RAG

python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate
```

### 2. Install all dependencies

```bash
make install
```

This installs the package in editable mode with all `dev`, `test`, and `prod` extras, and registers pre-commit hooks.

### 3. Configure environment variables

```bash
cp .env.example .env   # create from template
# Edit .env and set your API keys:
#   OPENAI_API_KEY=sk-...
#   ANTHROPIC_API_KEY=sk-ant-...
```

### 4. Run the development server

```bash
make run
# Server starts at http://localhost:8000
# Interactive docs at http://localhost:8000/docs
```

---

## Developer Workflow

| Command | Description |
|---|---|
| `make install` | Install dependencies + pre-commit hooks |
| `make test` | Run test suite with coverage report |
| `make lint` | Ruff linter + Mypy type check |
| `make run` | Start FastAPI dev server (hot-reload) |
| `make docker-build` | Build production Docker image |

---

## Project Structure

```
RAG/
├── configs/          # YAML/TOML runtime configuration
├── data/             # Raw and processed documents
├── docs/             # Architecture docs and ADRs
├── notebooks/        # Exploratory analysis and prototyping
├── scripts/          # One-off data processing scripts
├── src/
│   └── rag_system/   # Application source package
│       ├── api/      # FastAPI routers and schemas
│       ├── core/     # Config, logging, dependency injection
│       ├── ingestion/# Document loaders and chunking
│       ├── retrieval/# Vector store and retriever wrappers
│       └── llm/      # LLM client abstractions
├── tests/            # Pytest test suite (mirrors src/)
├── Makefile
└── pyproject.toml
```

---

## Tech Stack

- **[LangChain](https://python.langchain.com/)** — chain orchestration and retrieval
- **[ChromaDB](https://www.trychroma.com/)** — local vector database
- **[Sentence Transformers](https://www.sbert.net/)** — open-source embedding models
- **[FastAPI](https://fastapi.tiangolo.com/)** — async REST API framework
- **[Pydantic v2](https://docs.pydantic.dev/)** — data validation and settings management
- **[Ruff](https://docs.astral.sh/ruff/)** — fast Python linter and formatter
- **[Mypy](https://mypy-lang.org/)** — static type checking

---

## License

MIT © Pritesh
