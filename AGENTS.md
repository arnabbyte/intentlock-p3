# AGENTS.md

Project rules for IntentLock:

- Read `docs/specs` first before implementing features.
- Never edit `src/intentlock/schemas.py`.
- The gate is plain deterministic Python with no LLM calls or network access.
- Target Python 3.11+, use type hints, Pydantic v2, and keep code `ruff`-clean.
- Do not add any new dependency without asking first.
- Write tests for changes and run `make test` before finishing.
- Never hard-code keys or secrets; all configuration comes from environment variables.
- All data in the repository is synthetic.
- Use small commits, never force-push, and never touch `main`.
