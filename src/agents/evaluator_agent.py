import numpy as np

class EvaluatorAgent:
    def evaluate(self, df, hypotheses):
        results = []
        for h in hypotheses:
            if "CTR" in h["hypothesis"]:
                metric = df["ctr"].mean()
                confidence = float(np.clip(metric, 0, 1))
            else:
                confidence = 0.6

            results.append({
                "hypothesis": h["hypothesis"],
                "confidence": confidence
            })
        return results
