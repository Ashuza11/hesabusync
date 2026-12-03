# Business and product requirements

## Problem statement

Telecom airtime vendors conduct orders, fulfilments, payment discussions, and
balance reconciliation through multilingual WhatsApp conversations. The current
manual process is slow, difficult to audit, and vulnerable to omissions,
duplicates, and calculation errors.

HesabuSync must preserve those familiar communication patterns while converting
business events into verified, vendor-isolated, and auditable records.

## Actors

- **Vendor owner:** owns a tenant and authorizes sensitive actions.
- **Vendor operator:** processes orders, verifies evidence, and reviews exceptions
  within granted permissions.
- **Customer:** places orders, makes claims, sends evidence, and requests balances.
- **System:** validates, records, reconciles, reports, and later proposes actions.
- **External provider:** WhatsApp or payment/operator system integrated through a
  constrained adapter in a later milestone.

## Confirmed requirements

### Orders and fulfilment

- Record airtime orders without immediately changing balances.
- Support unanswered, pending, partially fulfilled, fulfilled, cancelled, and
  rejected outcomes.
- Allow several verified fulfilments against one order.
- Post only the quantity actually delivered using an applicable verified price.

### Payments

- Record multiple payment claims and supporting evidence.
- Keep claimed and verified payment states distinct.
- Prevent duplicate payment postings through idempotency and constraints.
- Support partial payments, multiple payments, advance payments, and customer
  credit balances.

### Accounting and reconciliation

- Establish verified opening balances.
- Maintain separate balances per currency.
- Calculate balances using deterministic services.
- Compare customer declarations with authoritative balances without overwriting
  the ledger.
- Preserve corrections through reversals or approved adjustments.
- Generate deterministic daily summaries from authoritative records.

### Audit, security, and operations

- Scope every record and operation to a vendor.
- Preserve source evidence and actor-attributed audit records.
- Replay normalized events without duplicate financial effects.
- Use synthetic data during initial development.
- Require human authorization for uncertain or sensitive actions.

## Initial prototype scope

The first local prototype must allow a user to:

1. Create a vendor and customers.
2. Set verified opening balances.
3. Define airtime products and prices.
4. Create orders and confirm partial or complete fulfilments.
5. Record multiple payment claims and verify individual payments.
6. Detect duplicate payment references.
7. Calculate customer balances by currency.
8. reconcile declarations against authoritative balances.
9. Identify unanswered and pending orders.
10. Generate a daily activity summary.
11. Inspect evidence and audit records.
12. Run automated tests locally.

## Out of scope for the first prototype

- Real WhatsApp connectivity or automatic outbound messages.
- External or paid AI services.
- Screenshot OCR or vision extraction.
- Autonomous financial posting.
- Currency conversion.
- Production customer data.
- Microservices, Kubernetes, Redis, vector databases, RAG, MCP, or multi-agent
  orchestration.
- Production authentication, multi-vendor onboarding, and cloud deployment.

## Milestone 1 acceptance criteria

- Financial calculations, duplicate prevention, currency separation, state
  transitions, and authorization rules have comprehensive deterministic tests.
- Orders have no financial effect before verified fulfilment.
- Partial fulfilment posts exactly the verified delivered amount.
- Payment claims have no financial effect before verification.
- Replaying a fulfilment or payment verification cannot post twice.
- Missing prices block posting with a typed domain error.
- Advance payments and customer credit balances calculate correctly.
- Corrections are traceable and preserve original entries.
- Cross-vendor access is rejected.
- Daily totals reconcile exactly to ledger postings.
- All configured tests and static checks pass.

## Assumptions pending confirmation

- Positive balance represents customer debt; negative balance represents credit.
- Price is selected when a fulfilment is verified.
- One transaction reference can be unique within a vendor/provider account scope.
- Vendor timezone determines the daily reporting period.
- “Unanswered” is an operational flag derived from order state and elapsed time.

The unresolved questions in `business_rules.md` must be answered before affected
behavior is treated as final.
