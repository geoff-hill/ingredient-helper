# Documentation Map

This repository uses a small documentation set instead of heavyweight specifications.

The canonical documents live under `docs/product`, `docs/project`, `docs/engineering`, and in stack-specific subdirectories. Root `README.md` remains the repository entry point. `AGENTS.md` files remain at the root and stack subdirectories because Codex expects that convention.

## Product Documents

Product documents describe what Ingredient Helper is and how it should behave.

- [README](../README.md): project overview and entry point.
- [Capabilities](product/CAPABILITIES.md): product and engineering capabilities with lightweight acceptance criteria.
- [Business rules](product/BUSINESS_RULES.md): stable product behaviour and policy rules.
- [Glossary](product/GLOSSARY.md): shared vocabulary.

## Project Documents

Project documents describe how work is planned, reviewed, and explained over time.

- [Plan](project/PLAN.md): week-one milestones and current implementation slice.
- [Decisions](project/DECISIONS.md): lightweight decision log for significant choices.
- [Repository instructions](../AGENTS.md): operating rules for agents and contributors.

## Engineering Documents

Engineering documents describe system constraints and stack-specific implementation boundaries.

- [System architecture](engineering/ARCHITECTURE.md): authoritative system-wide architecture constraints.
- [Frontend architecture](../frontend/ARCHITECTURE.md): frontend-specific architecture.
- [Backend architecture](../backend/ARCHITECTURE.md): backend-specific architecture.
- [Infrastructure architecture](../infra/ARCHITECTURE.md): future cloud architecture and deployment constraints.
- [Frontend README](../frontend/README.md): frontend overview.
- [Backend README](../backend/README.md): backend overview.
- [Infrastructure README](../infra/README.md): infrastructure overview.

## What Not To Add Yet

Do not add heavyweight documents such as separate functional specs, business requirements specs, nonfunctional requirements specs, feature matrices, traceability matrices, or epic/story/task backlogs unless the project genuinely outgrows this structure.

Feature roadmap details should stay in `docs/project/PLAN.md` until a separate feature list becomes useful.

Manual and automated acceptance evidence should be tied back to `docs/product/CAPABILITIES.md` acceptance criteria.
