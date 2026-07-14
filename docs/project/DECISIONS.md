# Decisions

This file records project decisions that affect architecture, scope, workflow, security, cost, or long-term maintainability.

Use newest decisions first.

Decision status values:

- Proposed
- Accepted
- Superseded
- Rejected

## Decision Log Policy

A new entry in `DECISIONS.md` is REQUIRED when a change:

1. Modifies any architecture document, including:
   - `docs/engineering/ARCHITECTURE.md`
   - `frontend/ARCHITECTURE.md`
   - `backend/ARCHITECTURE.md`
   - `infra/ARCHITECTURE.md`

2. Modifies agent operating rules, including:
   - `AGENTS.md`
   - Any subtree-specific `AGENTS.md`

3. Materially modifies `docs/product/CAPABILITIES.md` or `docs/product/BUSINESS_RULES.md`.

4. Intentionally deviates from a `SHOULD`, `SHOULD NOT`, `RECOMMENDED`, or `NOT RECOMMENDED` directive.

5. Introduces, removes, or materially changes a significant:
   - Product capability
   - Security constraint
   - Deployment model
   - Data flow
   - Model-provider strategy
   - Persistence strategy
   - Authentication or authorisation behaviour
   - Cost-control mechanism
   - Evaluation methodology

A decision entry is NOT REQUIRED for ordinary implementation details that remain within existing documented architecture and capabilities.

If a change violates a `MUST` or `MUST NOT` directive, the architecture document itself must be changed with explicit approval. That change also requires a decision entry.

Architecture and agent-rule changes should usually update `DECISIONS.md` in the same patch.

## Entry Format

```md
## D-0000 — Decision title

Date: YYYY-MM-DD  
Status: Accepted  
Area: Backend | Frontend | Infra | AI | Security | Workflow | Scope

### Decision

One or two sentences.

### Context

What forced this decision?

### Rationale

Why this option over alternatives?

### Consequences

- What becomes easier, harder, excluded, or required?

### Directive Deviation

Only include this section when intentionally deviating from a SHOULD, SHOULD NOT, RECOMMENDED, or NOT RECOMMENDED directive.

Previous directive:

> Quoted directive.

Reason:

Brief explanation.

### Related

- Relevant docs, PRs, issues, or files
```

## D-0015 — Use Metadata-Only Local Evaluation Logs

Date: 2026-07-14  
Status: Accepted  
Area: AI

### Decision

Record analysis metadata and compact result summaries in a local JSONL evaluation log during development.

### Context

Day 3 needs evaluation foundations that make latency, cost, token usage, model profile behaviour, and result shape easy to inspect without adding account features or durable product history.

### Rationale

A metadata-only JSONL log supports portfolio evaluation and later model comparison while avoiding image persistence, user history, database setup, and privacy scope expansion.

### Consequences

- Local runs can append analysis metadata to `backend/.run/evaluations.jsonl`.
- Uploaded images and provider secrets are not stored in the evaluation log.
- The log can be disabled with configuration.
- A future production deployment still needs explicit retention, privacy, and storage decisions before adding durable persistence.

### Related

- `backend/src/ingredient_helper/evaluation_log.py`
- `backend/README.md`
- `docs/project/PLAN.md`

## D-0014 — Use uv-Managed Python for the Backend

Date: 2026-07-09  
Status: Accepted  
Area: Backend

### Decision

Use `uv` to manage the backend Python version and virtual environment.

### Context

The local system Python may not match the backend's intended runtime, and system Python can make setup and troubleshooting inconsistent across machines.

### Rationale

`uv` gives the backend a reproducible local Python environment while keeping setup lightweight.

### Consequences

- Backend commands should run through `uv run` once the backend is scaffolded.
- `backend/pyproject.toml` should declare the supported Python version range.
- The backend should not rely on system Python for normal local development, tests, or run commands.

### Related

- `backend/ARCHITECTURE.md`
- `backend/README.md`

## D-0013 — Organize Canonical Docs by Product, Project, and Engineering

Date: 2026-07-09  
Status: Accepted  
Area: Workflow

### Decision

Move canonical documentation into `docs/product`, `docs/project`, and `docs/engineering`, while keeping root `README.md` and all `AGENTS.md` files in their conventional locations.

### Context

The growing set of root-level markdown files made it harder to see which documents describe product behaviour, project workflow, or engineering constraints.

### Rationale

Grouping canonical docs by purpose makes the repository easier to navigate without adding process weight. Keeping `AGENTS.md` files in place preserves Codex's expected instruction discovery behaviour, and keeping root `README.md` preserves the GitHub entry point.

### Consequences

- Product docs live under `docs/product/`.
- Project workflow docs live under `docs/project/`.
- System-level engineering docs live under `docs/engineering/`.
- Stack-specific architecture files remain beside their stack folders.
- Links and review checklists must use the new paths.

