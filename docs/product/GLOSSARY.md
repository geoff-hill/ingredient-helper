# Glossary

This glossary defines project terms used across documentation, code, reviews, and future tests.

## Analysis

A backend operation that accepts an ingredient image, runs a model profile, validates the structured output, records metadata, and returns an analysis response.

## Analysis Metadata

Engineering data returned with an analysis, such as model profile, latency, estimated cost, schema-validity status, and cache status.

## Analysis Result

The validated ingredient explanation returned inside an analysis response.

## Backend

The FastAPI service that owns upload validation, provider calls, schema validation, metadata, logging, and future persistence.

## Business Rule

A stable product rule that defines product behaviour or policy. Business rules sit between capabilities and implementation details.

## Cache Status

Metadata describing whether an analysis result came from cache. Initial expected values are `hit`, `miss`, or another documented backend value.

## Direct Upload

A local-development upload flow where the browser sends an image directly to the FastAPI backend, usually as multipart form data.

## Evaluation

The process of comparing model profiles or outputs using dimensions such as accuracy, usefulness, latency, cost, schema validity, retry count, and user rating.

## Frontend

The React, Vite, and Tailwind mobile-first web app that lets a user select or capture an image and view analysis results.

## Ingredient

The food product, produce item, sauce, dried good, preserved item, paste, jar, packet, or similar item the user wants to identify.

## Local Model

A model run through local development tooling such as Ollama. Local models are local-only unless a safer architecture is explicitly approved.

## Model Profile

A named backend configuration for a model integration. A model profile identifies provider, model, cost assumptions, capabilities, and other provider-specific behaviour.

## OpenRouter

The intended initial hosted model-provider path for one cheap multimodal model profile.

## Presigned Upload

A cloud upload flow where the backend issues a short-lived upload URL and backend-generated object key, then the browser uploads the image directly to private object storage.

## PWA

Progressive Web App. For this project, PWA support is a later enhancement after the core mobile browser upload/result flow works.

## Schema Validity

Whether the model output successfully validates against the backend's structured response schema.

## Structured Output

JSON-like model output that conforms to the backend's expected schema before being returned to the frontend.

## Week One

The first implementation phase focused on a local, mobile-first, end-to-end demo: photo upload, backend analysis, one model profile, structured result display, and AI engineering metadata.
