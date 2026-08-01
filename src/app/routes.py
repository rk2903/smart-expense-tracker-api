from fastapi import APIRouter, HTTPException
from typing import List
from src.app.models import Expense
from src.app.storage import load_expenses, save_expenses

router = APIRouter()

@router.post("/expenses", response_model=Expense)
def add_expense(expense: Expense):
    expenses = load_expenses()
    if any(e["id"] == expense.id for e in expenses):
        raise HTTPException(status_code=400, detail="Expense ID already exists")
    expenses.append(expense.dict())
    save_expenses(expenses)
    return expense

@router.get("/expenses", response_model=List[Expense])
def get_expenses():
    return load_expenses()

@router.get("/expenses/category/{category}", response_model=List[Expense])
def filter_by_category(category: str):
    expenses = load_expenses()
    return [e for e in expenses if e["category"].lower() == category.lower()]

@router.get("/expenses/total")
def total_expenses():
    expenses = load_expenses()
    total = sum(e["amount"] for e in expenses)
    return {"total": total}

@router.get("/expenses/total/{category}")
def total_by_category(category: str):
    expenses = load_expenses()
    total = sum(e["amount"] for e in expenses if e["category"].lower() == category.lower())
    return {"category": category, "total": total}

@router.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int):
    expenses = load_expenses()
    updated = [e for e in expenses if e["id"] != expense_id]
    if len(updated) == len(expenses):
        raise HTTPException(status_code=404, detail="Expense not found")
    save_expenses(updated)
    return {"message": "Expense deleted successfully"}
