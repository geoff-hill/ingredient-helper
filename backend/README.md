# Ingredient Helper Backend

The backend is intended to be a Python + FastAPI service. It receives ingredient photos, calls a configured multimodal model profile, validates the structured response, and returns analysis metadata to the frontend.

The Python package/import name should be `ingredient_helper`.

## Responsibilities

- Expose a small HTTP API for health checks and ingredient analysis.
- Accept image uploads for local week-one development.
- Validate file size and MIME/type.
- Call one model profile initially, likely through OpenRouter.
- Parse and validate structured JSON output with Pydantic.
- Measure latency.
- Estimate or record model cost per request.
- Return schema-validity and retry metadata.
- Keep provider credentials server-side only.
- Leave room for caching, persistence, ratings, and evaluation.

## Local Documents

- [Backend architecture](ARCHITECTURE.md): backend-specific constraints and boundaries.
- [Backend instructions](AGENTS.md): local working rules for backend changes.
- [Capabilities](../docs/product/CAPABILITIES.md): product and engineering capabilities with acceptance criteria.
- [Business rules](../docs/product/BUSINESS_RULES.md): stable product behaviour and policy rules.
- [Glossary](../docs/product/GLOSSARY.md): shared vocabulary.
- [Decisions](../docs/project/DECISIONS.md): project decision log.
- [System architecture](../docs/engineering/ARCHITECTURE.md): repository-wide architecture constraints.
- [Repository instructions](../AGENTS.md): repository-wide working rules.

## Possible Initial Layout

```text
backend/
  pyproject.toml
  src/
    ingredient_helper/
      __init__.py
      main.py
      schemas.py
      model_profiles.py
```

## Possible API

Initial endpoint:

- `GET /health`
- `POST /analyses`

Likely later endpoints:

- `GET /analyses/{id}`
- `POST /analyses/{id}/rating`
- `GET /eval/summary`

For the first useful demo, `POST /analyses` can return the complete analysis directly. Persistence can be added after the core vertical slice works.

## Local Development

Install dependencies and create the uv-managed environment:

```bash
just sync
```

Run the API:

```bash
just dev
```

Configure the hosted model profile with environment variables or `backend/.env`:

```bash
INGREDIENT_HELPER_OPENROUTER_API_KEY=...
INGREDIENT_HELPER_OPENROUTER_MODEL=openai/gpt-4o-mini
```

Useful local observability settings:

```bash
INGREDIENT_HELPER_LOG_LEVEL=INFO
INGREDIENT_HELPER_EVALUATION_LOG_ENABLED=true
INGREDIENT_HELPER_EVALUATION_LOG_PATH=.run/evaluations.jsonl
```

`INGREDIENT_HELPER_LOG_LEVEL` is a standard threshold such as `DEBUG`, `INFO`,
`WARNING`, or `ERROR`. Setting it to `ERROR` emits only error and critical logs.

The evaluation log is a local metadata-only JSONL file. It records analysis IDs,
model metadata, latency, cost, token counts, schema status, cache status, and a
compact result summary. It does not store uploaded images or provider secrets.

Run tests:

```bash
just test
```

Run backend checks:

```bash
just check
```

Health endpoint:

```bash
just health
```

## Initial Result Shape

The model result should validate into a structured schema similar to:

```json
{
  "ingredient": {
    "english_name": "",
    "native_name": "",
    "pinyin": "",
    "category": "",
    "region_or_cuisine": ""
  },
  "explanation": "",
  "common_uses": [],
  "recipe_ideas": [],
  "beginner_recommendation": "",
  "warnings_or_uncertainties": []
}
```

The API response should wrap that result with analysis metadata:

```json
{
  "analysis_id": "",
  "model_profile": "",
  "latency_ms": 0,
  "estimated_cost_usd": 0.0,
  "schema_valid": true,
  "cache": "miss",
  "result": {}
}
```

## Model Profiles

The backend should avoid hard-coding model calls into route handlers. Use a small model-profile abstraction so the same image can later be evaluated across providers or model tiers.

Initial profile:

- Cheap hosted multimodal model through OpenRouter

Possible later profiles:

- Quality hosted baseline
- Local-only development profile through Ollama, such as Gemma or another local model

Do not expose Ollama directly to the internet.

## Security Notes

For local week-one development, direct uploads to FastAPI are acceptable with file size and type checks.

For cloud deployment, prefer:

- Private S3 bucket
- Short-lived presigned upload URLs
- Random backend-generated object keys
- No arbitrary browser-supplied S3 keys
- Restricted CORS
- Rate limits or daily caps for demo use
- Image lifecycle deletion
- Per-request estimated model cost logging

## Likely Tooling

Planned tools:

- FastAPI
- Pydantic
- `uv` for Python version and virtual environment management
- `pytest` once backend behavior exists

The backend should not rely on system Python for normal local development. Backend commands run through `uv` via the local `justfile`.
