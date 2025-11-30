from src.llm import call_llm
from pathlib import Path

class Planner:
    def __init__(self):
        self.template = Path("prompts/planner.md").read_text()

    def run(self, query: str):
        prompt = self.template.replace("{{query}}", query)
        return call_llm(prompt).get("steps", [])
