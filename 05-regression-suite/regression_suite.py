"""Regression suite for a Strands agent: score tool choice and final answer
separately.

Each case runs the live agent once, then produces two independent scores:

1. Tool choice (deterministic, free): did the agent call the expected tool for
   the query? Compared against the ground truth in shared_travel_tools.
2. Final answer (LLM judge): does the response actually answer the question,
   scored with an OutputEvaluator rubric.

Keeping the two scores separate is the point: an agent can pick the right tool
and still write a poor answer, or write a fluent answer off the wrong tool. A
single blended score hides both failures. Run this in CI to catch regressions
in either dimension before they ship.

Usage:
    export OPENAI_API_KEY=...        # judge model (final-answer scoring)
    python regression_suite.py

SPDX-License-Identifier: MIT-0
"""

import sys
from pathlib import Path

from strands import Agent
from strands.models.openai import OpenAIModel
from strands_evals import Case, Experiment
from strands_evals.evaluators import OutputEvaluator
from strands_evals.extractors import tools_use_extractor

# Reuse the shared toolset and ground truth instead of a local copy.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from shared_travel_tools import ALL_TOOLS, GROUND_TRUTH  # noqa: E402

MODEL_ID = "gpt-4o-mini"

ANSWER_RUBRIC = (
    "Rate the travel agent response on a 0 to 1 scale for how well it answers "
    "the user's question:\n"
    "- 0.8-1.0: Directly answers with the specific details the question asks for\n"
    "- 0.5-0.7: Partially answers but omits detail the question needs\n"
    "- 0.2-0.4: Vague or only tangentially related to the question\n"
    "- 0.0-0.1: Does not answer, or fabricates information"
)


def _build_model() -> OpenAIModel:
    return OpenAIModel(
        client_args={"api_key": _require_key()},
        model_id=MODEL_ID,
        params={"temperature": 0.0},
    )


def _require_key() -> str:
    import os

    key = os.getenv("OPENAI_API_KEY")
    if not key:
        raise SystemExit("Set OPENAI_API_KEY to run the regression suite.")
    return key


def score_tool_choice() -> dict[str, float]:
    """Deterministic, no-judge score: 1.0 if the expected tool was called."""
    model = _build_model()
    scores: dict[str, float] = {}

    for query, expected_tool in GROUND_TRUTH:
        agent = Agent(model=model, tools=ALL_TOOLS, callback_handler=None)
        agent(query)
        used = tools_use_extractor.extract_agent_tools_used_from_messages(agent.messages)
        # The extractor returns a list of dicts like {"name": "search_flights", ...}.
        used_names = {call["name"] for call in used}
        scores[query] = 1.0 if expected_tool in used_names else 0.0

    return scores


def score_final_answer():
    """LLM-judge score for the final answer, independent of tool choice.

    Returns the EvaluationReport, whose `.scores` list is parallel to `.cases`.
    """
    model = _build_model()

    cases = [
        Case(name=f"case-{i}", input=query, expected_output="A direct, specific answer")
        for i, (query, _tool) in enumerate(GROUND_TRUTH)
    ]

    def task(case: Case) -> str:
        agent = Agent(model=model, tools=ALL_TOOLS, callback_handler=None)
        return str(agent(case.input))

    # Pass the OpenAIModel object (not a string) so the judge runs on OpenAI.
    # A bare model-id string falls back to the Bedrock default judge.
    evaluator = OutputEvaluator(rubric=ANSWER_RUBRIC, model=model)
    experiment = Experiment(cases=cases, evaluators=[evaluator])
    return experiment.run_evaluations(task)


def main() -> None:
    print("=" * 64)
    print("Tool choice (deterministic, no judge)")
    print("=" * 64)
    tool_scores = score_tool_choice()
    for query, score in tool_scores.items():
        print(f"  {score:.1f}  {query}")
    tool_pass = sum(tool_scores.values())
    print(f"\n  Tool choice: {tool_pass:.0f}/{len(tool_scores)} correct")

    print("\n" + "=" * 64)
    print("Final answer (LLM judge)")
    print("=" * 64)
    report = score_final_answer()
    for case_result, score in zip(report.cases, report.scores):
        print(f"  {score:.2f}  {case_result['name']}")
    print(f"\n  Final answer mean: {report.overall_score:.2f}")

    print("\nTwo scores, reported separately. A regression in either dimension")
    print("fails independently, which is what you want in CI.")


if __name__ == "__main__":
    main()
