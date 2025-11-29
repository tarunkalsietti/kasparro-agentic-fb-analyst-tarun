from src.agents.planner_agent import PlannerAgent
from src.agents.data_agent import DataAgent
from src.agents.insight_agent import InsightAgent
from src.agents.evaluator_agent import EvaluatorAgent
from src.agents.creative_agent import CreativeAgent

from src.utils.config_loader import load_config
import json

class AgentRunner:
    def run(self, query):
        cfg = load_config()
        
        planner = PlannerAgent()
        data_agent = DataAgent()
        insight_agent = InsightAgent()
        evaluator = EvaluatorAgent()
        creative_agent = CreativeAgent()

        plan = planner.run(query)
        df = data_agent.load(cfg["paths"]["data_path"])
        summary = data_agent.summarize(df)
        insights = insight_agent.generate(summary)
        evaluated = evaluator.evaluate(df, insights)
        creatives = creative_agent.generate(df)

        # Save outputs
        with open(cfg["paths"]["insights_path"], "w") as f:
            json.dump(evaluated, f, indent=2)

        with open(cfg["paths"]["creatives_path"], "w") as f:
            json.dump(creatives, f, indent=2)

        with open(cfg["paths"]["report_path"], "w") as f:
            f.write("# Marketing Analysis Report\n\n")
            f.write("## Insights\n")
            f.write(json.dumps(evaluated, indent=2))
            f.write("\n\n## Creative Recommendations\n")
            f.write(json.dumps(creatives, indent=2))

        return {
            "summary": summary,
            "insights": evaluated,
            "creatives": creatives
        }
