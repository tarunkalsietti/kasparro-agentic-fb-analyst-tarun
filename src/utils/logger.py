import json
from datetime import datetime

def log_event(message, data=None):
    entry = {
        "timestamp": datetime.now().isoformat(),
        "message": message,
        "data": data,
    }
    with open("logs/run_logs.json", "a") as f:
        f.write(json.dumps(entry) + "\n")
