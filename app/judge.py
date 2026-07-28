from .models import JudgeRun
from .parser import parse_verdict
from .prompts import build_pairwise_prompt

class LLMJudge:
    def __init__(self, provider, logger):
        self.provider = provider
        self.logger = logger

    def judge(self, test_case, answer_a, answer_b, order="AB"):
        prompt = build_pairwise_prompt(test_case, answer_a, answer_b, order)
        system_prompt = "You are a strict and impartial evaluation judge. Return only the required JSON object."
        response = self.provider.generate(system_prompt, prompt)
        raw_response = response["text"]
        parsed = parse_verdict(raw_response)

        run = JudgeRun(
            test_case_id=test_case.id,
            order=order,
            prompt=prompt,
            raw_response=raw_response,
            parsed_verdict=parsed,
            parse_success=parsed is not None,
            input_tokens=response.get("input_tokens", 0),
            output_tokens=response.get("output_tokens", 0),
            total_tokens=response.get("total_tokens", 0),
        )
        self.logger.log(run.model_dump())
        return parsed, response
