from src.orchestrator.agent_runner import AgentRunner
import sys

if __name__ == "__main__":
    query = sys.argv[1]
    runner = AgentRunner()
    output = runner.run(query)
    print("Analysis completed. Check reports/ folder.")
