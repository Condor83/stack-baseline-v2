# Stack Baseline v2

Stack Baseline v2 is a compact research playground for building an explainable crypto portfolio backend. The goal of PRD-1 is to stand up the foundational scaffolding: package boundaries, typed schemas, an interactive CLI, and a deterministic SQLite store. Each subsequent PRD will layer in real integrations, but the focus here is clarity and testability so downstream LLM agents can reason about the project with minimal context switching.

The repository targets Python 3.11+. Tooling centers on Poetry for dependency management, Typer + Rich for ergonomics, Httpx for async network IO, and Pydantic for schema contracts. SQLite lives in `data/portfolio.db` and is accessed through a tiny helper that guarantees `CREATE TABLE IF NOT EXISTS` semantics. msgpack-backed caches and more complex analytics will arrive in later iterations.

## Getting started

1. Install Poetry (`pip install poetry`).
2. Create a virtualenv and install dependencies: `poetry install`.
3. Copy `.env.example` to `.env` and populate API keys or leave blanks for local exploration.
4. Run the CLI: `poetry run portfolio`.
5. Execute tests: `pytest` (or `poetry run pytest`).

The CLI exposes stub flows for ingest, classification, cost basis, ledger, and metrics. Menu navigation supports arrow keys or number shortcuts and keeps the focus on rapid prototyping of orchestrations. Stubs are intentionally simple and log via Rich so the control flow is easy to trace.

The codebase enforces strict size caps (=300 LOC per module, 900 LOC per package) and keeps all cross-package contracts in `/schemas` with generated JSON Schema artifacts. The design diagram lives in `ARCHITECTURE.md` and mirrors the ingest?classify?price?ledger?metrics pipeline that will power analytics dashboards and LLM copilots in later milestones.
