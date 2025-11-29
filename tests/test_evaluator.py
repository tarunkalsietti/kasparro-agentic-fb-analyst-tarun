import pandas as pd
from src.agents.evaluator_agent import EvaluatorAgent

def test_evaluator_confidence():
    df = pd.DataFrame({"ctr": [0.1, 0.2, 0.3]})
    hypotheses = [{"hypothesis": "Low CTR issue"}]

    evaluator = EvaluatorAgent()
    results = evaluator.evaluate(df, hypotheses)

    assert "confidence" in results[0]
    assert 0 <= results[0]["confidence"] <= 1
