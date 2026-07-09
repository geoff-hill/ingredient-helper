# Ingredient Helper Architecture

This file is authoritative for system-level constraints. Subdirectory architecture files MAY add detail, but they MUST NOT weaken or contradict this file.

The key words "MUST", "MUST NOT", "REQUIRED", "SHALL", "SHALL NOT", "SHOULD", "SHOULD NOT", "RECOMMENDED", "NOT RECOMMENDED", "MAY", and "OPTIONAL" in this document are to be interpreted as described in BCP 14, RFC 2119 and RFC 8174 when, and only when, they appear in all capitals, as shown here.

For stack-specific implementation constraints, also see:

- [Frontend architecture](../../frontend/ARCHITECTURE.md)
- [Backend architecture](../../backend/ARCHITECTURE.md)
- [Infrastructure architecture](../../infra/ARCHITECTURE.md)

## System Purpose

Ingredient Helper MUST identify unfamiliar supermarket or pantry ingredients from a photo and return a practical explanation for home cooks.

The app SHOULD answer:

- What the ingredient probably is
- English name
- Native or local name if visible or likely
- Romanisation where useful
- Category
- Likely cuisines or regions
- Taste and common uses
- Three recipe ideas
- One beginner-friendly starter use
- Warnings or uncertainty

## System Shape

The system MUST preserve this high-level shape:

```text
Phone browser / PWA
  -> React frontend
  -> FastAPI backend
  -> model provider
  -> structured JSON result
  -> result page with model metadata
```

The frontend and backend MUST remain separate applications. The backend MUST be the only part of the system that talks to model providers.

## Product Scope

Week-one work MUST stay within this product scope:

- Photo-based ingredient identification
- Practical cooking explanations
- Structured AI responses
- Model profiles
- Latency and cost metadata
- Schema validation
- Evaluation-friendly result data
- Mobile-first browser UI

Week-one work MUST NOT add:

- User accounts
- Pantry inventory
- Barcode scanning
- Nutrition tracking
- Shopping lists
- Meal planning
- Social features
- Fine tuning
- Voice
- Multi-user sync
- Native mobile apps

## Trust Boundaries

- Browser code MUST be treated as untrusted.
- Uploaded files MUST be treated as untrusted.
- Model output MUST be treated as untrusted until validated.
- Provider credentials MUST remain server-side.
- Local model runtimes MUST be treated as local development tools unless a safer architecture is explicitly approved.

## Frontend Boundary

The frontend MAY:

- Capture or select a photo.
- Preview the selected image.
- Submit the image or upload reference to the backend.
- Display analysis results and metadata.
- Capture user rating later.

The frontend MUST NOT:

- Call OpenRouter or other model providers directly.
- Contain provider API keys.
- Construct provider-specific prompts.
- Treat model output as valid unless returned by the backend as validated API data.

## Backend Boundary

The backend MUST own:

- Image upload validation
- Model profile selection
- Prompt construction
- Provider calls
- Structured output parsing
- Schema validation
- Retry policy
- Latency measurement
- Token accounting where available
- Estimated cost calculation
- Request logging
- Persistence when introduced

Model integrations MUST go through named model profiles. Route handlers MUST NOT hard-code provider details.

## Structured Output Requirement

AI responses MUST validate into a structured schema before being returned to the frontend.

The initial result shape SHOULD be compatible with:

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

The initial API envelope SHOULD be compatible with:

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

## Evaluation Metadata

The system SHOULD be designed so the same photo can eventually be run through different model profiles and compared.

Evaluation data SHOULD support these dimensions:

- Identification accuracy
- Usefulness
- Latency
- Estimated cost per request
- Schema validity
- Retry count
- User rating

Week-one work SHOULD preserve these dimensions in data shapes even if the full evaluation UI is not built yet.

## Upload Model

For local week-one development, direct multipart image upload to FastAPI MAY be used if the backend enforces file size and MIME/type validation.

For cloud deployment, the system SHOULD use this upload flow:

```text
browser asks backend for upload URL
  -> backend authorizes and generates a random object key
  -> browser uploads image to private S3 bucket
  -> browser calls analyse with the backend-issued object reference
  -> backend reads image and calls model provider
```

Cloud upload implementations MUST satisfy these constraints:

- Buckets MUST remain private.
- Presigned URLs MUST be short-lived.
- Object keys MUST be generated by the backend.
- Browser clients MUST NOT be allowed to submit arbitrary S3 keys.
- File size limits MUST be enforced.
- MIME/type validation MUST be enforced.
- CORS MUST be restricted to approved frontend origins.
- Image lifecycle deletion SHOULD be configured.

## Local and Cloud Model Separation

Hosted models MAY be used through provider APIs such as OpenRouter.

Local model evaluation through Ollama or similar tools MUST remain local-only unless a pull-based worker architecture or another safe design is explicitly approved.

Ollama MUST NOT be exposed directly to the internet.

## Forbidden Shortcuts

Implementations MUST NOT:

- Call model providers directly from the frontend.
- Return raw unvalidated model output as the API result.
- Add full authentication or account management in week one without approval.
- Accept arbitrary cloud object keys from the browser.
- Log secrets.
- Silently ignore schema validation failures.
- Expand into inventory, nutrition, barcode, shopping list, or meal planning features during week one.
