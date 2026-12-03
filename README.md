# HesabuSync

**Every transaction. Every order. Every balance.**

HesabuSync is a WhatsApp-native intelligent business operations platform for
telecom airtime vendors in the Democratic Republic of the Congo. Its goal is to
turn multilingual conversations and transaction evidence into traceable orders,
verified financial records, reconciliations, and daily reports.

The project is also a practical learning programme for reliable AI-agent
engineering. Development intentionally begins with deterministic accounting and
human-controlled workflows before language models or autonomous actions are
introduced.

## Development status

HesabuSync is in **Milestone 0: repository foundation and business requirements**.

Currently available:

- Repository conventions and local Python tooling.
- Initial requirements, business rules, architecture, security, and evaluation
  documentation.
- A synthetic end-to-end accounting scenario.
- An import smoke test for the Python package.

Not yet implemented:

- Accounting entities or ledger services.
- Database persistence, APIs, or user interfaces.
- WhatsApp, OCR, LLM, or agent integrations.
- Production authentication, deployment, or real customer data processing.

See [project progress](docs/progress.md) and the [roadmap](docs/roadmap.md) for the
authoritative state.

## Engineering principles

- The language model may interpret language and propose authorized actions, but it
  is never the accounting engine.
- Deterministic services perform pricing, validation, ledger posting,
  reconciliation, and reporting.
- The database is the financial source of truth.
- Orders affect balances only after verified fulfilment.
- Payment claims affect balances only after independent verification.
- Customer-declared balances and screenshots are evidence, not authoritative
  financial records.
- Financial records are vendor-scoped, idempotent, currency-specific, and
  auditable.
- Missing information remains unknown; it is never invented.

## Planned architecture

The target product architecture is a modular Python monolith:

![HesabuSync target architecture](docs/assets/architecture.svg)

The diagram shows the target components, which will be introduced incrementally.
The current milestone remains a local deterministic foundation using SQLite;
PostgreSQL and AI orchestration are planned for later milestones.

AI extraction, WhatsApp, and UI components will be adapters around this core.
They must not own financial logic. See [architecture](docs/architecture.md) for
the boundaries and dependency rules.

## Requirements

- Python 3.10 or newer
- [`uv`](https://docs.astral.sh/uv/)
- Git

No paid service, GPU, WhatsApp account, or AI API is required at the current
milestone.

## Setup

```bash
git clone https://github.com/Ashuza11/hesabusync.git
cd hesabusync
uv sync --all-groups
```

Run the checks:

```bash
uv run ruff check .
uv run ruff format --check .
uv run pytest
```

The repository does not yet expose a runnable application. Application commands
will be documented only after the corresponding prototype exists.

## Dependency policy

The initial environment includes only packages needed for the upcoming
deterministic foundation:

- **Pydantic** for typed boundary validation.
- **SQLAlchemy** for database mapping and explicit transaction handling.
- **Alembic** for reproducible schema migrations.
- **Pytest** and **pytest-cov** for verification.
- **Ruff** for linting and formatting.

FastAPI, Streamlit, LLM SDKs, agent frameworks, and WhatsApp clients are deferred
until a milestone demonstrates their need. New dependencies must have a stated
purpose, alternatives, and maintenance cost.

## Documentation

- [Requirements](docs/requirements.md)
- [Business rules](docs/business_rules.md)
- [Architecture](docs/architecture.md)
- [Roadmap](docs/roadmap.md)
- [Decisions](docs/decisions.md)
- [Security](docs/security.md)
- [Evaluation](docs/evaluation.md)
- [Learning log](docs/learning_log.md)
- [Synthetic scenarios](docs/synthetic_scenarios.md)
- [Progress](docs/progress.md)

## Data and privacy

Only synthetic data may be used during initial development. Do not commit real
customer conversations, transaction screenshots, credentials, phone numbers, or
financial records. See [security](docs/security.md) for the initial threat model.

## License

No open-source license has been selected. Until the owner chooses and adds a
license, the repository should be treated as all rights reserved.
