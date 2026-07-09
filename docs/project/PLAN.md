# Ingredient Helper Plan

This plan keeps the project focused on a small but complete AI engineering portfolio demo.

The week-one objective is not production readiness or feature completeness. The objective is:

> A user on a phone browser can take a photo of an unfamiliar ingredient and receive a useful explanation and recipe suggestions, along with AI engineering metadata such as latency, model profile, schema validity, and estimated cost.

## Product Guardrails

Ingredient Helper is an ingredient identification and explanation tool.

In scope:

- Photo-based ingredient identification
- Practical explanation for home cooks
- Structured JSON outputs
- Recipe ideas and beginner recommendation
- Model metadata
- Cost and latency visibility
- Schema validation
- Model profile abstraction
- Evaluation-friendly result shape
- Mobile-first web UI

Out of scope for week one:

- User accounts
- Pantry inventory
- Barcode scanning
- Nutrition database
- Shopping lists
- Meal planning
- Social features
- Fine tuning
- Voice
- Multi-user sync
- Native mobile app
- App Store or Play Store deployment

## Target Architecture

```text
Phone browser / PWA
  -> React + Vite + Tailwind frontend
  -> FastAPI backend
  -> model provider
  -> structured JSON result
  -> result page with model metadata
```

The first local implementation can use direct multipart image uploads to FastAPI. Later cloud deployment should move image transfer to private S3 with short-lived presigned upload URLs.

## Week-One Milestones

### Day 1: Skeleton and Vertical Slice

Goal: prove the frontend and backend can communicate cleanly.

Definition of done:

```text
Phone browser
  -> React frontend
  -> FastAPI backend
  -> /health endpoint
  -> response displayed on page
```

Deliverables:

- Repository structure exists.
- Frontend is bootstrapped.
- Backend is bootstrapped.
- Local development loop is documented.
- CORS is configured.
- `GET /health` works.
- Frontend displays backend health status.
- Human/agent worktree workflow is documented.
- Docker Compose works if introduced.

No AI functionality is required on Day 1.

### Day 2: First AI Call

Goal: complete the first end-to-end AI flow.

Definition of done:

```text
Photo upload
  -> backend
  -> OpenRouter model
  -> structured JSON
  -> displayed in frontend
```

Deliverables:

- Image upload works from the frontend.
- Backend accepts and validates image uploads.
- One model profile is implemented.
- Structured response schema is defined.
- Pydantic validation works.
- Invalid model responses have clear error handling.
- Frontend renders a successful analysis result.

This is the largest technical milestone. At the end of Day 2, the project should be a complete end-to-end AI application.

### Day 3: Metadata and Evaluation Foundations

Goal: make the result visibly engineering-oriented, not just chatbot output.

Definition of done:

```text
Result
  + latency
  + estimated cost
  + model profile
  + schema validity
```

Deliverables:

- Request timing is captured.
- Token accounting is recorded where available.
- Estimated cost calculation exists, even if approximate.
- Metadata display panel exists in the frontend.
- Backend request logging exists.
- Optional local persistence is considered or added only if it helps later evaluation.

At this point the project should already be portfolio-worthy.

### Day 4: Multiple Models and Comparison

Goal: move from "AI application" to "AI engineering portfolio project".

Definition of done:

```text
Same image
  -> Model A
  -> Model B
  -> compare outputs
```

Deliverables:

- Model profile abstraction supports multiple models.
- At least two model profiles can be configured.
- Side-by-side comparison page exists or is clearly scaffolded.
- Evaluation metrics framework is started.
- Result shape supports future local model evaluation.
- Local-only Ollama pathway is designed without exposing Ollama to the internet.

Comparison dimensions:

- Identification accuracy
- Usefulness
- Latency
- Estimated cost per request
- Schema validity
- Retry count
- User rating

### Day 5: Presentation and Polish

Goal: make the project easy to understand, demo, and evaluate.

Definition of done:

- README is complete.
- Architecture diagram exists.
- Screenshots are captured.
- Example image dataset is assembled.
- Evaluation results are recorded.
- Cost comparison table is generated.
- Demo deployment exists if feasible.
- Demo video is recorded if feasible.

Suggested evaluation set:

- 10 to 20 supermarket images
- Mix of easy, medium, and difficult examples
- Preserved vegetables
- Sauces
- Pickles
- Dried goods
- Fresh produce

The final deliverable should demonstrate:

- Multimodal AI
- Structured outputs
- Schema validation
- Cost visibility
- Model evaluation
- Production-minded engineering
- Mobile-first UX

## Initial API Shape

Minimum week-one endpoints:

- `GET /health`
- `POST /analyses`

Likely later endpoints:

- `GET /analyses/{id}`
- `POST /analyses/{id}/rating`
- `GET /eval/summary`

For the first useful demo, `POST /analyses` can return the full analysis directly without persistence.

## Initial Analysis Result

The core model result should validate into this shape:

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

The API should wrap that with metadata:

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

## First Implementation Slice

The first implementation slice should be intentionally small:

1. Create backend scaffold with FastAPI and `GET /health`.
2. Create frontend scaffold with React, Vite, and Tailwind.
3. Configure frontend-to-backend CORS for local development.
4. Display backend health status in the frontend.
5. Document the local run commands.

No model provider, image upload, persistence, Docker Compose, or cloud infrastructure is required for this first slice unless it becomes necessary to prove the local development loop.

## Review Flow

For every PR or agent patch:

1. Does it match this `PLAN.md`?
2. Does it satisfy the relevant capabilities and acceptance criteria in `../product/CAPABILITIES.md`?
3. Does it respect the relevant business rules in `../product/BUSINESS_RULES.md`?
4. Does it use project terms consistently with `../product/GLOSSARY.md`?
5. Does it respect `../engineering/ARCHITECTURE.md`?
6. Does it update `DECISIONS.md` when required?
7. Does it follow `AGENTS.md` and any relevant subtree instructions?
8. Do the relevant tests or checks pass?

## Risks and Decisions To Make Early

- Choose the first OpenRouter multimodal model profile.
- Decide how to represent provider pricing and estimated cost.
- Decide whether invalid model output should trigger retries, return partial failure, or both.
- Decide whether Day 2 stores analysis results in memory, SQLite, files, or not at all.
- Decide when Docker Compose adds enough value to justify introducing it.
- Decide the minimum evaluation dataset format before collecting images.

## Security Notes

Local week-one development can use direct uploads to FastAPI with file size and MIME validation.

Cloud deployment should use:

- Private S3 bucket
- Backend-generated random object keys
- Short-lived presigned upload URLs
- No arbitrary S3 keys accepted from the browser
- Restricted CORS
- Rate limits or daily caps for demo use
- Image lifecycle deletion
- Per-request model cost logging

Never expose Ollama directly to the internet.
