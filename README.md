
#  Kasparro – Agentic Facebook Performance Analyst  
## Applied AI Engineer Assignment – Tarun


This project implements a fully autonomous **multi-agent system** for diagnosing Facebook Ads performance, identifying reasons for ROAS fluctuation, and generating new creative recommendations.

This repository contains a fully modular, agentic system that autonomously:  
- Diagnoses *why ROAS changed over time*  
- Identifies performance drivers (CTR, creative fatigue, audience issues, etc.)  
- Generates new *data-grounded creative recommendations*  
- Produces structured outputs & a final report  


The solution follows Kasparro’s required architecture:  
**Planner → Data Agent → Insight Agent → Evaluator → Creative Generator → Reporter**


---





#  Quick Start

### 1️⃣ Environment Setup
```bash
python -V   # Python >= 3.10 recommended

# Create virtual env
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Mac/Linux:
source .venv/bin/activate

pip install -r requirements.txt
---

2️⃣ Run Pipeline
python run.py "Analyze ROAS drop"





Dataset

Place the dataset in:

data/synthetic_fb_ads_undergarments.csv



⚙️ Config

config/config.yaml controls all settings:








###   Agent Architecture
User Query
   ↓
Planner Agent
   ↓
Data Agent  →  Dataset Summary
   ↓
Insight Agent  →  Hypotheses
   ↓
Evaluator Agent  →  Confidence + Evidence
   ↓
Creative Generator  →  New Creatives
   ↓
Reporter  →  insights.json / creatives.json / report.md








## 📁 Folder Structure

kasparro-agentic-fb-analyst-tarun/
│
├── run.py
├── requirements.txt
├── Makefile
│
├── config/
│ └── config.yaml
│
├── data/
│ └── synthetic_fb_ads_undergarments.csv
│
├── prompts/
│ ├── planner_prompt.md
│ ├── insight_prompt.md
│ ├── evaluator_prompt.md
│ ├── creative_prompt.md
│ └── system_prompt.md
│
├── src/
│ ├── orchestrator/
│ │ └── agent_runner.py
│ ├── agents/
│ │ ├── planner_agent.py
│ │ ├── data_agent.py
│ │ ├── insight_agent.py
│ │ ├── evaluator_agent.py
│ │ └── creative_agent.py
│ └── utils/
│ ├── logger.py
│ └── config_loader.py
│
├── logs/
│ └── run_logs.json
│
├── reports/
│ ├── insights.json
│ ├── creatives.json
│ └── report.md
│
└── tests/
└── test_evaluator.py





---
🧾 Outputs

Running the pipeline generates:

reports/
 │─ insights.json
 │─ creatives.json
 └─ report.md



### 3️ Check outputs in:
- `reports/insights.json`
- `reports/creatives.json`
- `reports/report.md`
- `logs/run_logs.json`

---


📡 Observability

All agent transitions + data summaries are written to:

logs/run_logs.json


Format: JSONL (one JSON per line).




# 🧪 Testing

Run evaluator tests:

pytest tests/test_evaluator.py






# Reproducibility

The system is fully deterministic based on:

seed: 42

stable dataset

pinned library versions requirements.txt





# 📝 Self-Review (PR Summary)

Create a pull request titled “self-review”.

Suggested text:

This PR implements a modular agentic system following the Kasparro rubric.

Added Planner, Data, Insight, Evaluator, Creative Agents

Added structured prompts with Think → Analyze → Conclude format

Implemented JSON & Markdown output pipeline

Added config-driven thresholds + reproducibility

Added evaluator unit tests + Makefile + logs

Architecture matches required multi-agent design





---

##  Author
Tarun – Applied AI Engineer Assignment for Kasparro.