# Ingredient Helper Frontend

The frontend is intended to be a mobile-first React + Vite + Tailwind PWA.

Its job is to make the photo-to-result workflow feel fast and practical on a phone in a supermarket aisle.

## Responsibilities

- Let the user select or take a product photo.
- Show a local image preview before upload.
- Send the image to the FastAPI backend.
- Display loading, success, and error states clearly.
- Render the structured ingredient result.
- Surface model metadata such as model profile, latency, estimated cost, cache status, and schema validity.
- Keep the experience focused on ingredient identification, not inventory or meal planning.

## Local Documents

- [Frontend architecture](ARCHITECTURE.md): frontend-specific constraints and boundaries.
- [Frontend instructions](AGENTS.md): local working rules for frontend changes.
- [Capabilities](../docs/product/CAPABILITIES.md): product and engineering capabilities with acceptance criteria.
- [Business rules](../docs/product/BUSINESS_RULES.md): stable product behaviour and policy rules.
- [Glossary](../docs/product/GLOSSARY.md): shared vocabulary.
- [Decisions](../docs/project/DECISIONS.md): project decision log.
- [System architecture](../docs/engineering/ARCHITECTURE.md): repository-wide architecture constraints.
- [Repository instructions](../AGENTS.md): repository-wide working rules.

## Week-One UI

The first useful UI should include:

- A mobile-first upload screen
- Camera/photo-library friendly file input
- Image preview
- Analyse action
- Result sections for:
  - Ingredient name
  - Native/local name and romanisation when available
  - Category and likely cuisines or regions
  - Taste and practical explanation
  - Common uses
  - Three recipe ideas
  - Beginner-friendly recommendation
  - Warnings or uncertainties
- Compact model metadata display

## Local Development

Install dependencies:

```bash
just install
```

Run the dev server:

```bash
just dev
```

Run the production build check:

```bash
just build
```

Run frontend checks:

```bash
just check
```

The frontend runs at `http://127.0.0.1:5173` and calls `http://127.0.0.1:8000` by default. Override the backend URL with `VITE_API_BASE_URL` when needed.

## Frontend Boundary

The frontend should not call model providers directly. All AI calls, provider credentials, schema validation, cost estimates, and persistence decisions belong behind the backend API.

For week one, the frontend can send a direct multipart image upload to the backend. Later cloud deployment may switch to a presigned S3 upload flow:

```text
browser asks backend for upload URL
  -> browser uploads image to private S3 bucket
  -> browser calls analyse with backend-issued object reference
```

## Likely Tooling

Planned tools:

- React
- Vite
- Tailwind CSS
- PWA support once the core flow exists
- `pnpm` for package management