### Related

- `docs/README.md`
- `docs/product/CAPABILITIES.md`
- `docs/product/BUSINESS_RULES.md`
- `docs/product/GLOSSARY.md`
- `docs/project/PLAN.md`
- `docs/project/DECISIONS.md`
- `docs/engineering/ARCHITECTURE.md`

## D-0012 — Add Business Rules, Glossary, and Documentation Map

Date: 2026-07-09  
Status: Accepted  
Area: Workflow

### Decision

Add lightweight business rules, glossary, and documentation map files.

### Context

The project needs enough documentation structure to build, review, and accept work consistently, but it should avoid heavyweight process.

### Rationale

Business rules capture stable product behaviour, the glossary keeps terminology consistent, and the documentation map explains the product/project/engineering split.

### Consequences

- Reviews can check capabilities, business rules, glossary terms, architecture, decisions, and tests explicitly.
- Material business-rule changes require a decision entry.
- A separate `FEATURES.md`, formal spec set, or traceability matrix is still unnecessary.

### Related

- `docs/product/BUSINESS_RULES.md`
- `docs/product/GLOSSARY.md`
- `docs/README.md`
- `README.md`

## D-0011 — Add Lightweight Capabilities and Acceptance Criteria

Date: 2026-07-09  
Status: Accepted  
Area: Workflow

### Decision

Use `docs/product/CAPABILITIES.md` as the lightweight source of product and engineering capabilities, including acceptance criteria.

### Context

The project needs enough structure to build and accept work reliably without introducing heavyweight specification documents.

### Rationale

A single capabilities file gives each implementation slice testable acceptance criteria while avoiding separate feature, functional-spec, and traceability documents.

### Consequences

- Capabilities define what the system is expected to do.
- Acceptance criteria act as the baseline test plan until automated tests exist.
- Material capability changes require a decision entry.
- A separate `FEATURES.md` or formal test plan is not needed yet.

### Related

- `docs/product/CAPABILITIES.md`
- `docs/project/PLAN.md`
- `AGENTS.md`

## D-0010 — Adopt a Lightweight Decision Log

Date: 2026-07-09  
Status: Accepted  
Area: Workflow

### Decision

Use `docs/project/DECISIONS.md` as a lightweight ADR-style log for significant project decisions.

### Context

The project now has architecture, planning, and agent-operation documents. Significant changes need traceability without making every small implementation detail formal.

### Rationale

A terse decision log keeps review history visible and prevents recurring debates about scope, architecture, workflow, and security.

### Consequences

- Architecture and agent-rule changes require decision entries.
- Intentional deviations from SHOULD-level architecture directives require decision entries.
- Ordinary implementation choices do not need decision entries when they stay inside existing constraints.

### Related

- `docs/project/DECISIONS.md`
- `AGENTS.md`
- `docs/project/PLAN.md`

## D-0009 — Use RFC 2119/8174 Language for Architecture Documents

Date: 2026-07-09  
Status: Accepted  
Area: Workflow

### Decision

Write architecture documents using BCP 14 / RFC 2119 / RFC 8174 normative language.

### Context

The architecture documents define constraints that should be reviewable and enforceable.

### Rationale

Normative language makes it easier to distinguish hard constraints from recommendations and optional implementation choices.

### Consequences

- Architecture documents use uppercase terms such as `MUST`, `MUST NOT`, `SHOULD`, and `MAY`.
- Deviating from SHOULD-level directives requires a decision entry.
- Violating MUST-level directives requires explicit architecture change approval.

### Related

- `docs/engineering/ARCHITECTURE.md`
- `frontend/ARCHITECTURE.md`
- `backend/ARCHITECTURE.md`
- `infra/ARCHITECTURE.md`

## D-0008 — Separate Operating Rules, Architecture, Plan, and Decisions

Date: 2026-07-09  
Status: Accepted  
Area: Workflow

### Decision

Use separate files for agent/contributor operating rules, system architecture, build plan, and decision history.

### Context

The project needs clear review surfaces as it grows from planning docs into an implemented AI application.

### Rationale

`AGENTS.md` tells agents how to work, `docs/engineering/ARCHITECTURE.md` states what must remain true, `docs/project/PLAN.md` tracks the current build sequence, and `docs/project/DECISIONS.md` records why significant choices were made.

### Consequences

- Reviews can separately check workflow, architecture, plan fit, and decision history.
- Subdirectory docs can refine local rules without weakening root constraints.

### Related

- `AGENTS.md`
- `docs/engineering/ARCHITECTURE.md`
- `docs/project/PLAN.md`
- `docs/project/DECISIONS.md`

## D-0007 — Use Model Profiles for AI Evaluation

