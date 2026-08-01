import json
from typing import List
from src.app.models import Expense

FILE_PATH = "expenses.json"

def load_expenses() -> List[dict]:
    try:
        with open(FILE_PATH, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []

def save_expenses(expenses: List[dict]):
    with open(FILE_PATH, "w") as f:
        json.dump(expenses, f, indent=4, default=str)
