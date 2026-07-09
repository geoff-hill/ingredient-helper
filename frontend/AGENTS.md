# Frontend Instructions

These instructions apply under `frontend/`. They refine the root `AGENTS.md` and must not contradict it.

Before changing frontend architecture, read:

1. Root `AGENTS.md`
2. `docs/product/CAPABILITIES.md`
3. `docs/product/BUSINESS_RULES.md`
4. `docs/product/GLOSSARY.md`
5. `docs/engineering/ARCHITECTURE.md`
6. `docs/project/DECISIONS.md`
7. This file
8. `frontend/ARCHITECTURE.md`

## Stack Direction

- Use React, Vite, and Tailwind CSS.
- Use `pnpm` for package management.
- Build a mobile-first PWA experience once the core flow works.
- Keep the first implementation focused on the upload-to-result path.

## UI Conventions

- Design primarily for phone browser use.
- Make the first screen the usable upload experience, not a marketing landing page.
- Include clear loading, success, and error states.
- Show a local image preview after file selection.
- Keep result sections scannable on a small screen.
- Surface uncertainty and warnings visibly.
- Show model metadata compactly, including model profile, latency, estimated cost, cache status, and schema validity.

## Component and State Guidance

- Keep API calls behind a small API client module once the frontend is scaffolded.
- Keep provider-specific details out of frontend code.
- Prefer simple local component state for week one unless complexity requires a state library.
- Keep upload state, result state, and error state explicit.
- Avoid adding broad frontend architecture before the vertical slice works.

## API Rules

- The frontend talks only to the FastAPI backend.
- The frontend must not call OpenRouter, Ollama, or any model provider directly.
- The frontend must not store provider API keys.
- For week one, direct multipart upload to `POST /analyses` is acceptable.
- Future presigned upload flows must use backend-issued object references only.

## Checks

When frontend scripts exist, run the narrowest relevant checks before finishing frontend work, such as:

- Type checking
- Linting
- Unit tests
- Build

If scripts do not exist yet, document that no frontend checks are available.
