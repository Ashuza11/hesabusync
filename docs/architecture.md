# Architecture

## Status

This document describes the initial architecture approved by the project master
prompt. Components marked as planned do not yet exist.

## Architectural style

HesabuSync begins as a modular monolith with one application, one database, and
one deterministic financial core. This minimizes operational complexity while
preserving boundaries that allow later integrations to be replaced.

```text
WhatsApp adapter (planned)      Local simulator (planned)
             \                    /
              normalized events
                     |
             application services
                     |
       deterministic domain and ledger
                     |
             repository interfaces
                     |
         SQLite -> PostgreSQL (planned)
```

LLM extraction and agent orchestration will be application adapters. They may
propose typed events or invoke explicitly authorized tools, but they may not post
arbitrary ledger entries or execute unrestricted database queries.

## Module responsibilities

| Module | Responsibility |
|---|---|
| `domain` | Money, currencies, entities, state transitions, pricing, ledger invariants |
| `application` | Use cases, authorization, idempotency coordination, transaction boundaries |
| `persistence` | SQLAlchemy mappings, repositories, database constraints, migrations |
| `integrations` | WhatsApp, media, schedulers, and other external adapters |
| `ai` | Replaceable extraction providers and evaluation-aware schemas |
| `api` / `ui` | FastAPI and local simulator entry points when introduced |

Only the package root currently exists. Submodules will be added when their first
tested behavior is implemented.

## Dependency rules

- Domain code imports only the Python standard library and domain-owned types.
- Application code depends on the domain and abstract ports.
- Persistence and external integrations implement application ports.
- Interfaces call application services; they do not contain accounting rules.
- Provider SDK types do not cross into the domain.
- Vendor identity is explicit at every storage and application boundary.

## Event processing boundary

The planned processing pipeline is:

1. Validate and normalize an incoming event.
2. Deduplicate the source event.
3. Persist immutable source evidence.
4. Produce proposed business events through rules, manual input, or later AI.
5. Validate permissions, business state, prices, and idempotency.
6. Request human approval where required.
7. Execute the use case atomically.
8. Persist domain changes, ledger postings, and audit records.
9. Derive queries and reports from authoritative records.

## Transaction boundaries

A financial use case must atomically persist its state transition, ledger entry,
idempotency record, and audit record. Failed transactions must leave none of those
partially committed.

## Technology timing

- Milestone 1: pure Python domain followed by SQLite and SQLAlchemy integration.
- Milestone 2: Streamlit local simulator.
- Milestone 3: provider-independent multilingual extraction.
- Milestone 5: one bounded native tool-calling agent.
- Milestone 8: official Meta WhatsApp Cloud API adapter.
- Milestone 10: PostgreSQL and production controls.
