# Development roadmap

Each milestone must produce a working, demonstrable, and tested increment. Moving
to the next milestone requires explicit user approval.

## Milestone 0 — Foundation and requirements (current)

Deliverables:

- Repository, packaging, and quality-tool foundation.
- Requirements, terminology, business rules, risk assessment, architecture, and
  roadmap.
- Synthetic conversations with deterministic expected outcomes.
- Confirmed answers to accounting questions.

Exit criteria:

- Stakeholder reviews sign convention, pricing, declaration timing, verification,
  corrections, and reporting rules.
- Requirements clearly separate confirmed decisions from assumptions.
- Milestone 1 acceptance criteria are approved.

## Milestone 1 — Deterministic accounting engine

Build and test money values, vendors, customers, products, prices, orders,
fulfilments, claims, verified payments, ledger entries, reconciliation, and daily
aggregation without AI.

Gate: all financial, duplicate-prevention, isolation, and authorization tests pass.

## Milestone 2 — Local WhatsApp simulator

Add SQLite persistence, application services, a Streamlit conversation simulator,
manual approvals, audit inspection, and deterministic reporting.

Gate: all initial prototype acceptance criteria work locally without external
services.

## Milestone 3 — Multilingual structured extraction

Add provider-independent typed extraction for French, Kingwana, Kiswahili,
English, and code-switched messages, including ambiguity and multiple events.

Gate: offline mock tests pass and held-out evaluation results are reported.

## Milestone 4 — Screenshot evidence extraction

Evaluate OCR, vision models, and hybrid approaches using synthetic airtime and
mobile-money screenshots. Evidence remains unverified until separately approved.

## Milestone 5 — First controlled AI agent

Implement one native Python tool-calling loop with read-only business tools,
budgets, stopping conditions, permissions, validation, and mock-model tests.

## Milestone 6 — Framework and durable workflow evaluation

Compare the native agent with the OpenAI Agents SDK. Add LangGraph only if durable
state, interrupts, or workflow resumption justify its complexity.

## Milestone 7 — Reporting and notification simulation

Add persistent, timezone-aware, idempotent 20:00 reports and approval-gated
customer message drafts inside the simulator.

## Milestone 8 — Official WhatsApp integration

Verify current Meta policy and eligibility, then add secure Cloud API webhooks,
media retrieval, deduplication, status tracking, and controlled outbound messages
using a test number.

## Milestone 9 — Shadow-mode pilot and evaluation

Compare proposed events and reports against one consenting vendor's manually
verified records. Maintain a held-out evaluation set and investigate failures.

## Milestone 10 — Production readiness

Add PostgreSQL, production authentication and authorization, hardened tenant
isolation, background jobs, secure storage, observability, privacy controls,
backup and recovery, deployment, and tested operational security.
