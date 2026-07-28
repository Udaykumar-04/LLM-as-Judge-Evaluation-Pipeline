import statistics
from .bias import analyze_position_bias
from .models import CaseResult, SuiteReport

class Evaluator:
    def __init__(self, judge):
        self.judge = judge

    def evaluate_case(self, test_case, answer_a, answer_b):
        verdict_ab, response_ab = self.judge.judge(test_case, answer_a, answer_b, "AB")
        verdict_ba, response_ba = self.judge.judge(test_case, answer_a, answer_b, "BA")

        if not verdict_ab or not verdict_ba:
            return None, {"error": "Judge failed to produce valid JSON."}

        bias = analyze_position_bias(verdict_ab, verdict_ba)
        result = CaseResult(
            test_case_id=test_case.id,
            winner_ab=verdict_ab["winner"],
            winner_ba=verdict_ba["winner"],
            final_winner=bias.final_winner,
            position_flip=bias.position_flip,
            score_a=verdict_ab["overall_score_a"],
            score_b=verdict_ab["overall_score_b"],
            confidence=verdict_ab["confidence"],
        )
        return result, {
            "verdict_ab": verdict_ab,
            "verdict_ba": verdict_ba,
            "position_note": bias.position_note,
            "tokens": response_ab.get("total_tokens", 0) + response_ba.get("total_tokens", 0),
        }

    def evaluate_suite(self, cases, answers_a, answers_b):
        results = []
        total_tokens = 0

        for case in cases:
            result, metadata = self.evaluate_case(case, answers_a[case.id], answers_b[case.id])
            if result:
                results.append(result)
                total_tokens += metadata.get("tokens", 0)

        total = len(results)
        a_wins = sum(r.final_winner == "A" for r in results)
        b_wins = sum(r.final_winner == "B" for r in results)
        ties = sum(r.final_winner == "TIE" for r in results)

        if total:
            mean_a = statistics.mean(r.score_a for r in results)
            mean_b = statistics.mean(r.score_b for r in results)
            flip_rate = sum(r.position_flip for r in results) / total
        else:
            mean_a = mean_b = flip_rate = 0

        if b_wins > a_wins:
            winner = "B"
        elif a_wins > b_wins:
            winner = "A"
        elif mean_b > mean_a:
            winner = "B"
        elif mean_a > mean_b:
            winner = "A"
        else:
            winner = "TIE"

        report = SuiteReport(
            total_cases=total,
            a_wins=a_wins,
            b_wins=b_wins,
            ties=ties,
            a_win_rate=a_wins / total if total else 0,
            b_win_rate=b_wins / total if total else 0,
            tie_rate=ties / total if total else 0,
            mean_score_a=mean_a,
            mean_score_b=mean_b,
            position_flip_rate=flip_rate,
            judge_calls=total * 2,
            judge_tokens=total_tokens,
            winner=winner,
        )
        return report, results
