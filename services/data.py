import json

def get_debtors():
    with open("data/debtors.json") as f:
        return json.load(f)