import pandas as pd
from src.utils.logger import log_event

class DataAgent:
    def load(self, path):
        df = pd.read_csv(path)
        log_event("Loaded dataset", {"rows": len(df)})
        return df

    def summarize(self, df):
        summary = {
            "roas_mean": df["roas"].mean(),
            "ctr_mean": df["ctr"].mean(),
            "spend_total": df["spend"].sum(),
            "top_creatives": df["creative_message"].value_counts().head(5).to_dict(),
        }
        log_event("Dataset summary", summary)
        return summary
