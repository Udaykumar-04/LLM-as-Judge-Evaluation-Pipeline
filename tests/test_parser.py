from app.parser import parse_verdict

def test_valid_json():
    response = """{
      "criteria": {
        "correctness": {
          "score_a": 4,
          "score_b": 5,
          "rationale": "B is more correct."
        }
      },
      "overall_score_a": 4,
      "overall_score_b": 5,
      "winner": "B",
      "confidence": 0.9,
      "overall_rationale": "B is better."
    }"""
    result = parse_verdict(response)
    assert result is not None
    assert result["winner"] == "B"

def test_markdown_json():
    response = """```json
    {
      "criteria": {
        "correctness": {
          "score_a": 4,
          "score_b": 5,
          "rationale": "B is correct."
        }
      },
      "overall_score_a": 4,
      "overall_score_b": 5,
      "winner": "B",
      "confidence": 0.8,
      "overall_rationale": "B wins."
    }
    ```"""
    assert parse_verdict(response) is not None

def test_malformed_json():
    assert parse_verdict("This is not valid JSON.") is None
