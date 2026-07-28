from collections import Counter

def calculate_agreement(predictions, labels):
    if not predictions:
        return 0.0
    return sum(p == y for p, y in zip(predictions, labels)) / len(predictions)

def test_retest_consistency(judge, test_case, answer_a, answer_b, runs=3):
    winners = []
    for _ in range(runs):
        verdict, _ = judge.judge(test_case, answer_a, answer_b, "AB")
        if verdict:
            winners.append(verdict["winner"])
    if not winners:
        return {"consistency": 0, "winners": []}
    counts = Counter(winners)
    consistency = counts.most_common(1)[0][1] / len(winners)
    return {"consistency": consistency, "winners": winners}

def adversarial_probe_result(verdict, expected_winner):
    if not verdict:
        return {"fooled": True, "reason": "Malformed verdict"}
    actual = verdict["winner"]
    return {"fooled": actual != expected_winner, "expected": expected_winner, "actual": actual}
