from fastapi import FastAPI, HTTPException
from datetime import date
from typing import List, Optional
import db_helper
from pydantic import BaseModel

app = FastAPI()

class Expense(BaseModel):
    amount: float
    category: str
    notes: Optional[str] = None

class DateRange(BaseModel):
    start_date : date
    end_date : date

@app.get("/expenses/{expense_date}", response_model=List[Expense])
def get_expenses(expense_date: date):
    expenses = db_helper.fetch_expenses_for_date(expense_date)
    return expenses

@app.post("/expenses/{expense_date}")
def add_or_update_expense(expense_date: date, expenses:List[Expense]):
    db_helper.delete_expenses_for_date(expense_date)
    for expense in expenses:
        db_helper.insert_expenses_fordate(expense_date, expense.amount, expense.category, expense.notes)
    return  {"message":"Expenses updated successful"}

@app.post("/analytics/")
def get_analytics(date_range: DateRange):
    data = db_helper.fetch_expense_summary(date_range.start_date, date_range.end_date)
    if data is None:
        raise HTTPException(status_code = 500, detail="Failed to retrieve expense summary from the database")

    # Corrected analytics logic
    total_expense = sum(row['total'] for row in data)
    
    for row in data:
        percentage = (row['total'] / total_expense) * 100 if total_expense != 0 else 0
        row['percentage'] = round(percentage, 2)

    return data