Date: 2026-07-09  
Status: Accepted  
Area: AI

### Decision

Route model integrations through named model profiles.

### Context

The project should support comparing different models on usefulness, latency, cost, schema validity, retry count, and user rating.

### Rationale

Model profiles keep provider details out of route handlers and make cost/performance evaluation possible.

### Consequences

- Backend implementation must include a model-profile abstraction.
- Model-specific settings should be captured in profile records or configuration.
- Future comparison views can reuse the same analysis shape.

### Related

- `docs/engineering/ARCHITECTURE.md`
- `backend/ARCHITECTURE.md`

## D-0006 — Keep Local Models Local-Only

Date: 2026-07-09  
Status: Accepted  
Area: Security

### Decision

Do not expose Ollama, Gemma, or other local model runtimes directly to the internet.

### Context

Local model evaluation is useful during development, but local runtimes are not an internet-facing deployment boundary.

### Rationale

Keeping local runtimes local avoids an unnecessary security risk while preserving local evaluation as a development tool.

### Consequences

- Local model profiles are local-only by default.
- A future remote local-model setup requires an explicitly approved safer architecture.

### Related

- `docs/engineering/ARCHITECTURE.md`
- `infra/ARCHITECTURE.md`

## D-0005 — Exclude Full Registration and Account Auth from Week One

Date: 2026-07-09  
Status: Accepted  
Area: Scope

### Decision

Do not add Cognito, OAuth, email/password auth, magic links, or full registration in week one.

### Context

The first milestone is a photo-to-analysis AI demo, not a multi-user product.

### Rationale

Skipping full auth keeps the first implementation focused on the core AI workflow and avoids unnecessary product surface area.

### Consequences

- Local development can use no auth.
- A public demo may later use a simple shared passcode or gateway-level protection.
- Multi-user accounts remain out of scope until explicitly approved.

### Related

- `docs/project/PLAN.md`
- `docs/engineering/ARCHITECTURE.md`
- `infra/ARCHITECTURE.md`

## D-0004 — Validate Structured Model Outputs in the Backend

Date: 2026-07-09  
Status: Accepted  
Area: AI

### Decision

Model responses must be structured JSON and must validate in the backend before being returned to the frontend.

### Context

The portfolio goal includes structured outputs, schema validation, and reliable display of model results.

### Rationale

Backend validation prevents raw model output from leaking into the UI and gives the project a clear reliability boundary.

### Consequences

- The backend owns schemas and validation.
- Invalid model output must follow an explicit error or retry path.
- The frontend receives validated API data, not provider responses.

### Related

- `docs/engineering/ARCHITECTURE.md`
- `backend/ARCHITECTURE.md`

## D-0003 — Use FastAPI for the Backend

Date: 2026-07-09  
Status: Accepted  
Area: Backend

### Decision

Use Python and FastAPI for the backend API.

### Context

The backend needs a small API layer for health checks, image upload, model calls, schema validation, and metadata.

### Rationale

FastAPI pairs well with Pydantic schemas, quick local development, and future Lambda deployment through Mangum.

### Consequences

- Backend code uses the `ingredient_helper` Python package/import name.
- `uv` should manage Python and the backend virtual environment.
- Future serverless deployment can target FastAPI via Mangum.

### Related

- `backend/README.md`
- `backend/ARCHITECTURE.md`

## D-0002 — Use a Polyglot Monorepo

Date: 2026-07-09  
Status: Accepted  
Area: Workflow

### Decision

Use one repository with separate `frontend/`, `backend/`, and `infra/` areas.

### Context

The project has a browser frontend, Python API backend, and possible future cloud infrastructure.

### Rationale

A small monorepo keeps the portfolio project easy to review while preserving clear stack boundaries.

### Consequences

- Frontend and backend remain separate applications.
- Stack-specific docs live in their respective subdirectories.
- Shared project planning and architecture docs live at the root.

### Related

- `README.md`
- `frontend/README.md`
- `backend/README.md`
- `infra/README.md`

## D-0001 — Build a Mobile-First PWA, Not a Native App

Date: 2026-07-09  
Status: Accepted  
Area: Frontend

### Decision

Build Ingredient Helper as a mobile-first web app using React, Vite, and Tailwind, with PWA support after the core flow works.

### Context

The user should be able to use a phone browser to take or select a product photo and receive a useful ingredient explanation.

### Rationale

A mobile web app gives a fast portfolio-friendly development loop and avoids native app, App Store, and Play Store complexity.

### Consequences

- The first version is not a native mobile app.
- App Store and Play Store work is out of scope.
- PWA installation can be considered after the upload/result flow works.

### Related

- `README.md`
- `frontend/README.md`
- `frontend/ARCHITECTURE.md`
