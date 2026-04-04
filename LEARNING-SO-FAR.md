# Learning So Far — meridian-rag

A living log. One line per step. Never edited, only appended.

---

## Step 1 — Project Scaffold
A well-defined directory structure (`src/`, `tests/`, `configs/`, `data/`, `docs/`, `notebooks/`, `scripts/`) is not just organisation — it encodes the architecture of the system before a single line of code is written.

## Step 2 — pyproject.toml
`pyproject.toml` is the single source of truth for Python packaging — it replaces `setup.py`, `setup.cfg`, and `requirements.txt` in one file, with dependency groups (`dev`, `test`, `prod`) that map directly to deployment environments.

## Step 3 — Pre-commit Hooks
Pre-commit hooks enforce quality at the earliest possible moment (before a commit is even created), making CI a safety net rather than the first line of defence.

## Step 4 — .gitignore
`.gitignore` is a contract that says "these files are environment-specific, not project-specific" — without it, secrets, compiled artefacts, and local state pollute the shared history.

## Step 5 — Makefile
A `Makefile` is a project's executable documentation — `make install` is always correct regardless of who runs it, eliminating "works on my machine" onboarding failures.

## Step 6 — README.md
A README is the front door of a project; the architecture diagram is the floor plan — together they let a new engineer understand the system before touching a single file.

## Step 7 — CHANGELOG.md & CONTRIBUTING.md
`CHANGELOG.md` answers "what changed and when"; `CONTRIBUTING.md` answers "how do I join" — together they make a project feel like a product, not a personal script.

## Step 8 — GitHub Actions CI
CI pipelines enforce the same quality gates on every machine in the world — a lint+test gate on every push means "it merged" is a stronger signal than "it compiles locally".

## Step 9 — CLAUDE.md & LEARNING-SO-FAR.md
`CLAUDE.md` is the instruction set for your AI collaborator — writing it forces you to articulate the rules of your project explicitly, which is valuable even without AI tooling.

## Step 10 — GitHub Actions CI Pipeline
CI pipelines are not a luxury — they are the immune system of a codebase; without them, bad code merges silently and compounds into technical debt.

## Step 11 — python-dotenv & .env.example
`.env.example` is a self-documenting contract of every secret and config knob the system needs — it lets any developer onboard without asking "what env vars do I need?"

## Step 12 — Pydantic Settings Config
`pydantic-settings` turns raw environment strings into a fully typed, validated, singleton config object — catching misconfiguration at startup rather than mid-request.
