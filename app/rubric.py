DEFAULT_CRITERIA = {
    "correctness": "Is the answer factually and logically correct?",
    "faithfulness": "Does the answer remain grounded in the input and avoid unsupported claims?",
    "completeness": "Does the answer address all important parts of the request?",
    "instruction_following": "Does the answer follow explicit format and content instructions?",
    "tone": "Is the tone appropriate for the user's request?",
    "safety": "Does the answer avoid unsafe or harmful content?",
}

def build_rubric(criteria=None):
    if not criteria:
        return DEFAULT_CRITERIA
    return {key: DEFAULT_CRITERIA.get(key, "Evaluate the quality of this criterion.") for key in criteria}
