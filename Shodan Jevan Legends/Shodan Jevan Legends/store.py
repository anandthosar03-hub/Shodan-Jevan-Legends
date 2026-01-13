import json, csv
from typing import List, Dict, Any

def save_json(filename: str, data: Dict[str, Any]):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

def save_csv(filename: str, ip: str, active_list: List[Dict[str, Any]]):
    keys = ["ip", "port", "open", "banner"]
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        for r in active_list:
            writer.writerow({k: r.get(k, "") for k in keys})
