import yaml
import os
from src.orchestrator import Orchestrator

def main():
    import sys
    if len(sys.argv) < 2:
        print("Usage: python src/run.py \"Your query\"")
        return

    query = sys.argv[1]
    with open("config.yaml") as f:
        config = yaml.safe_load(f)

    csv_path = os.getenv("DATA_CSV")
    o = Orchestrator(csv_path, config)
    out = o.run(query)
    print("Done. Check reports/ folder.")

if __name__ == "__main__":
    main()
