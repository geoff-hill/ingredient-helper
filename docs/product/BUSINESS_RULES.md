# Business Rules

This file records stable product rules for Ingredient Helper. Business rules describe product behaviour and policy decisions that are more specific than broad capabilities but not implementation architecture.

Keep business rules short and testable. Do not use this file for UI copy, engineering design, or task planning.

The key words "MUST", "MUST NOT", "REQUIRED", "SHALL", "SHALL NOT", "SHOULD", "SHOULD NOT", "RECOMMENDED", "NOT RECOMMENDED", "MAY", and "OPTIONAL" in this document are to be interpreted as described in BCP 14, RFC 2119 and RFC 8174 when, and only when, they appear in all capitals, as shown here.

## BR-001 — Ingredient Identification Scope

Ingredient Helper MUST focus on identifying and explaining unfamiliar supermarket or pantry ingredients from photos.

It MUST NOT become a pantry inventory, shopping list, barcode scanner, nutrition tracker, or meal planner during week one.

## BR-002 — Practical Home-Cook Output

Analysis results SHOULD be written for a home cook.

Results SHOULD prefer practical cooking guidance over taxonomy-only output.

## BR-003 — Uncertainty Is Product Behaviour

Ingredient Helper MUST surface uncertainty when the model is unsure.

The product MUST NOT present uncertain model output as definite fact.

## BR-004 — Recipe Suggestions Are Suggestions

Recipe ideas MUST be presented as suggestions, not authoritative instructions or dietary advice.

The system SHOULD avoid implying that a recipe is safe for a user with allergies, medical restrictions, or dietary constraints unless that information is explicitly known and supported by future capabilities.

## BR-005 — No Week-One Accounts

Week-one functionality MUST NOT require user registration, account login, OAuth, Cognito, email/password auth, or magic links.

## BR-006 — Provider Credentials Stay Server-Side

Provider credentials MUST NOT be exposed to the browser.

This rule applies even when building quick demos or prototypes.

## BR-007 — Local Model Safety

Local model runtimes such as Ollama MUST NOT be exposed directly to the internet.

Local model evaluation MAY be used during development when it remains local-only.

## Change Policy

Material changes to business rules SHOULD update `../project/DECISIONS.md` in the same patch.

A decision entry is REQUIRED when a business-rule change materially changes product scope, security constraints, auth behaviour, model-provider strategy, cost controls, or evaluation methodology.
