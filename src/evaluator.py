class Evaluator:
    def __init__(self, conf_min):
        self.conf_min = conf_min

    def validate(self, hypotheses, summary):
        results = []

        recent = summary["trend"][-1]["roas"] if summary["trend"] else summary["overall"]["roas"]
        first = summary["trend"][0]["roas"] if summary["trend"] else summary["overall"]["roas"]
        roas_drop = recent < first

        low_ctr_exists = len(summary["low_ctr"]) > 0

        for h in hypotheses:
            hyp = h.get("hypothesis", "")
            conf = h.get("confidence", 0.5)

            supported = False
            if "creative" in hyp.lower() and low_ctr_exists:
                supported = True
            if "roas" in hyp.lower() and roas_drop:
                supported = True

            results.append({
                "hypothesis": hyp,
                "supported": supported,
                "confidence_final": round(conf + 0.1 if supported else conf, 3)
            })

        return results
