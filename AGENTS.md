# AGENTS.md

Sample demos (notebooks + scripts) for evaluating AI agents built with Strands Agents: hallucinations, trajectories, resilience, safety, tool use, LLM judges, cost. 21 independent demos, each with its own `requirements.txt`, `README.md` and notebook.

## Structure
- `00-blog-framework-comparison/`: Strands Evals vs PydanticAI Evals vs DeepEval.
- `detect-hallucinations/`, `evaluate-agent-trajectories/`, `evaluate-resilience/`, `evaluate-safety-alignment/`, `evaluate-tool-use/`, `evaluate-with-llm-judges/`, `measure-cost-performance/`: numbered demos (`NN-name/NN-name.ipynb`, `README.md`, `requirements.txt`). Group-level READMEs have no requirements file.
- `detect-hallucinations/01-strands-vs-ragas-hallucination/test_data.py`: shared test cases.

## Commands (per demo, from the demo folder)
```bash
python3.11 -m venv .venv && source .venv/bin/activate
pip install --upgrade pip      # needed for 00: pip 23 backtracks for 15+ min
pip install -r requirements.txt && pip check
export OPENAI_API_KEY=...      # hallucination and token-cost demos use OpenAI; 00 also uses Bedrock
papermill NN-name.ipynb out.ipynb   # headless run (pip install papermill ipykernel)
```
No Docker. In zsh, quote extras: `pip install "strands-agents[openai]"`.

## Dependencies
- All `requirements.txt` pin exact versions. Common set: strands-agents 1.69.0, boto3 1.45.0, matplotlib 3.11.2, nest-asyncio 1.6.0.
- Python 3.11+ is the real minimum: matplotlib 3.11.2, pandas 3.1.2 and pydantic-ai 2.81.0 require >=3.11. Only `evaluate-resilience/02-red-teaming` (no matplotlib) still installs on 3.10.
- strands-agents-evals is 1.13.2 everywhere except 00, which pins 1.5.0: every deepeval release pins `rich<15`, while strands-agents-evals >=1.6.0 needs `rich>=15`. 1.5.0 is the newest evals that coexists with deepeval 4.3.7.
- litellm 1.112.3 is pinned on purpose (7-day cooldown); a newer one exists.

## Conventions
- Public repo. Notebooks are committed without outputs. Never commit outputs, account IDs, keys or profile names.
- Judge model for the RAGAS/Strands hallucination demo: `gpt-6-luna` (OpenAI). The old Bedrock `anthropic.claude-sonnet-4-20250514-v1:0` is end-of-life (still mentioned in the 00 README and the detect-hallucinations/01 notebook and README). `gpt-4o-mini` (retired by OpenAI on 2027-01-14) was replaced by `gpt-6-luna`; the large model is `gpt-6.2-sol`.
- `ragas.evaluate()` does not accept `ragas.metrics.collections` metrics: call `ascore()`/`abatch_score()`.
- Strands agent metrics accumulate per agent: create a new `Agent` per query for per-query token counts. OpenAI models report `latencyMs` as 0, so the token-cost demo uses wall-clock time.

## State
- Verified 2026-08: all 21 requirements install, pass `pip check` and import on Python 3.11; 20 of 21 fail on 3.10.
- `01-strands-vs-ragas-hallucination` and `01-token-cost-tracking` were run end to end. The hallucination demo detected 2/5 for both frameworks with `gpt-4o-mini` at threshold 0.5 (historical; not re-run with `gpt-6-luna`).
