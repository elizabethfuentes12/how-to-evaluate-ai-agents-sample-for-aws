# AGENTS.md

## What this repo is
Sample demos (notebooks + scripts) for evaluating AI agents built with Strands Agents:
hallucinations, trajectories, resilience, safety, tool use, LLM judges, cost. 21 independent demos.

## Structure
- `00-blog-framework-comparison/`: Strands Evals vs PydanticAI Evals vs DeepEval.
- `detect-hallucinations/`, `evaluate-agent-trajectories/`, `evaluate-resilience/`, `evaluate-safety-alignment/`,
  `evaluate-tool-use/`, `evaluate-with-llm-judges/`, `measure-cost-performance/`: each has numbered demos
  with their own `requirements.txt`, `README.md` and notebook. Group-level READMEs have no requirements file.

## Commands (per demo, from the demo folder)
```bash
python3.11 -m venv .venv && source .venv/bin/activate
pip install --upgrade pip      # needed for 00: pip 23 backtracks for 15+ min
pip install -r requirements.txt && pip check
```
Demos use OpenAI (`OPENAI_API_KEY`) by default; 00 also uses Bedrock. Do not use Docker.

## Dependencies
- All `requirements.txt` pin exact versions. Common set: strands-agents 1.69.0, boto3 1.45.0, matplotlib 3.11.2, nest-asyncio 1.6.0.
- Python 3.11+ is the real minimum: matplotlib 3.11.2, pandas 3.1.2 and pydantic-ai 2.81.0 require >=3.11.
  Only `evaluate-resilience/02-red-teaming` (no matplotlib) still installs on 3.10.
- strands-agents-evals is 1.13.2 everywhere except 00, which pins 1.5.0: every deepeval release pins `rich<15`,
  while strands-agents-evals >=1.6.0 needs `rich>=15`. 1.5.0 is the newest evals that coexists with deepeval 4.3.7.
- litellm 1.112.3 is pinned on purpose (7-day cooldown); a newer one exists.

## Conventions
- Never commit account IDs, keys or profile names. Notebooks must be saved without outputs containing IDs.
- Zsh needs quotes around extras: `pip install "strands-agents[openai]"`.

## State
Verified 2026-08: all 21 requirements install, pass `pip check` and import on Python 3.11; 20 of 21 fail on 3.10.
Bedrock model `anthropic.claude-sonnet-4-20250514-v1:0` is end-of-life (used in 00 README and detect-hallucinations/01 notebook+README).
