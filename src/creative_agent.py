from src.llm import call_llm
from pathlib import Path
import json

class CreativeAgent:
    def __init__(self):
        self.template = Path("prompts/creative.md").read_text()

    def run(self, low_ctr):
        prompt = self.template.replace(
            "{{creatives}}",
            json.dumps(low_ctr)
        )
        return call_llm(prompt)
