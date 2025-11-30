from src.llm import call_llm
from pathlib import Path
import json

class InsightAgent:
    def __init__(self):
        self.template = Path("prompts/insight.md").read_text()
    def run(self, summary, steps):
        prompt = (
            self.template
            .replace("{{summary}}", json.dumps(summary))
            .replace("{{steps}}", json.dumps(steps))
        )
        return call_llm(prompt)
