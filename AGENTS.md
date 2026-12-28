# AGENTS.md

Notebook demos for evaluating AI agents built with Strands Agents (Python 3.11+, strands-agents 1.69, strands-agents-evals 1.13). Each demo folder is independent, with its own `requirements.txt`, `README.md` and notebook.

## Commands

Run from the demo folder (`NN-name/` inside a group folder; `00-blog-framework-comparison/` is a demo itself):

```bash
uv venv --python 3.11 .venv && source .venv/bin/activate
uv pip install -r requirements.txt && uv pip check
export OPENAI_API_KEY=...        # most demos default to OpenAI models; some also use Bedrock
papermill NN-name.ipynb out.ipynb   # optional headless run; needs `uv pip install papermill ipykernel`
```

There is no test suite, linter or CI. A demo is done when its requirements install, `pip check` is clean and its notebook runs. With plain `pip`, run `pip install --upgrade pip` first (old pip backtracks for 15+ minutes on `00-`). In zsh, quote extras: `pip install "strands-agents[openai]"`.

## Gotchas

- Python 3.11 is the real minimum: matplotlib 3.11.2, pandas 3.1.2 and pydantic-ai 2.81.0 do not install on 3.10.
- Every `requirements.txt` pins exact versions. Keep the common pins identical across demos (strands-agents, strands-agents-evals, boto3, matplotlib) when bumping.
- `00-blog-framework-comparison` pins strands-agents-evals 1.5.0 on purpose: deepeval pins `rich<15`, and strands-agents-evals 1.6.0+ needs `rich>=15`.
- litellm 1.112.3 is pinned on purpose (release-age cooldown); a newer version exists.
- Default judge/test model is OpenAI `gpt-6-luna` (large: `gpt-6.2-sol`). `gpt-4o-mini` is retired and the Bedrock `anthropic.claude-sonnet-4-20250514-v1:0` is end-of-life; the `00` README and the `detect-hallucinations/01` notebook and README may still mention it.
- `ragas.evaluate()` does not accept `ragas.metrics.collections` metrics: call `ascore()` / `abatch_score()`.
- Strands agent metrics accumulate per agent: create a new `Agent` per query to get per-query token counts. OpenAI models report `latencyMs` as 0, so the token-cost demo uses wall-clock time.
- `detect-hallucinations/01-strands-vs-ragas-hallucination/test_data.py` holds shared test cases.

## Boundaries

- Always: commit notebooks without outputs; keep a demo's `requirements.txt` installable (`uv pip check`).
- Ask first: bumping a pinned version, adding a dependency, changing a default model.
- Never: commit notebook outputs, API keys, account IDs or AWS profile names.
