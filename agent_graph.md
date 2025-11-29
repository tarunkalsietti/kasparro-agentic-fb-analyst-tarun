# Agent Graph – Kasparro Agentic FB Analyst

This document explains the full agentic flow used for ROAS diagnosis.

---

##  Agent Flow Diagram

+----------------+
| User Query |
+--------+-------+
|
v
+--------------------+
| Planner Agent |
+--------+-----------+
|
v
+--------------------+
| Data Agent |
| (load + summarize) |
+--------+-----------+
|
v
+--------------------+
| Insight Agent |
| (hypothesis gen) |
+--------+-----------+
|
v
+--------------------+
| Evaluator Agent |
| (quant validation) |
+--------+-----------+
|
v
+--------------------+
| Creative Generator |
+--------+-----------+
|
v
+-------------------------+
| Report & JSON Outputs |
+-------------------------+





---

##  Summary of Agent Roles

### **1. Planner Agent**
Breaks the marketer's question into clear subtasks.

### **2. Data Agent**
Loads dataset → computes:
- ROAS mean
- CTR mean
- Spend totals
- Top creatives

### **3. Insight Agent**
Generates hypotheses based on data summaries.

### **4. Evaluator Agent**
Validates hypotheses using real data metrics.

### **5. Creative Generator**
Creates new ad copy for low-CTR creatives.

### **6. Report Generator**
Writes:
- insights.json  
- creatives.json  
- report.md
