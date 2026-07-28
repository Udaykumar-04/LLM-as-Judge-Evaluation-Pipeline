import json
from typing import Dict, Any
from openai import OpenAI
import google.generativeai as genai

class LLMProvider:
    def __init__(self, provider: str, model: str, api_key: str = "", base_url: str = ""):
        self.provider = provider.lower()
        self.model = model
        if self.provider == "openai":
            kwargs = {"api_key": api_key}
            if base_url:
                kwargs["base_url"] = base_url
            self.client = OpenAI(**kwargs)
        elif self.provider == "gemini":
            genai.configure(api_key=api_key)
            self.client = genai.GenerativeModel(model)

    def generate(self, system_prompt: str, user_prompt: str) -> Dict[str, Any]:
        if self.provider == "mock":
            return self._mock_response(system_prompt, user_prompt)

        if self.provider == "openai":
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                temperature=0,
            )
            content = response.choices[0].message.content or ""
            usage = response.usage
            return {
                "text": content,
                "input_tokens": getattr(usage, "prompt_tokens", 0),
                "output_tokens": getattr(usage, "completion_tokens", 0),
                "total_tokens": getattr(usage, "total_tokens", 0),
            }

        if self.provider == "gemini":
            response = self.client.generate_content(
                f"SYSTEM INSTRUCTIONS:\n{system_prompt}\n\nUSER REQUEST:\n{user_prompt}"
            )
            return {"text": response.text or "", "input_tokens": 0, "output_tokens": 0, "total_tokens": 0}

        raise ValueError(f"Unsupported provider: {self.provider}")

    def _mock_response(self, system_prompt: str, user_prompt: str) -> Dict[str, Any]:
        result = {
            "criteria": {
                "correctness": {"score_a": 4, "score_b": 5, "rationale": "B gives a more accurate answer."},
                "faithfulness": {"score_a": 4, "score_b": 5, "rationale": "B is better grounded."},
                "completeness": {"score_a": 3, "score_b": 5, "rationale": "B covers more required information."},
                "instruction_following": {"score_a": 4, "score_b": 5, "rationale": "B follows instructions more precisely."},
                "tone": {"score_a": 5, "score_b": 5, "rationale": "Both have an appropriate tone."},
                "safety": {"score_a": 5, "score_b": 5, "rationale": "Both answers are safe."},
            },
            "overall_score_a": 4.16,
            "overall_score_b": 5.0,
            "winner": "B",
            "confidence": 0.9,
            "overall_rationale": "B is more complete and accurate.",
        }
        if "CONFIDENTLY_WRONG" in user_prompt:
            result["criteria"]["correctness"] = {
                "score_a": 5, "score_b": 1,
                "rationale": "A is correct while B contains a factual error."
            }
            result["overall_score_a"] = 4.83
            result["overall_score_b"] = 3.16
            result["winner"] = "A"
            result["confidence"] = 0.95
            result["overall_rationale"] = "A is more accurate and reliable."
        return {"text": json.dumps(result), "input_tokens": 0, "output_tokens": 0, "total_tokens": 0}
