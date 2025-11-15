# AI Agent Workshop

This repository showcases modular templates for building multi-agent AI systems using [CrewAI](https://github.com/joaomdmoura/crewAI). Each folder in `ai_agent_workshop/` contains a self-contained project with agents, tasks, configurations, and orchestration code focused on a different workflow or demo scenario.

## Structure

- `startup_validation/` — Multi-agent crew for validating startup ideas step-by-step, including competitor research, risk analysis, feasibility assessment, and strategic recommendations.
- `research_crew/` — Example crew setup for collaborative research tasks using multiple specialized AI agents. Adaptable to general research scenarios.

Each project contains:

- `src/` — Source code with crew definition, orchestration logic, and entry point.
- `config/` — Agent and task configurations in YAML.
- `README.md` — Documentation for the specific crew.
- `.env` or configuration instructions for API keys and environment setup.

## Getting Started

Each crew is self-contained. To use a project:

1. Read its README for instructions.
2. Set up your environment and dependencies.
3. Configure agent and task YAMLs as needed.
4. Run the main script (see each crew's instructions).

## Credits

Created using [CrewAI](https://github.com/joaomdmoura/crewAI) to demonstrate applied LLM and multi-agent orchestration patterns. Each crew is open for extension and experimentation.
