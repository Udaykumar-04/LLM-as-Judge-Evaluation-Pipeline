from app.providers import LLMProvider
from app.logger import AuditLogger
from app.judge import LLMJudge
from app.evaluator import Evaluator
from app.models import TestCase

def test_evaluation():
    provider = LLMProvider(provider="mock", model="mock")
    logger = AuditLogger("logs/test.jsonl")
    judge = LLMJudge(provider, logger)
    evaluator = Evaluator(judge)
    case = TestCase(id="test", input="What is Python?", system_prompt="Be concise.")
    result, metadata = evaluator.evaluate_case(
        case,
        "Python is a programming language.",
        "Python is a programming language used widely."
    )
    assert result is not None
    assert result.final_winner in ["A", "B", "TIE"]
