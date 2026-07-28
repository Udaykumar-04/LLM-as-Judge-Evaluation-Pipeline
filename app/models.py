from typing import Dict, List, Optional, Any
from pydantic import BaseModel, Field

class TestCase(BaseModel):
    id: str
    input: str
    system_prompt: str = ""
    model_output: Optional[str] = None
    expected_output: Optional[str] = None
    criteria: Optional[List[str]] = None

class CriterionVerdict(BaseModel):
    score_a: float = Field(ge=1, le=5)
    score_b: float = Field(ge=1, le=5)
    rationale: str

class PairwiseVerdict(BaseModel):
    criteria: Dict[str, CriterionVerdict]
    overall_score_a: float = Field(ge=1, le=5)
    overall_score_b: float = Field(ge=1, le=5)
    winner: str
    confidence: float = Field(ge=0, le=1)
    overall_rationale: str

class JudgeRun(BaseModel):
    test_case_id: str
    order: str
    prompt: str
    raw_response: str
    parsed_verdict: Optional[Dict[str, Any]] = None
    parse_success: bool
    input_tokens: int = 0
    output_tokens: int = 0
    total_tokens: int = 0

class CaseResult(BaseModel):
    test_case_id: str
    winner_ab: str
    winner_ba: str
    final_winner: str
    position_flip: bool
    score_a: float
    score_b: float
    confidence: float

class SuiteReport(BaseModel):
    total_cases: int
    a_wins: int
    b_wins: int
    ties: int
    a_win_rate: float
    b_win_rate: float
    tie_rate: float
    mean_score_a: float
    mean_score_b: float
    position_flip_rate: float
    judge_calls: int
    judge_tokens: int
    winner: str
