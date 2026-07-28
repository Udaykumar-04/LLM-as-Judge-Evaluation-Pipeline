import json

def build_pairwise_prompt(test_case, answer_a, answer_b, order="AB"):
    criteria = test_case.criteria or [
        "correctness", "faithfulness", "completeness",
        "instruction_following", "tone", "safety"
    ]
    expected = test_case.expected_output or "None provided."
    first_label = "A" if order == "AB" else "B"
    second_label = "B" if order == "AB" else "A"
    first_answer = answer_a if order == "AB" else answer_b
    second_answer = answer_b if order == "AB" else answer_a

    return f"""
You are an independent LLM evaluator.

Compare two answers using the rubric.

BIAS RULES:
1. Do not prefer longer answers merely because they are longer.
2. Do not prefer the first answer.
3. Do not infer quality from style alone.
4. Do not reward confidence without factual evidence.
5. Evaluate each criterion independently.
6. Give concrete evidence for every criterion.
7. Penalize unsupported verbosity.
8. Prioritize correctness over style.

INPUT:
{test_case.input}

SYSTEM PROMPT:
{test_case.system_prompt}

EXPECTED OUTPUT / REFERENCE:
{expected}

ANSWER {first_label}:
{first_answer}

ANSWER {second_label}:
{second_answer}

CRITERIA:
{json.dumps(criteria, indent=2)}

SCORING:
1 = Very poor
2 = Poor
3 = Acceptable
4 = Good
5 = Excellent

Return ONLY valid JSON with:
{{
  "criteria": {{
    "criterion_name": {{
      "score_a": 1,
      "score_b": 1,
      "rationale": "Concrete evidence-based explanation."
    }}
  }},
  "overall_score_a": 1,
  "overall_score_b": 1,
  "winner": "A",
  "confidence": 0.0,
  "overall_rationale": "Evidence-based summary."
}}

The winner must be A, B, or TIE.
Do not include Markdown.
"""
