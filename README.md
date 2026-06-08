# Multi-Agent Project Builder Sandbox

This repository is a local sandbox for testing a markdown-based multi-agent project builder workflow with Codex CLI.

The demo idea is intentionally small: a command-line habit tracker. The goal is to test the agent handoff process, not to build a polished product.

## Workflow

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

Agents communicate by reading and updating markdown files. Production code should only be created during the Engineer Agent step.

## File Structure

```txt
.
├── README.md
├── AGENTS.md
├── idea.md
├── prompts/
│   ├── 01-pm-agent.md
│   ├── 02-finance-agent.md
│   ├── 03-pm-revision-agent.md
│   ├── 04-finance-rereview-agent.md
│   ├── 05-technical-architect-agent.md
│   ├── 06-user-stories-agent.md
│   ├── 07-tester-agent.md
│   └── 08-engineer-agent.md
├── product/
│   ├── product-doc.md
│   ├── roadmap.md
│   └── assumptions.md
├── finance/
│   ├── financial-model.md
│   ├── go-no-go-review.md
│   └── risks.md
├── technical/
│   ├── architecture.md
│   ├── code-structure.md
│   ├── data-model.md
│   └── api-design.md
├── delivery/
│   ├── user-stories.md
│   ├── backlog.md
│   └── acceptance-criteria.md
├── testing/
│   ├── test-plan.md
│   └── test-cases.md
└── build/
    ├── implementation-log.md
    └── decisions.md
```

The Tester Agent may also create `test_habit_tracker.py`.

The Engineer Agent may also create `habit_tracker.py` and a local runtime data file such as `habit_data.json`.

## Run The Agent Prompts

From a shell that supports `cat`:

```bash
codex "$(cat prompts/01-pm-agent.md)"
codex "$(cat prompts/02-finance-agent.md)"
codex "$(cat prompts/03-pm-revision-agent.md)"
codex "$(cat prompts/04-finance-rereview-agent.md)"
codex "$(cat prompts/05-technical-architect-agent.md)"
codex "$(cat prompts/06-user-stories-agent.md)"
codex "$(cat prompts/07-tester-agent.md)"
codex "$(cat prompts/08-engineer-agent.md)"
```

PowerShell equivalent:

```powershell
codex (Get-Content -Raw prompts/01-pm-agent.md)
codex (Get-Content -Raw prompts/02-finance-agent.md)
codex (Get-Content -Raw prompts/03-pm-revision-agent.md)
codex (Get-Content -Raw prompts/04-finance-rereview-agent.md)
codex (Get-Content -Raw prompts/05-technical-architect-agent.md)
codex (Get-Content -Raw prompts/06-user-stories-agent.md)
codex (Get-Content -Raw prompts/07-tester-agent.md)
codex (Get-Content -Raw prompts/08-engineer-agent.md)
```

## Run The Demo App

After the Engineer Agent has created `habit_tracker.py`:

```bash
python habit_tracker.py add "Drink water"
python habit_tracker.py list
python habit_tracker.py done "Drink water"
python habit_tracker.py streak "Drink water"
```

## Run Tests

After the Tester Agent has created `test_habit_tracker.py` and the Engineer Agent has implemented the app:

```bash
python -m unittest test_habit_tracker.py
```

## Constraints

- Keep the project small and readable.
- Avoid unnecessary dependencies.
- Do not set up a database.
- Do not set up a web framework.
- Do not add Docker.
- Do not add CI/CD.
- Do not over-engineer.
