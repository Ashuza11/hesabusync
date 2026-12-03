# Contributing to HesabuSync

HesabuSync is being developed incrementally as both a product and an AI-agent
engineering learning project.

## Local setup

```bash
uv sync --all-groups
uv run ruff check .
uv run ruff format --check .
uv run pytest
```

## Change workflow

1. Read `AGENTS.md`, `docs/progress.md`, and the relevant business rules.
2. Define acceptance criteria before implementation.
3. Add tests for the intended behavior and important failure modes.
4. Implement the smallest change that satisfies the criteria.
5. Run the configured checks and inspect the complete diff.
6. Update documentation and progress when behavior or project state changes.
7. Use the configured commit skill before staging, committing, or pushing.

Only synthetic business and customer data may be committed.
