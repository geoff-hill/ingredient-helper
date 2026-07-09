# Backend Instructions

These instructions apply under `backend/`. They refine the root `AGENTS.md` and must not contradict it.

Before changing backend architecture, read:

1. Root `AGENTS.md`
2. `docs/product/CAPABILITIES.md`
3. `docs/product/BUSINESS_RULES.md`
4. `docs/product/GLOSSARY.md`
5. `docs/engineering/ARCHITECTURE.md`
6. `docs/project/DECISIONS.md`
7. This file
8. `backend/ARCHITECTURE.md`

## Stack Direction

- Use Python with FastAPI.
- Use `uv` for Python and virtual environment management.
- Use Pydantic for request, response, and model-output schemas.
- Use package/import name `ingredient_helper`.
- Keep provider credentials server-side only.

## Package Conventions

- Project/distribution name: `ingredient-helper`
- Python package directory: `ingredient_helper`
- Python imports: `ingredient_helper`
- Prefer a `src/ingredient_helper/` layout.

## API Conventions

- Start with `GET /health`.
- Add `POST /analyses` for the first image analysis flow.
- Keep route handlers thin.
- Put schema definitions in a dedicated schema module.
- Put model profile/provider integration behind dedicated modules.
- Do not hard-code provider calls directly in route handlers.

## Model Profile Rules

- All provider integrations must go through named model profiles.
- A model profile should capture provider, model identifier, cost assumptions, and capability notes.
- Invalid provider output must be handled explicitly.
- AI output must validate into Pydantic schemas before being returned to the frontend.
- Capture latency and estimated cost for each analysis response.

## Upload Rules

- Treat uploaded files as untrusted.
- Enforce file size limits.
- Validate MIME/type.
- Do not persist images unless a specific persistence decision has been made.
- For cloud upload flows, accept only backend-issued object references.

## Checks

When backend scripts exist, run the narrowest relevant checks before finishing backend work, such as:

- Formatting
- Linting
- Type checking
- Unit tests
- API tests

If scripts do not exist yet, document that no backend checks are available.
