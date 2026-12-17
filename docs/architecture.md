# Architecture notes

## Context

This reference implementation addresses **AI Agent Frameworks** with a small Rust service boundary.

## Extension points

1. Add an adapter under `src/agent_weave/adapters/` for external providers.
2. Keep provider failures mapped to typed domain errors.
3. Add structured logging and metrics at the application boundary.
4. Keep secrets in environment variables or a managed secret store.

## Operational baseline

Run tests before packaging, pin dependencies for releases, and add CI only after the repository-specific checks are stable.
