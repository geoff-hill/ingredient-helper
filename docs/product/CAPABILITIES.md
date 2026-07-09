# Capabilities

This file defines the product and engineering capabilities Ingredient Helper is expected to provide.

The key words "MUST", "MUST NOT", "REQUIRED", "SHALL", "SHALL NOT", "SHOULD", "SHOULD NOT", "RECOMMENDED", "NOT RECOMMENDED", "MAY", and "OPTIONAL" in this document are to be interpreted as described in BCP 14, RFC 2119 and RFC 8174 when, and only when, they appear in all capitals, as shown here.

Capabilities describe what the system can do and how that capability is accepted. Architecture describes system shape and constraints. `../project/PLAN.md` describes the current build sequence.

## Verification Approach

Each implementation slice SHOULD identify the capabilities it touches and provide verification evidence before it is accepted.

Verification MAY be automated or manual. Manual verification is acceptable for early portfolio work when it is explicit, repeatable, and recorded in the final change summary.

Examples of acceptable verification evidence:

- Automated unit, integration, API, or frontend test output
- Manual browser check at a mobile viewport
- Manual API check with request and response summary
- Screenshot or short demo recording for UI-facing changes
- Explanation of why no relevant check exists yet

Acceptance checks in this file are intentionally lightweight. They are the baseline test plan until more formal automated tests exist.

## Product Capabilities

### C-001 — Submit Ingredient Image

The system MUST allow a user to submit an image of an unfamiliar ingredient.

Acceptance checks:

- A user can select or capture an image from a mobile browser.
- The image is sent to the backend for analysis.
- The frontend displays either an analysis result or a clear error.

### C-002 — Explain Ingredient

The system MUST return a structured explanation of the submitted ingredient.

The explanation SHOULD include:

- Probable ingredient name
- Native or local name when visible or likely
- Romanisation when useful
- Category
- Likely cuisine or region
- Taste or practical explanation
- Common uses
- Recipe ideas
- Beginner-friendly recommendation
- Uncertainty or warnings

Acceptance checks:

- Successful analysis responses include a structured result object.
- The frontend renders the main explanation, common uses, recipe ideas, and uncertainty or warnings.
- Missing or uncertain fields are handled visibly rather than hidden as if the model were certain.

### C-003 — Use Mobile-First Workflow

The frontend SHOULD be usable from a phone browser.

Acceptance checks:

- The primary workflow fits a narrow mobile viewport.
- Image upload or capture is available from the main screen.
- Results are readable without desktop layout assumptions.
- Primary controls are usable with touch input.

### C-004 — Suggest Practical Cooking Uses

The system SHOULD provide practical cooking suggestions, not only ingredient taxonomy.

Acceptance checks:

- The result includes multiple recipe ideas.
- The result includes one beginner-friendly starter use.
- Suggestions are written for a home cook rather than a restaurant or industrial kitchen.

### C-005 — Show Failure and Uncertainty States

The system MUST expose clear error or uncertainty states when analysis cannot be completed confidently.

Acceptance checks:

- Upload or backend failures produce a visible frontend error.
- Invalid model output produces an explicit backend error or retry path.
- Low-confidence or uncertain identifications are represented in the result.

## Engineering Capabilities

### C-006 — Keep Model Calls Behind Backend

The frontend MUST NOT call model providers directly.

Acceptance checks:

- Provider credentials are not present in frontend code.
- Provider-specific prompts and payloads are constructed on the backend.
- Frontend network calls target the backend API only.

### C-007 — Validate Structured AI Output

The backend MUST validate AI responses against a schema before returning them to the frontend.

Acceptance checks:

- Backend schemas define the ingredient result and analysis response envelope.
- Raw provider output is not returned as the successful API result.
- Schema validation failures are logged or surfaced through an explicit error path.

### C-008 — Report Analysis Metadata

Each successful analysis response MUST include AI engineering metadata.

The metadata MUST include:

- Model profile
- Latency
- Estimated cost
- Schema-validity status
- Cache status

Acceptance checks:

- Metadata is present in the backend response.
- Metadata is displayed in the frontend result view.
- Estimated cost is clearly represented even if it is approximate.

### C-009 — Use Model Profiles

Model-provider integrations MUST go through named model profiles.

Acceptance checks:

- Route handlers do not hard-code provider details.
- The active model profile is included in analysis metadata.
- The design can support multiple model profiles later without changing the frontend API contract.

### C-010 — Keep Local Models Local

Local Ollama, Gemma, or similar model support MUST NOT require exposing a local model runtime directly to the internet.

Acceptance checks:

- Local model profiles are documented as local-only unless a safer architecture is approved.
- Cloud deployment docs do not expose Ollama as a public HTTP service.

### C-011 — Avoid Week-One Account Auth

The system MUST NOT include full user registration or account authentication in week one.

Acceptance checks:

- No Cognito, OAuth, email/password auth, or magic-link flow is added.
- Local development works without user accounts.
- Any later public demo protection is treated as a separate approved decision.

### C-012 — Preserve Evaluation Readiness

The system SHOULD preserve enough data to compare model profiles later.

Acceptance checks:

- Analysis responses include model profile, latency, estimated cost, schema validity, and cache status.
- The result shape can support later comparison of usefulness, retry count, and user rating.
- Future evaluation work does not require rewriting the core analysis schema.

## Out of Scope for Week One

The system MUST NOT include these capabilities in week one:

- User registration
- Pantry inventory
- Barcode scanning
- Nutrition tracking
- Shopping lists
- Meal planning
- Social features
- Fine tuning
- Voice
- Multi-user sync
- Native mobile app deployment
- App Store or Play Store deployment

## Capability Change Policy

Material changes to this file SHOULD update `../project/DECISIONS.md` in the same patch.

A decision entry is REQUIRED when a capability change introduces, removes, or materially changes product scope, security constraints, deployment model, data flow, model-provider strategy, persistence strategy, authentication or authorisation behaviour, cost-control mechanisms, or evaluation methodology.
