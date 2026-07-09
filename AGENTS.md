# Repository Instructions

These instructions apply to the whole repository. Subdirectory `AGENTS.md` files may add local rules, but they must not weaken or contradict this file.

Before changing architecture or files in a subtree, read:

1. This root `AGENTS.md`
2. `docs/product/CAPABILITIES.md`
3. `docs/product/BUSINESS_RULES.md`
4. `docs/product/GLOSSARY.md`
5. `docs/engineering/ARCHITECTURE.md`
6. `docs/project/DECISIONS.md`
7. The nearest subtree `AGENTS.md`, if present
8. The nearest subtree `ARCHITECTURE.md`, if present

Before making architectural changes, read `docs/engineering/ARCHITECTURE.md`. Do not violate its constraints without explicit approval. If a change requires a decision entry under `docs/project/DECISIONS.md`, update the decision log in the same patch unless explicitly instructed otherwise.

## Project Purpose

Ingredient Helper is a mobile-first web app that identifies unfamiliar supermarket or pantry ingredients from a photo and returns a practical explanation, common uses, recipe ideas, and AI engineering metadata.

This project is deliberately scoped as an ingredient identification and explanation tool. It is not a pantry inventory app, barcode scanner, nutrition tracker, shopping list, or meal planner.

## Worktree and Branch Rules

- Work only inside the assigned worktree.
- Do not edit files in another worktree or in the bare repository metadata directly.
- The human and coding agent should not work in the same worktree or branch.
- Preferred branches:
  - `main`: stable
  - `dev`: integration
  - `human/*`: human work
  - `agent/codex/*`: agent work
  - `spike/*`: exploratory work
- Do not rewrite shared history unless explicitly instructed.
- Do not run deployment commands unless explicitly instructed.

## Mission-Critical Constraints

- Preserve the week-one scope in `docs/project/PLAN.md`.
- Prefer small vertical slices over broad scaffolding.
- Keep frontend and backend separated.
- The frontend must not call model providers directly.
- The backend owns model selection, prompt construction, schema validation, latency measurement, and cost estimation.
- Model integrations must go through named model profiles.
- AI responses must be validated into structured schemas before being returned to the frontend.
- Do not expose Ollama or other local model runtimes directly to the internet.
- Do not add registration, Cognito, OAuth, email/password auth, or magic links in week one without explicit approval.
- Do not change the auth scope without explicit approval.

## Naming Conventions

- Repository and distribution name: `ingredient-helper`
- Product display name: `Ingredient Helper`
- Python package directory: `ingredient_helper`
- Python import: `ingredient_helper`
- External names use lowercase hyphens.
- Python internals use underscores.

## Development Expectations

- Use host tools managed by `mise` for early development.
- Use `pnpm` for frontend package management once the frontend is scaffolded.
- Use `uv` for backend Python and virtual environment management once the backend is scaffolded.
- Add or update tests when behavior changes.
- Run the narrowest relevant checks before finishing when commands exist.
- If checks cannot be run, report why.
- Keep changes scoped to the requested slice.
- Avoid unrelated refactors and metadata churn.

## Decision Log Expectations

Update `docs/project/DECISIONS.md` when a change:

- Modifies an architecture document.
- Modifies root or subtree `AGENTS.md` instructions.
- Materially modifies `docs/product/CAPABILITIES.md`.
- Materially modifies `docs/product/BUSINESS_RULES.md`.
- Intentionally deviates from a `SHOULD`, `SHOULD NOT`, `RECOMMENDED`, or `NOT RECOMMENDED` architecture directive.
- Introduces, removes, or materially changes a significant product capability, security constraint, deployment model, data flow, model-provider strategy, persistence strategy, authentication or authorisation behaviour, cost-control mechanism, or evaluation methodology.

Do not add decision entries for ordinary implementation details that stay within existing documented architecture and capabilities.

## Review Flow

For every patch, review in this order:

1. Does it match `docs/project/PLAN.md`?
2. Does it satisfy the relevant capabilities and acceptance criteria in `docs/product/CAPABILITIES.md`?
3. Does it respect the relevant business rules in `docs/product/BUSINESS_RULES.md`?
4. Does it use project terms consistently with `docs/product/GLOSSARY.md`?
5. Does it respect `docs/engineering/ARCHITECTURE.md`?
6. Does it follow `docs/project/DECISIONS.md`, including adding a decision entry when required?
7. Does it follow this `AGENTS.md` and any relevant subtree instructions?
8. Do the relevant tests or checks pass?

## Reporting Changes

When finishing work, summarize:

- Files changed
- Behavior changed
- Tests or checks run
- Known gaps or follow-up decisions
