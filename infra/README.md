# Ingredient Helper Infrastructure

Infrastructure is a later concern for Ingredient Helper. The week-one local demo should not depend on cloud deployment.

When infrastructure is introduced, it should support a small, controlled portfolio demo while preserving upload security, cost controls, and the frontend/backend boundary.

## Local Documents

- [Infrastructure architecture](ARCHITECTURE.md): cloud shape, upload security, cost controls, and local model boundaries.
- [Infrastructure instructions](AGENTS.md): local working rules for infrastructure changes.
- [Capabilities](../docs/product/CAPABILITIES.md): product and engineering capabilities with acceptance criteria.
- [Business rules](../docs/product/BUSINESS_RULES.md): stable product behaviour and policy rules.
- [Glossary](../docs/product/GLOSSARY.md): shared vocabulary.
- [Decisions](../docs/project/DECISIONS.md): project decision log.
- [System architecture](../docs/engineering/ARCHITECTURE.md): repository-wide architecture constraints.
- [Repository instructions](../AGENTS.md): repository-wide working rules.

## Likely Future Cloud Shape

The likely AWS serverless direction is:

- S3 static frontend
- API Gateway HTTP API
- Lambda FastAPI backend via Mangum
- Private S3 image upload and storage
- DynamoDB analysis/result persistence
- CloudWatch logs
- External AI API provider such as OpenRouter

## Week-One Stance

Do not add cloud infrastructure for the first local vertical slice unless explicitly approved.

The first slice should focus on:

- React frontend
- FastAPI backend
- `GET /health`
- Frontend-to-backend communication
- Documented local development loop

## Safety Notes

- Do not create public buckets.
- Do not expose Ollama or other local model runtimes to the internet.
- Do not commit secrets.
- Use short-lived presigned upload URLs for future cloud image uploads.
- Add rate limits or daily caps before public demo use.
- Log estimated model cost per request.
