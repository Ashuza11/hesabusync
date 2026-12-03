# Evaluation strategy

## Principle

Evaluation is part of each milestone. Passing tests demonstrates behavior on the
tested cases; it is not proof of universal financial or AI safety.

## Evaluation categories

| Category | Initial method | Introduced |
|---|---|---|
| Financial logic | Deterministic unit and scenario tests | Milestone 1 |
| Persistence and isolation | Integration and constraint tests | Milestone 1 |
| End-to-end prototype | Synthetic workflow tests | Milestone 2 |
| Text extraction | Held-out multilingual labelled examples | Milestone 3 |
| Multimodal extraction | Synthetic screenshot benchmark | Milestone 4 |
| Tool selection and agent loop | Mock-model traces and adversarial tests | Milestone 5 |
| Security | Permission, injection, isolation, and replay tests | Every milestone |
| Pilot operations | Shadow-mode comparison with verified records | Milestone 9 |

## Proposed targets

These targets come from the project requirements and are not measured results:

- Financial calculation tests: 100% passing.
- Duplicate financial posting prevention: 100% passing.
- Cross-vendor isolation: 100% passing.
- Unauthorized financial action prevention: 100% passing.
- Intent classification: at least 95% on the declared held-out set.
- Amount and currency extraction: at least 99%.
- Operator and quantity extraction: at least 98%.
- Unanswered-order detection recall: at least 95%.
- Verified pilot ledger agreement before autonomous posting: 100%.
- Manual reconciliation time reduction: at least 50%.

## Dataset discipline

- Use synthetic examples through early milestones.
- Separate development, validation, and held-out evaluation examples.
- Version schemas and dataset metadata.
- Report sample size, language distribution, methodology, exclusions, and failure
  categories with every metric.
- Keep ambiguous and difficult examples; do not improve metrics by silently
  removing them.
- Real data requires documented authorization, privacy review, retention rules,
  and platform-policy review.

## Current results

No product capability has been evaluated yet. Repository tooling checks are
recorded in `docs/progress.md` after they are executed.
