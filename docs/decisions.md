# Engineering decisions

This is a lightweight decision log. Decisions describe current direction, not
functionality that has already been implemented.

## D-001: Begin with a modular monolith

- **Status:** Accepted by project requirements
- **Context:** The first prototype needs deterministic accounting, a local UI, and
  later external adapters without production-scale operational overhead.
- **Decision:** Use one Python application with explicit domain, application,
  persistence, AI, and integration boundaries.
- **Alternatives:** Microservices, event-streaming platform, multiple agents.
- **Rationale:** A monolith is easier to test, run locally, and reason about while
  still allowing clean boundaries.
- **Trade-off:** Internal module discipline must be enforced without network
  boundaries.
- **Revisit when:** Independent scaling, deployment, ownership, or failure-isolation
  requirements are demonstrated.

## D-002: Keep financial logic deterministic

- **Status:** Accepted by project requirements
- **Context:** Language understanding is probabilistic; financial balances must be
  reproducible and auditable.
- **Decision:** Use typed LLM outputs only as proposed events. Deterministic Python
  services validate and execute all financial behavior.
- **Alternatives:** Model-generated calculations or direct model database access.
- **Rationale:** Determinism enables independent testing, traceability, and strict
  authorization.
- **Trade-off:** More explicit domain modeling and validation code is required.
- **Revisit when:** Do not revisit the core separation; only implementation details
  may change.

## D-003: Use an append-only, multi-currency ledger

- **Status:** Accepted in principle; detailed schema pending Milestone 1
- **Context:** Directly editing balances loses provenance and makes corrections
  difficult to audit.
- **Decision:** Derive balances from immutable, signed entries separated by
  currency. Correct errors through reversals or adjustments.
- **Alternatives:** Mutable balance columns or recalculation solely from operational
  tables.
- **Rationale:** Ledger entries provide an auditable financial source of truth.
- **Trade-off:** Posting and reconciliation constraints require careful design.
- **Revisit when:** The Milestone 1 model reveals a simpler design that preserves
  the same invariants.

## D-004: Support Python 3.10 initially

- **Status:** Accepted for repository bootstrap
- **Context:** Python 3.10 is installed in the current development environment.
- **Decision:** Set the package minimum and Ruff target to Python 3.10.
- **Alternatives:** Require Python 3.11 or 3.12 immediately.
- **Rationale:** This makes the initial project runnable without changing the local
  interpreter while retaining modern typing and language features.
- **Trade-off:** Some newer standard-library features are unavailable.
- **Revisit when:** Deployment requirements are selected or the development
  environment is upgraded.
