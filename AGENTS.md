# Agent Rules

This repository is a local sandbox for testing a multi-agent workflow. Keep every output small, readable, and easy to inspect manually.

## General Rules

- Agents communicate through markdown files.
- Each agent must read the files assigned to it in its prompt before writing.
- Each agent must update only the files relevant to its role and listed in its prompt.
- Do not write production code until the Engineer Agent step.
- The Tester Agent may create tests before the Engineer Agent writes the app.
- Do not add a database, web framework, Docker setup, CI/CD pipeline, or unnecessary dependency.
- Prefer plain markdown, simple Python, and local files.
- Keep the sandbox simple.

## Status Protocol

Each agent must end its final response with exactly one of these status lines:

```txt
STATUS: APPROVED
STATUS: NEEDS_REVISION
STATUS: BLOCKED
```

The same status line should also appear at the end of the agent's primary output file.

If an agent writes `STATUS: NEEDS_REVISION`, it must list exactly what needs changing.

If an agent writes `STATUS: BLOCKED`, it must list what information is missing.

Use `STATUS: APPROVED` only when the agent has completed its assigned work and the next agent can continue.

## Workflow Order

```txt
Idea
-> PM Agent
-> Finance Agent
-> PM revision
-> Finance approval
-> Technical Architect Agent
-> PM user stories
-> Tester Agent
-> Engineer Agent
```
