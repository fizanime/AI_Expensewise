from datetime import datetime
from pydantic import BaseModel, Field
from typing import Optional, List

# User Models
class User(BaseModel):
    id: Optional[int] = None
    name: str
    email: str
    age: int
    region: str  # e.g., "US", "India", "UK"
    ethical_preference: str  # e.g., "sustainable", "tech", "mixed"
    created_at: Optional[datetime] = None

# Financial Models
class Income(BaseModel):
    id: Optional[int] = None
    user_id: int
    monthly_salary: float
    bonus: float = 0
    other_income: float = 0
    month: str  # "YYYY-MM"

class Loan(BaseModel):
    id: Optional[int] = None
    user_id: int
    loan_type: str  # "student", "home", "personal", "auto"
    principal: float
    emi: float
    remaining_amount: float
    start_date: datetime
    end_date: datetime

class CreditCard(BaseModel):
    id: Optional[int] = None
    user_id: int
    card_name: str
    limit: float
    current_usage: float
    due_date: int  # day of month

# Expense Models
class Expense(BaseModel):
    id: Optional[int] = None
    user_id: int
    amount: float
    category: str  # rent, food, travel, hobbies, utilities, healthcare, etc.
    description: str
    date: datetime
    is_recurring: bool = False

class ExpenseCategory(BaseModel):
    category: str
    recommended_percentage: float  # of income

# Analysis Models
class FinancialSummary(BaseModel):
    total_income: float
    total_loans_emi: float
    total_credit_usage: float
    net_available_income: float
    total_expenses: float
    savings: float
    savings_percentage: float

class SpendingPattern(BaseModel):
    category: str
    total_spent: float
    percentage_of_income: float
    status: str  # "normal", "warning", "critical"
    trend: str  # "increasing", "stable", "decreasing"

class InvestmentRecommendation(BaseModel):
    investment_type: str
    reason: str
    risk_level: str  # "low", "medium", "high"
    why_simple: str  # jargon-free explanation
    age_group: str
    region: str
    ethical_alignment: str
