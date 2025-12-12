import json
import os

def load_json(filename: str) -> dict:
    current_dir = os.path.dirname(__file__)
    json_path = os.path.join(current_dir, "../test-data", filename)
    json_path = os.path.abspath(json_path)

    with open(json_path, "r", encoding="utf-8") as f:
        return json.load(f)