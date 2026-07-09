# Ingredient Helper

Ingredient Helper is a mobile-first web app for identifying unfamiliar supermarket or pantry ingredients from a photo.

The target use case is standing in an Asian grocery aisle, taking a photo of a jar, packet, vegetable, preserved ingredient, sauce, chilli paste, dried good, or pickled item, and getting a practical explanation of what it is and what to cook with it.

This project is deliberately scoped down from a broader "fridge agent" idea. It is not an inventory app, barcode scanner, nutrition tracker, shopping list, or meal planner.

## Project Areas

- [Frontend](frontend/README.md): React + Vite + Tailwind PWA for the mobile upload and result experience.
- [Backend](backend/README.md): Python + FastAPI API for image analysis, model calls, schema validation, and metadata logging.

## Project Documents

- [Documentation map](docs/README.md): product, project, and engineering documentation split.
- [Plan](docs/project/PLAN.md): week-one milestones and current implementation slice.
- [Capabilities](docs/product/CAPABILITIES.md): product and engineering capabilities with lightweight acceptance criteria.
- [Business rules](docs/product/BUSINESS_RULES.md): stable product behaviour and policy rules.
- [Glossary](docs/product/GLOSSARY.md): shared vocabulary for the project.
- [Decisions](docs/project/DECISIONS.md): lightweight decision log for architecture, workflow, scope, security, cost, and maintainability choices.
- [System architecture](docs/engineering/ARCHITECTURE.md): system-wide invariants, boundaries, and constraints.
- [Repository instructions](AGENTS.md): operating rules for agents and contributors.
- [Frontend architecture](frontend/ARCHITECTURE.md): frontend-specific constraints.
- [Backend architecture](backend/ARCHITECTURE.md): backend-specific constraints.
- [Infrastructure architecture](infra/ARCHITECTURE.md): future cloud and deployment constraints.

## Core User Story

As a home cook standing in front of an unfamiliar ingredient, I take a photo and receive:

- What the ingredient probably is
- English name
- Native or local name if visible or likely
- Romanisation where useful, such as pinyin
- Category, such as dried preserved mustard greens, fermented chilli, pickled vegetable, sauce, or fresh green
- Likely cuisines or regions
- What it tastes like
- How it is commonly used
- Three recipe ideas
- One beginner-friendly recommended use
- Warnings or uncertainty when the model is not sure

## Portfolio Goals

This should demonstrate real AI engineering rather than only wrapping a chatbot:

- Multimodal image input
- Structured JSON outputs
- Model profiles
- Cost and performance logging
- Latency measurement
- Schema validation
- Clean API design
- Mobile-first UI
- Caching and evaluation potential
- Future deployability

## Intended Architecture

```text
Phone browser / PWA
  -> React frontend
  -> FastAPI backend
  -> model provider
  -> structured JSON result
  -> result page with model metadata
```

Week one should use one hosted model profile, likely through OpenRouter. Later work may add quality baselines and local-only model evaluation through Ollama. Ollama must not be exposed directly to the internet.

## Week-One Scope

In scope:

- Mobile-first React UI
- Photo upload or selection
- FastAPI endpoint
- One model profile
- Structured response schema
- Result display
- Latency, estimated cost, and schema-validity metadata
- Simple local development workflow
- README and architecture notes

Out of scope:

- User accounts
- Pantry inventory
- Barcode scanning
- Nutrition database
- Shopping lists
- Social features
- Fine tuning
- Voice
- Multi-user sync
- Native mobile apps
- App Store or Play Store deployment

## First Useful Demo

A first useful demo is complete when, from a phone browser or mobile-sized browser view:

1. The user selects or takes a product photo.
2. The frontend sends it to the backend.
3. The backend calls one model profile.
4. The backend validates structured output.
5. The frontend displays the ingredient explanation and recipe ideas.
6. The result shows model profile, latency, estimated cost, and schema-validity status.

## Naming Conventions

- GitHub repository: `ingredient-helper`
- Project/distribution name: `ingredient-helper`
- Python package directory: `ingredient_helper`
- Python import: `ingredient_helper`
- Product display name: `Ingredient Helper`
- External names use lowercase hyphens.
- Internal Python imports use underscores.

## Local Development Direction

The preferred early workflow is host tools managed by `mise`:

- `node` and `pnpm` for the frontend
- `uv` for the backend, including Python and virtual environment management

Docker Compose may be added for runtime and test isolation once the app has a concrete frontend and API process. Devcontainers are not the first step because this project may be developed from Git worktrees whose `.git` files point to metadata outside the mounted container path.

## Local Development

This repository uses `just` for common local workflows.

Install dependencies:

```bash
just install
```

Start both dev servers in the background:

```bash
just start
```

Stop background dev servers:

```bash
just stop
```

Run the standard checks:

```bash
just check
```

Run the backend:

```bash
just backend-dev
```

Run the frontend in another terminal:

```bash
just frontend-dev
```

The frontend runs at `http://127.0.0.1:5173` and calls the backend at `http://127.0.0.1:8000` by default.

Useful checks:

```bash
just test
```

```bash
just build
```

## Future Cloud Direction

A likely AWS serverless deployment later:

- S3 static frontend
- API Gateway HTTP API
- Lambda FastAPI backend via Mangum
- Private S3 image upload and storage
- DynamoDB analysis/result persistence
- CloudWatch logs
- External AI API provider such as OpenRouter

For cloud upload security, prefer presigned S3 upload URLs, private buckets, short-lived URLs, random backend-generated object keys, file size limits, MIME validation, restricted CORS, rate limits or daily demo caps, image lifecycle deletion, and per-request model cost logging.
