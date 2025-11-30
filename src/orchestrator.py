from src.planner import Planner
from src.data_agent import DataAgent
from src.insight_agent import InsightAgent
from src.evaluator import Evaluator
from src.creative_agent import CreativeAgent
import json
from pathlib import Path

class Orchestrator:
    def __init__(self, csv_path, config):
        self.planner = Planner()
        self.data_agent = DataAgent(csv_path)
        self.insight_agent = InsightAgent()
        self.evaluator = Evaluator(config["confidence_min"])
        self.creative_agent = CreativeAgent()

    def run(self, query):
        steps = self.planner.run(query)
        summary = self.data_agent.summarize()
        hypotheses = self.insight_agent.run(summary, steps)
        validated = self.evaluator.validate(hypotheses, summary)
        creatives = self.creative_agent.run(summary["low_ctr"])

        reports = Path("reports")
        reports.mkdir(exist_ok=True)

        with open(reports / "insights.json", "w") as f:
            json.dump(validated, f, indent=2)

        with open(reports / "creatives.json", "w") as f:
            json.dump(creatives, f, indent=2)

        with open(reports / "report.md", "w") as f:
            f.write("# Final Report\n\n")
            f.write(f"Overall ROAS: {summary['overall']['roas']}\n\n")

        return validated
