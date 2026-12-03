# Project progress

## Current milestone

**Milestone 0 — Repository discovery and business requirements**

The initial repository foundation has been prepared. Business workflow questions
remain intentionally unresolved until the next requirements discussion.

## Completed

- Assessed the initially empty local workspace and empty GitHub remote.
- Initialized the repository on branch `main` and configured the supplied origin.
- Established Python packaging, dependency groups, formatting, linting, and test
  configuration.
- Documented initial requirements, financial rules, architecture, security,
  evaluation strategy, roadmap, decisions, and one synthetic scenario.
- Added concise repository instructions and a package import smoke test.

## Current implementation

- `hesabusync` Python package containing version metadata only.
- No domain entities, accounting engine, persistence, API, UI, AI, or external
  integration is implemented.

## Pending Milestone 0 work

- Interview the vendor and resolve the accounting questions in
  `business_rules.md`.
- Review and approve the terminology and sign conventions.
- Complete the learner balance-calculation exercise.
- Refine requirements and scenario outcomes using confirmed business practices.
- Approve Milestone 0 acceptance criteria before starting Milestone 1.

## Blockers

- Unit-to-price conversion and price-lock timing are not confirmed.
- Declared-balance timing is not confirmed.
- Payment verification and reference uniqueness rules are not confirmed.
- Opening-balance evidence, third-party payments, reversals, fees, and reporting
  cut-off rules are not confirmed.

## Verification

Executed on 2026-12-03 with Python 3.10.12:

- `uv lock --check`: passed; 24 packages resolved.
- `ruff check .`: passed.
- `ruff format --check .`: passed; 15 files already formatted.
- `pytest`: passed; 1 package smoke test collected and passed.
- `uv build --offline`: passed; source distribution and wheel built in `/tmp`.

No accounting behavior has been tested because it does not exist yet. The current
test verifies only that the installed package exposes its initial version.

## Important files

- `README.md`: project overview and local setup.
- `AGENTS.md`: repository-specific agent instructions.
- `docs/business_rules.md`: financial invariants and open questions.
- `docs/requirements.md`: scoped requirements and acceptance criteria.
- `docs/architecture.md`: boundaries and dependency direction.
- `docs/roadmap.md`: milestone sequence and gates.
- `docs/synthetic_scenarios.md`: expected deterministic outcomes.

## Next recommended action

Conduct the focused business-rules interview, update the documents with confirmed
answers, and obtain explicit approval to begin the first Milestone 1 domain slice.
