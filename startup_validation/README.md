# Startup Validation Crew

This project implements an automated "Startup Validation Crew" using CrewAI, which leverages advanced language models and agents to systematically validate startup ideas.

## Overview

The crew is composed of four specialized agents, each carrying out a core step in startup validation:

1. **Competitor Researcher**

   - **Role:** Identifies and analyzes all direct and indirect competitors for a given startup idea.
   - **Output:** Structured competitor analysis report highlighting the competitive landscape, strengths, weaknesses, and opportunities.

2. **Risk Analyst**

   - **Role:** Evaluates the risks associated with the startup idea (market, operational, financial, technological, legal).
   - **Output:** Comprehensive risk report detailing risks, potential impacts, and mitigation strategies.

3. **Feasibility Checker**

   - **Role:** Assesses operational, financial, and technical feasibility based on prior reports and available data.
   - **Output:** Clear feasibility assessment with supporting justification.

4. **Business Strategist**
   - **Role:** Synthesizes outputs from all previous agents to offer actionable strategic recommendations for improvement.
   - **Output:** Strategic improvement report with at least 5 concrete recommendations and a next-steps roadmap.

The process is orchestrated sequentially to ensure that each report builds on the insights of prior analyses.

## How It Works

- **Configuration:**

  - Agent personalities, goals, and backgrounds are defined in `config/agents.yaml`.
  - Task descriptions, prompts, and agent-to-task mappings are in `config/tasks.yaml`.

- **Crew Orchestration:**  
  The crew is defined in [`crew.py`](src/startup_validation/crew.py), where each agent and its tasks are instantiated with access to a shared LLM. The process runs stepwise: competitor research → risk analysis → feasibility check → business strategy.

- **Execution:**  
  You can run the crew or train/test it locally by executing the appropriate commands in [`main.py`](src/startup_validation/main.py).

## Usage

### 1. Install Requirements

```bash
pip install -r requirements.txt
```

### 2. Set Up Environment

Provide your API keys in a `.env` file, for example:

```
OPEN_ROUTER_API_KEY=your_key_here
MODEL=your_model_name_here
BASE_URL=https://api.openrouter.ai/v1/
```

### 3. Run the Crew

```bash
python src/startup_validation/main.py run
```

You can customize the startup idea and other inputs in `main.py`, or extend it to take user input.

### 4. Output

- Each major task will produce a report, with the final business strategy report saved as `strategic_report.md` in the project directory.

## Folder Structure

- `src/startup_validation/crew.py` &mdash; Crew definition and agent/task orchestration
- `src/startup_validation/config/agents.yaml` &mdash; Agent personalities and goals
- `src/startup_validation/config/tasks.yaml` &mdash; Task prompts and assignment
- `src/startup_validation/main.py` &mdash; Entry point for running or training the crew

## Customization

To adapt the crew for your own ideas:

- Edit or add agent definitions in `agents.yaml`.
- Tweak task prompts or output formats in `tasks.yaml`.
- Point `main.py` to your startup idea or pass inputs programmatically.

## Example: Sample Startup Idea

```yaml
startup_idea: "A platform that allows small local shops to offer 10-minute delivery using crowdsourced campus delivery partners."
```

This will trigger a four-step validation process and generate actionable feedback for the idea.

## References

- [CrewAI Documentation](https://docs.crewai.com/)
- [OpenRouter API](https://openrouter.ai/)

---

**Created with [CrewAI](https://github.com/joaomdmoura/crewAI) for automated, multi-agent startup validation.**
