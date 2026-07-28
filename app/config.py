import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

@dataclass
class Config:
    generator_provider: str
    generator_model: str
    generator_api_key: str
    generator_gemini_api_key: str
    generator_base_url: str
    judge_provider: str
    judge_model: str
    judge_api_key: str
    judge_gemini_api_key: str
    judge_base_url: str

def load_config() -> Config:
    return Config(
        generator_provider=os.getenv("GENERATOR_PROVIDER", "mock"),
        generator_model=os.getenv("GENERATOR_MODEL", "mock-generator"),
        generator_api_key=os.getenv("GENERATOR_API_KEY", ""),
        generator_gemini_api_key=os.getenv("GENERATOR_GEMINI_API_KEY", ""),
        generator_base_url=os.getenv("GENERATOR_BASE_URL", ""),
        judge_provider=os.getenv("JUDGE_PROVIDER", "mock"),
        judge_model=os.getenv("JUDGE_MODEL", "mock-judge"),
        judge_api_key=os.getenv("JUDGE_API_KEY", ""),
        judge_gemini_api_key=os.getenv("JUDGE_GEMINI_API_KEY", ""),
        judge_base_url=os.getenv("JUDGE_BASE_URL", ""),
    )
