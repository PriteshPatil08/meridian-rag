# Contributing to RAG System

Thank you for taking the time to contribute. This document covers everything you need to get from zero to a merged pull request.

---

## Table of Contents

1. [Development Setup](#development-setup)
2. [Branch Strategy](#branch-strategy)
3. [Commit Conventions](#commit-conventions)
4. [Pull Request Process](#pull-request-process)
5. [Code Quality Standards](#code-quality-standards)
6. [Testing Requirements](#testing-requirements)
7. [Changelog](#changelog)

---

## Development Setup

```bash
git clone <repo-url>
cd RAG

# Create and activate virtual environment
python -m venv .venv
source .venv/bin/activate      # macOS / Linux
.venv\Scripts\activate         # Windows

# Install all dependencies and register pre-commit hooks
make install
```

Copy and populate the environment file before running anything:

```bash
cp .env.example .env
# Set OPENAI_API_KEY, ANTHROPIC_API_KEY, and any other required vars
```

---

## Branch Strategy

This repository follows a trunk-based development model with short-lived feature branches.

| Branch | Purpose |
|---|---|
| `main` | Stable, release-ready code. Protected — no direct pushes. |
| `dev` | Integration branch. All feature branches target `dev`. |
| `feat/<short-description>` | New features or enhancements |
| `fix/<short-description>` | Bug fixes |
| `chore/<short-description>` | Tooling, config, dependencies |
| `docs/<short-description>` | Documentation-only changes |
| `refactor/<short-description>` | Code restructuring without behaviour change |

```
main ◄── dev ◄── feat/my-feature
                ◄── fix/my-bug
```

**Rules:**
- Branch off `dev`, not `main`.
- Keep branches short-lived (≤ 3 days where possible).
- Delete branches after merging.

---

## Commit Conventions

This project follows the [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) specification.

### Format

```
<type>(<scope>): <short summary>

[optional body — wrap at 72 characters]

[optional footer(s): BREAKING CHANGE, Closes #issue]
```

### Types

| Type | When to use |
|---|---|
| `feat` | New feature visible to users or callers |
| `fix` | Bug fix |
| `docs` | Documentation only |
| `chore` | Build process, tooling, dependency updates |
| `refactor` | Code change that neither fixes a bug nor adds a feature |
| `test` | Adding or correcting tests |
| `perf` | Performance improvement |
| `ci` | CI/CD pipeline changes |

### Examples

```
feat(retrieval): add MMR reranking to ChromaDB retriever

fix(api): handle empty query string with 422 rather than 500

chore(deps): upgrade langchain to 0.2.14

test(ingestion): add integration test for PDF chunking pipeline

docs(readme): update quickstart for Docker deployment
```

**Rules:**
- Summary line ≤ 72 characters, imperative mood ("add", not "added").
- Reference issues in the footer: `Closes #42`.
- Mark breaking changes: `BREAKING CHANGE: <description>` in the footer.

---

## Pull Request Process

1. **Open a draft PR** against `dev` as soon as you push your branch — this enables early feedback.
2. **Fill out the PR template** completely, including the test plan.
3. **Ensure all checks pass** locally before marking ready for review:
   ```bash
   make lint
   make test
   ```
4. **Request at least one review** before merging.
5. **Squash-merge** into `dev` using a conventional commit message as the merge title.
6. **Update `CHANGELOG.md`** under `[Unreleased]` to reflect your changes.

### PR Checklist

- [ ] Branch targets `dev`, not `main`
- [ ] `make lint` passes with zero warnings
- [ ] `make test` passes with coverage ≥ existing baseline
- [ ] New public functions/classes have docstrings
- [ ] `CHANGELOG.md` updated under `[Unreleased]`
- [ ] No secrets, credentials, or `.env` files committed

---

## Code Quality Standards

All code must pass the following gates (enforced by pre-commit and CI):

| Tool | What it checks |
|---|---|
| **Ruff** | Style, imports, common bug patterns (E, F, I, UP, B, SIM) |
| **Mypy** | Static type correctness (`strict` mode) |
| **Black** | Deterministic formatting (line length 88) |
| **isort** | Import ordering |

Run all checks in one command:

```bash
make lint
```

### Key conventions

- **Type annotations are mandatory** on all function signatures.
- **Pydantic models** for all API request/response schemas and configuration.
- **`structlog`** for all application logging — no bare `print()` or `logging.basicConfig()`.
- **No wildcard imports** (`from module import *`).
- **No mutable default arguments**.

---

## Testing Requirements

Tests live in `tests/` and mirror the `src/` package structure.

```
tests/
├── unit/         # Pure logic, no I/O — fast, no fixtures required
├── integration/  # Real ChromaDB, real file I/O, no external APIs
└── e2e/          # Full API stack, may hit mocked LLM endpoints
```

```bash
make test          # run full suite with coverage
```

**Standards:**
- Every new public function must have at least one unit test.
- Integration tests must not call external LLM APIs — use `pytest-mock` to stub the client.
- Minimum coverage target: **80 %** on `src/`. CI will fail below this threshold.
- Use `pytest.mark.asyncio` for async tests; `asyncio_mode = "auto"` is already configured.

---

## Changelog

Update `CHANGELOG.md` with every PR under the `[Unreleased]` section using one of:

```markdown
### Added
### Changed
### Deprecated
### Removed
### Fixed
### Security
```

Do not create a new version entry — that is handled during the release process.
