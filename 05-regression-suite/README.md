# Regression Suite: Score Tool Choice and Final Answer Separately

**A small regression suite for a Strands agent that produces two independent scores per case: did it call the right tool, and did it write a good answer. A single blended score hides both failures, so this keeps them apart and lets each one fail on its own in CI.**

## Why two scores

An agent can pick the correct tool and still write a poor answer, or write a fluent answer off the wrong tool. Blending tool choice and answer quality into one number hides which half broke. This suite reports them separately:

- **Tool choice** is deterministic and free: it checks the agent's tool trajectory against the ground truth in `shared_travel_tools.py`, using `tools_use_extractor`. No judge model, no cost.
- **Final answer** is scored by an `OutputEvaluator` rubric (LLM judge), independent of which tool ran.

## Files

| File | Purpose |
|------|---------|
| `regression_suite.py` | Runs 10 ground-truth queries, scores tool choice and final answer separately |
| `requirements.txt` | Python dependencies |

The 10 tools and the query-to-tool ground truth are reused from `shared_travel_tools.py` at the repo root, the same toolset the other evaluation demos use.

## Run the suite

```bash
pip install -r requirements.txt
export OPENAI_API_KEY=...   # judge model for final-answer scoring
python regression_suite.py
```

You get a tool-choice pass count (X/10 correct) and a per-case final-answer mean, reported separately. Wire this into CI and fail the build if either metric drops below your threshold.

## Notes

- The judge model defaults to `gpt-4o-mini`. Change `MODEL_ID` to use another OpenAI model.
- Tool-choice scoring makes no judge calls, so it stays free and deterministic even if you drop the answer rubric.

---

## Contributing

Contributions are welcome! See [CONTRIBUTING](../CONTRIBUTING.md) for more information.

---

## Security

If you discover a potential security issue in this project, notify AWS/Amazon Security via the [vulnerability reporting page](https://aws.amazon.com/security/vulnerability-reporting/). Please do **not** create a public GitHub issue.

---

## License

This library is licensed under the MIT-0 License. See the [LICENSE](../LICENSE) file for details.
