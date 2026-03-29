import json
import os

FILE_NAME = "storage/todo.json"

def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    os.makedirs("storage", exist_ok=True)
    with open(FILE_NAME, "w") as f:
        json.dump(tasks, f, indent=4)