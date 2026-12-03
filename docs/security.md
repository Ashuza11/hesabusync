# Security and privacy

## Data classification

HesabuSync will process commercially sensitive order data, customer identifiers,
conversation content, financial claims, and transaction evidence. Initial
development uses synthetic data only.

Never commit:

- Real customer conversations or financial records.
- Real transaction screenshots or phone numbers.
- API keys, access tokens, webhook secrets, credentials, or `.env` files.
- Unredacted production logs or model traces.

## Initial threat model

| Threat | Initial control |
|---|---|
| Duplicate messages or retries | Source-event and financial-posting idempotency |
| Forged or reused screenshots | Evidence is non-authoritative; verification required |
| Prompt injection | Treat all content as data; allow only typed, authorized tools |
| Hallucinated financial values | Deterministic domain services and database truth |
| Cross-vendor access | Explicit tenant scope plus database constraints and tests |
| Arbitrary financial edits | Append-only ledger, approvals, reversals, audit trail |
| Secret leakage | Environment-based secrets, redaction, ignored local files |
| Unbounded agent behavior | Tool allowlists, execution budgets, stopping conditions |
| Replay after failure | Atomic transactions and idempotency records |

## Prototype controls

- Use least privilege at every application boundary.
- Validate inputs with typed schemas before domain execution.
- Do not expose unrestricted SQL or shell execution to model-selected tools.
- Redact sensitive values from logs and disable sensitive AI tracing by default.
- Preserve actor, tenant, time, reason, and source for important actions.
- Test negative authorization paths and tenant isolation.

## Controls required before real data

- Documented vendor and customer data authority.
- Review of applicable Congolese privacy requirements and Meta terms.
- Encryption in transit and at rest.
- Authentication, role-based authorization, and tested tenant isolation.
- Secrets management and credential rotation.
- Retention, export, deletion, backup, and incident-response procedures.
- External AI provider review covering processing location, retention, training use,
  and confidentiality.
- Consent and opt-out controls for allowed outbound communications.

## Reporting vulnerabilities

Do not place secrets or private customer information in public issues. Until a
private security contact is configured, report suspected vulnerabilities directly
to the repository owner through an agreed private channel.
