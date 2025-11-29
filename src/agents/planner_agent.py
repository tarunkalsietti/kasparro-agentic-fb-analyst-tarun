class PlannerAgent:
    def run(self, query: str):
        return {
            "task": query,
            "steps": [
                "Load dataset",
                "Summarize dataset (ROAS, CTR, spend trends)",
                "Generate hypotheses explaining ROAS change",
                "Evaluate hypotheses using data",
                "Generate new ad creatives for low-CTR campaigns",
                "Prepare final report"
            ]
        }
