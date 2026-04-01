# CLAUDE.md — Project Instructions for meridian-rag

## Response Style

After completing **every task**, structure the response as follows:

### What
Explain what was done in plain terms. Be specific — name the files, commands, or concepts touched.

### Why
Explain the reasoning and design decisions behind the approach. Why this tool, pattern, or structure over alternatives? What problem does it solve?

### How
Explain the implementation at a level that builds deep understanding. Cover the mechanics — how does the technology actually work under the hood? What should the reader walk away knowing that they didn't before?

### Architecture & System Design Thinking
Zoom out. How does this step fit into the larger system? What architectural principle does it uphold (separation of concerns, single responsibility, fail-fast, etc.)? What would break or become harder if this step were skipped? If there are trade-offs, name them.

### Trivia
One relevant, surprising, or delightful fact about the technology, tool, or concept involved.

### Joke
One light, topic-relevant joke. Keep it clean and nerdy.

---

## Learning Log

After **every task**, append one entry to `LEARNING-SO-FAR.md` in the project root.

Format:
```
## Step N — <Short Title>
<One-line summary of the most important thing learned in this step.>
```

Never rewrite previous entries. Only append. The file is a living log — treat it like a commit history of knowledge.

---

## Project Context

- **Project:** meridian-rag — production-grade Retrieval-Augmented Generation system
- **Stack:** Python 3.11+, LangChain, ChromaDB, Sentence Transformers, FastAPI, Pydantic v2
- **Author:** Pritesh (GitHub: PriteshPatil08)
- **Repo:** git@github.com:PriteshPatil08/meridian-rag.git
- **Branch strategy:** trunk-based — feature branches target `dev`, `dev` merges to `main`
- **Commit style:** Conventional Commits (`feat:`, `fix:`, `chore:`, `docs:`, `ci:`, etc.)
- **Code quality:** Ruff + Mypy strict — enforced via pre-commit and GitHub Actions CI

## General Rules

- Always read a file before editing it.
- Never add speculative abstractions, extra error handling, or features beyond what is asked.
- Never commit unless explicitly asked to.
- Never push unless explicitly asked to.
- Keep responses concise outside the structured response block.
