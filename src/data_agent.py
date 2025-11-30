import pandas as pd
from typing import Dict, Any


class DataAgent:
    def __init__(self, csv_path: str):
        self.df = pd.read_csv(csv_path, parse_dates=["date"])

    def summarize(self) -> Dict[str, Any]:
        df = self.df.copy()
        df["ctr"] = df["clicks"] / df["impressions"].replace(0, 1)
        df["roas"] = df["revenue"] / df["spend"].replace(0, 1)
        trend_df = (df.groupby(df["date"].dt.date)["roas"].mean().reset_index().rename(columns={"date": "day"}))
        trend = []
        for _, row in trend_df.iterrows():
            trend.append({
                "day": str(row["day"]),            
                "roas": round(row["roas"], 3)
            })
        top_campaigns = (df.groupby("campaign_name")["roas"].mean().sort_values(ascending=False).head(5).reset_index().to_dict(orient="records"))
        low_ctr = (df.sort_values("ctr").head(5)[["campaign_name", "creative_message", "ctr"]].to_dict(orient="records"))

        summary = {
            "overall": {
                "roas": round(df["roas"].mean(), 3),
                "ctr": round(df["ctr"].mean(), 3)
            },
            "trend": trend,
            "top_campaigns": top_campaigns,
            "low_ctr": low_ctr
        }

        return summary
