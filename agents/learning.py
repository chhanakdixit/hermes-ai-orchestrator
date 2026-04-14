import json

def log_call(data):
    with open("logs.txt", "a") as f:
        f.write(json.dumps(data) + "\n")

def analyze_logs():
    try:
        with open("logs.txt") as f:
            logs = f.readlines()

        success = sum(1 for l in logs if "SUCCESS" in l)

        return {
            "success_rate": success / len(logs) if logs else 0
        }
    except:
        return {"success_rate": 0}