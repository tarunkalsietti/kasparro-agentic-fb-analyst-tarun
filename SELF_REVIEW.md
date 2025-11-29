# Self Review – Agentic FB Analyst (Tarun)

This PR documents my design decisions for the Kasparro Agentic Facebook Performance Analyst assignment.

## ✔️ Architecture
I followed the required multi-agent architecture:
- Planner Agent → Breaks tasks
- Data Agent → Loads & summarizes dataset
- Insight Agent → Generates hypotheses using structured prompts
- Evaluator Agent → Validates hypotheses using quantitative metrics
- Creative Agent → Generates improved creatives for low-CTR ads

## ✔️ Design Principles
- Modular + isolated agents with clear I/O contracts  
- Config-driven thresholds (CTR, ROAS, seeds)  
- JSONL logging for observability  
- Deterministic behavior (seed 42)  
- Test added for evaluator correctness  
- Prompts stored in `/prompts/` as required  

## ✔️ Outputs
- insights.json  
- creatives.json  
- report.md  

## ✔️ Tools
- Python (pandas, yaml)  
- Makefile for reproducibility  
- GitHub Release v1.0 created  

This implementation is fully aligned with the Kasparro evaluation rubric.
