import json
import os
from datetime import datetime

class AuditLogger:
    def __init__(self, path="logs/judge_runs.jsonl"):
        self.path = path
        directory = os.path.dirname(path)
        if directory:
            os.makedirs(directory, exist_ok=True)

    def log(self, record):
        data = {"timestamp": datetime.utcnow().isoformat(), **record}
        with open(self.path, "a", encoding="utf-8") as file:
            file.write(json.dumps(data, ensure_ascii=False) + "\n")
