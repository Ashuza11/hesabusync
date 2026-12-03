# Business rules

## Status and conventions

These rules combine confirmed project requirements with explicitly labelled
working assumptions. Unresolved questions must be answered before affected
Milestone 1 behavior is finalized.

Working sign convention:

- Positive customer balance: customer owes the vendor.
- Zero: settled.
- Negative customer balance: customer has credit with the vendor.

## Authoritative balance

For each customer and currency:

```text
closing balance = verified opening balance
                + confirmed sales
                - verified payments
                + approved signed adjustments
```

Balances in different currencies are never combined without an explicit,
authorized exchange transaction.

## Money and pricing

- Use integer minor units or `Decimal`, never binary floating point.
- A fulfilment requires a verified price applicable to the vendor, customer,
  product, quantity, currency, and effective time.
- Missing or ambiguous prices block financial posting.
- Price rounding and whether price is fixed at order or fulfilment time remain
  unresolved business decisions.

## Orders and fulfilments

- Creating, accepting, rejecting, cancelling, or leaving an order unanswered does
  not affect the ledger.
- Only verified delivered quantity creates a sale posting.
- Partial fulfilment posts only its verified quantity and leaves the remainder
  pending or explicitly cancelled.
- A cancelled unfulfilled quantity has no ledger effect.
- Reversing a previously verified fulfilment requires a compensating entry; its
  original audit history remains intact.

Initial planned order states:

```text
received -> accepted -> partially_fulfilled -> fulfilled
    |          |                 |
    +------> rejected            +-> cancelled_remaining
               |
               +-> cancelled
```

“Unanswered” is an operational condition on a received order, not a financial
state. Its exact timeout remains unresolved.

## Payments

- A payment claim records an assertion and evidence but has no ledger effect.
- A payment posts only after independent verification by an authorized actor or
  trusted verification integration.
- A screenshot is supporting evidence, not independent verification.
- Duplicate provider references must not create duplicate payment postings.
- The exact reference uniqueness scope must be defined per provider and vendor
  account.
- Advance payments are allowed and result in a negative customer balance.
- Third-party payer attribution, refunds, chargebacks, and provider fees require
  explicit rules before implementation.

## Balance declarations and reconciliation

- A customer-declared balance is a dated claim with source evidence.
- It never replaces or directly adjusts the ledger balance.
- Reconciliation compares the declaration with the authoritative balance for the
  same customer, currency, and effective time.
- Declaration timing relative to an order must remain `unknown` unless context or
  a confirmed business rule establishes it.

## Ledger and corrections

- Ledger entries are immutable, signed, currency-specific, and linked to their
  source business event.
- Every posting has a vendor, customer, posting type, amount, currency, effective
  time, recorded time, actor, and idempotency key.
- Corrections use reversals or separately approved signed adjustments.
- Arbitrary balance assignment and unrestricted SQL are forbidden.
- Replaying an event must return the prior result or safely do nothing; it must not
  create another financial effect.

## Tenant isolation and audit

- Every business and financial record belongs to exactly one vendor.
- Customer identifiers are meaningful only within a vendor tenant.
- Reads and writes must enforce vendor scope in application code and database
  constraints.
- Important state transitions, approvals, rejections, and financial actions must
  identify the actor, time, reason, and source evidence.

## Unresolved questions

1. What does an airtime “unit” represent for each operator?
2. How are operator and customer-specific prices determined?
3. Does the normal declared balance refer to before or after a same-message order?
4. When is a price locked, and how are partial quantities rounded?
5. Which source independently verifies each payment provider?
6. How are third-party payments allocated?
7. What is each provider reference's uniqueness scope?
8. How are failed payments, refunds, fees, and chargebacks handled?
9. What evidence verifies opening balances?
10. Which timestamp determines the business reporting day?
