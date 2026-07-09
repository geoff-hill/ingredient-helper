# Backend Architecture

This file defines backend-specific architecture constraints. It refines, but MUST NOT weaken or contradict, `../docs/engineering/ARCHITECTURE.md`.

The key words "MUST", "MUST NOT", "REQUIRED", "SHALL", "SHALL NOT", "SHOULD", "SHOULD NOT", "RECOMMENDED", "NOT RECOMMENDED", "MAY", and "OPTIONAL" in this document are to be interpreted as described in BCP 14, RFC 2119 and RFC 8174 when, and only when, they appear in all capitals, as shown here.

## Role

The backend MUST be the trust boundary between the browser and AI providers.

The backend MUST own upload validation, model profile selection, prompt construction, provider calls, structured output validation, latency measurement, cost estimation, logging, and future persistence.

## Initial Layout

The backend SHOULD use this initial layout:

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

Additional modules MAY be added when needed, such as:

- `providers/`
- `settings.py`
- `logging.py`
- `storage.py`
- `evaluation.py`

Broad layers SHOULD NOT be added before the vertical slice needs them.

## Python Runtime

The backend MUST use `uv` to manage Python and the backend virtual environment.

The backend MUST NOT rely on system Python for normal local development, test, or run commands.

The backend SHOULD declare its supported Python version range in `backend/pyproject.toml`.

Local backend commands SHOULD be run through `uv run` once the backend scaffold exists.

## API Shape

The initial API MUST include:

- `GET /health`
- `POST /analyses`

The API MAY later include:

- `GET /analyses/{id}`
- `POST /analyses/{id}/rating`
- `GET /eval/summary`

For the first useful demo, `POST /analyses` MAY return the full analysis directly without persistence.

## Schema Boundary

The backend MUST use Pydantic models for:

- Ingredient fields
- Analysis result
- Analysis metadata
- API response envelope
- Error responses where helpful

Model output MUST NOT be trusted until it validates into these schemas.

Schema validation failures MUST be visible in the API response or error path. They MUST NOT be silently ignored.

## Model Profiles

The backend MUST support model profiles as explicit configuration objects or records.

A profile SHOULD include:

- Profile name
- Provider
- Provider model identifier
- Capability notes
- Structured-output strategy
- Cost assumptions
- Timeout/retry policy
- Local-only or hosted classification

The first profile SHOULD be a cheap hosted multimodal model through OpenRouter. Later profiles MAY include a higher-quality hosted baseline and local-only Ollama evaluation.

## Metadata

Each analysis response MUST include:

- `analysis_id`
- `model_profile`
- `latency_ms`
- `estimated_cost_usd`
- `schema_valid`
- `cache`
- Result payload

Later evaluation work MAY add:

- Token counts
- Retry count
- User rating
- Provider response IDs
- Persisted image/result references

## Error Handling

The backend MUST handle these cases explicitly:

- Missing image
- Unsupported MIME/type
- File too large
- Provider timeout
- Provider authentication/configuration error
- Invalid model JSON
- Valid JSON that fails schema validation

Week-one errors MAY be simple, but they SHOULD be understandable from the frontend.
