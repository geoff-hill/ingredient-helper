# Frontend Architecture

This file defines frontend-specific architecture constraints. It refines, but MUST NOT weaken or contradict, `../docs/engineering/ARCHITECTURE.md`.

The key words "MUST", "MUST NOT", "REQUIRED", "SHALL", "SHALL NOT", "SHOULD", "SHOULD NOT", "RECOMMENDED", "NOT RECOMMENDED", "MAY", and "OPTIONAL" in this document are to be interpreted as described in BCP 14, RFC 2119 and RFC 8174 when, and only when, they appear in all capitals, as shown here.

## Role

The frontend MUST provide the mobile-first user experience for selecting an ingredient photo, submitting it for analysis, and displaying the structured result.

The frontend MUST NOT own model selection, prompt construction, schema validation, or cost calculation.

## Initial Flow

The initial frontend SHOULD implement this flow:

```text
User selects or takes photo
  -> frontend shows preview
  -> frontend submits image to backend
  -> frontend displays analysis result
  -> frontend displays model metadata
```

## Result Presentation

The result view SHOULD include:

- English ingredient name
- Native or local name when available
- Romanisation when useful
- Category
- Likely cuisines or regions
- Taste and explanation
- Common uses
- Three recipe ideas
- Beginner-friendly recommendation
- Warnings or uncertainties
- Model profile
- Latency
- Estimated cost
- Schema-validity status
- Cache status when available

Warnings, uncertainty, and schema-related failure states SHOULD be visible to the user.

## API Client Boundary

Frontend API code SHOULD be centralized behind a small client module once the app is scaffolded.

The API client MAY know backend routes and response shapes. It MUST NOT know provider credentials, provider-specific payloads, or prompt details.

## Routing Direction

The initial app MAY be a single-page flow with:

- Upload/select state
- Loading state
- Result state
- Error state

A comparison route or view MAY be added later for multi-model evaluation.

## PWA Direction

PWA support SHOULD be added after the core upload/result path works. PWA support MUST NOT block Day 1 or Day 2 milestones.

The app SHOULD remain usable in a normal mobile browser before PWA install support is added.
