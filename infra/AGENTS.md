# Infrastructure Instructions

These instructions apply under `infra/`. They refine the root `AGENTS.md` and must not contradict it.

Do not add, change, or run deployment infrastructure without explicit approval.

Before changing infrastructure architecture, read:

1. Root `AGENTS.md`
2. `docs/product/CAPABILITIES.md`
3. `docs/product/BUSINESS_RULES.md`
4. `docs/product/GLOSSARY.md`
5. `docs/engineering/ARCHITECTURE.md`
6. `docs/project/DECISIONS.md`
7. This file
8. `infra/ARCHITECTURE.md`

## Scope

Infrastructure is not required for the first local vertical slice.

When introduced, infrastructure should support the smallest deployable demo while preserving upload security, cost controls, and frontend/backend separation.

## Safety Rules

- Do not deploy resources unless explicitly instructed.
- Do not create public buckets.
- Do not expose Ollama or local model runtimes to the internet.
- Do not commit secrets.
- Use least-privilege IAM.
- Prefer short-lived credentials and presigned URLs.
- Add cost controls for demo use.

## Expected Direction

Likely AWS serverless components:

- S3 static frontend
- API Gateway HTTP API
- Lambda FastAPI backend via Mangum
- Private S3 image storage
- DynamoDB analysis/result persistence
- CloudWatch logs

Infrastructure details should remain consistent with `infra/ARCHITECTURE.md`.
