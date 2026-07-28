import json
import re
from pydantic import ValidationError
from .models import PairwiseVerdict

def extract_json(text: str):
    text = text.strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass

    cleaned = re.sub(r"```(?:json)?", "", text, flags=re.IGNORECASE).replace("```", "").strip()
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        pass

    match = re.search(r"\{.*\}", cleaned, flags=re.DOTALL)
    if match:
        try:
            return json.loads(match.group(0))
        except json.JSONDecodeError:
            pass
    return None

def parse_verdict(text: str):
    data = extract_json(text)
    if data is None:
        return None
    try:
        return PairwiseVerdict.model_validate(data).model_dump()
    except ValidationError:
        return None
