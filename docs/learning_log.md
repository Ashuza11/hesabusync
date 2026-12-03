# Learning log

## Milestone 0

### Concepts introduced

- Separation of probabilistic language understanding from deterministic financial
  execution.
- Ledger-derived balances and compensating corrections.
- Claims versus verified financial facts.
- Idempotency as protection against event replay and duplicate posting.
- Tenant isolation as a domain and persistence invariant.
- Modular-monolith dependency boundaries.

### Practical exercise: balance calculation contract

Status: pending learner attempt.

Design a pure `calculate_balance` function with `Money` and `LedgerEntry` value
objects. It must reject mixed currencies and duplicate idempotency keys, include
only posted entries, and calculate `54,800 CDF` for Scenario S-001 in
`synthetic_scenarios.md`.

### Questions for review

1. Why must a payment claim and a verified payment be different records?
2. Why is a reversal safer than editing the original ledger entry?
3. At which boundaries must vendor identity be checked?

### Further practice

- Define price-locking and rounding rules after the vendor workflow interview.
- Model order and fulfilment states without placing financial calculations inside
  UI or persistence code.
