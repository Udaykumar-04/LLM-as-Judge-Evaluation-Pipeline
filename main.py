import json
import argparse
from app.config import load_config
from app.providers import LLMProvider
from app.logger import AuditLogger
from app.judge import LLMJudge
from app.evaluator import Evaluator
from app.models import TestCase
from app.reports import save_json

def load_suite(path):
    with open(path, "r", encoding="utf-8") as file:
        data = json.load(file)
    return [TestCase.model_validate(item) for item in data]

def main():
    parser = argparse.ArgumentParser(description="LLM-as-Judge Evaluation Pipeline")
    parser.add_argument("--suite", default="data/test_suite.json")
    args = parser.parse_args()

    config = load_config()
    suite = load_suite(args.suite)
    print(f"Loaded {len(suite)} test cases.")

    generator_provider = LLMProvider(
        config.generator_provider, config.generator_model,
        config.generator_api_key, config.generator_base_url
    )
    judge_provider = LLMProvider(
        config.judge_provider, config.judge_model,
        config.judge_api_key, config.judge_base_url
    )

    logger = AuditLogger()
    judge = LLMJudge(judge_provider, logger)
    evaluator = Evaluator(judge)

    answers_a = {}
    answers_b = {}

    for case in suite:
        if case.model_output:
            answers_a[case.id] = case.model_output
        else:
            response_a = generator_provider.generate(case.system_prompt, case.input)
            answers_a[case.id] = response_a["text"]

        answers_b[case.id] = answers_a[case.id] + "\nAdditional explanation."

    report, results = evaluator.evaluate_suite(suite, answers_a, answers_b)

    save_json(report.model_dump(), "results/suite_report.json")
    save_json([result.model_dump() for result in results], "results/case_results.json")

    print("\n==============================")
    print("LLM-AS-JUDGE EVALUATION")
    print("==============================")
    print(f"Total cases: {report.total_cases}")
    print(f"A wins: {report.a_wins}")
    print(f"B wins: {report.b_wins}")
    print(f"Ties: {report.ties}")
    print(f"A win rate: {report.a_win_rate:.2%}")
    print(f"B win rate: {report.b_win_rate:.2%}")
    print(f"Mean score A: {report.mean_score_a:.2f}")
    print(f"Mean score B: {report.mean_score_b:.2f}")
    print(f"Position flip rate: {report.position_flip_rate:.2%}")
    print(f"Judge calls: {report.judge_calls}")
    print(f"Judge tokens: {report.judge_tokens}")
    print(f"\nFINAL WINNER: {report.winner}")
    print("\nReports saved to results/")

if __name__ == "__main__":
    main()
