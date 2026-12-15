# AGENTS.md

Sample notebooks for evaluating AI agents (Strands Agents evals, RAGAS, cost tracking, safety, resilience). Each demo lives in its own folder with a notebook, README and `requirements.txt`.

## Layout
- `detect-hallucinations/`, `evaluate-*/`, `measure-cost-performance/`, `00-blog-framework-comparison/`: one subfolder per demo (`NN-name/NN-name.ipynb`, `README.md`, `requirements.txt`).
- `detect-hallucinations/01-strands-vs-ragas-hallucination/test_data.py`: shared test cases.

## Run
```bash
python3 -m venv .venv && source .venv/bin/activate   # Python 3.10+ (tested on 3.10 and 3.13)
pip install -r requirements.txt                      # inside the demo folder
export OPENAI_API_KEY=...                            # needed by the hallucination and token-cost demos
papermill NN-name.ipynb out.ipynb                    # headless run (pip install papermill ipykernel)
```

## Conventions
- Notebooks are committed without outputs. Never commit outputs, account IDs, keys or profile names (public repo).
- Judge model for the RAGAS/Strands hallucination demo: `gpt-4o-mini` (OpenAI). The old Bedrock `anthropic.claude-sonnet-4-20250514-v1:0` is end-of-life. OpenAI lists `gpt-4o-mini` with shutdown date 2027-01-14, so plan a replacement.
- `ragas.evaluate()` does not accept `ragas.metrics.collections` metrics: call `ascore()`/`abatch_score()`.
- Strands agent metrics accumulate per agent: create a new `Agent` per query for per-query token counts. OpenAI models report `latencyMs` as 0, so the token-cost demo uses wall-clock time.

## State
- Verified by running `01-strands-vs-ragas-hallucination` and `01-token-cost-tracking` end to end. Hallucination demo gets 2/5 detections for both frameworks with `gpt-4o-mini` at threshold 0.5.
