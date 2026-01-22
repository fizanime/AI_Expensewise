from datetime import datetime, timedelta
from src.tools.finance_tools import FinanceTools, InvestmentTools, InsightGenerator
from src.agents.crew_agents import ExpenseWiseAgents
from typing import Dict, List, Optional
import json

class ExpensewiseService:
    """Main service orchestrating all functionality"""
    
    def __init__(self):
        self.finance_tools = FinanceTools()
        self.investment_tools = InvestmentTools()
        self.insight_gen = InsightGenerator()
        self.crew_agents = ExpenseWiseAgents()
        
        # In-memory storage (replace with DB in production)
        self.users = {}
        self.expenses = {}
        self.incomes = {}
        self.loans = {}
        self.credit_cards = {}
    
    # ============ USER MANAGEMENT ============
    
    def find_user_by_email(self, email: str) -> Optional[dict]:
        """Find user by email"""
        for user_id, user in self.users.items():
            if user.get("email") == email:
                return user
        return None
    
    def register_user(self, name: str, email: str, age: int, region: str, ethical_preference: str) -> dict:
        """Register a new user"""
        # Check if user already exists
        existing_user = self.find_user_by_email(email)
        if existing_user:
            return {"success": False, "error": "Email already registered. Please login instead."}
        
        user_id = len(self.users) + 1
        user = {
            "id": user_id,
            "name": name,
            "email": email,
            "age": age,
            "region": region,
            "ethical_preference": ethical_preference,
            "hobbies": "",  # Initialize empty hobbies
            "created_at": datetime.now().isoformat()
        }
        self.users[user_id] = user
        self.expenses[user_id] = []
        self.incomes[user_id] = []
        self.loans[user_id] = []
        self.credit_cards[user_id] = []
        
        return {"success": True, "user_id": user_id, "message": f"Welcome, {name}!"}
    
    def login_user(self, email: str) -> dict:
        """Login user by email"""
        user = self.find_user_by_email(email)
        if not user:
            return {"success": False, "error": "Email not found. Please register first."}
        return {"success": True, "user_id": user.get("id"), "name": user.get("name")}
    
    def get_user(self, user_id: int) -> Optional[dict]:
        """Get user details"""
        return self.users.get(user_id)
    
    # ============ INCOME MANAGEMENT ============
    
    def add_income(self, user_id: int, monthly_salary: float, bonus: float = 0, other_income: float = 0) -> dict:
        """Record user's income"""
        income = {
            "user_id": user_id,
            "monthly_salary": monthly_salary,
            "bonus": bonus,
            "other_income": other_income,
            "month": datetime.now().strftime("%Y-%m")
        }
        if user_id not in self.incomes:
            self.incomes[user_id] = []
        self.incomes[user_id].append(income)
        
        return {"success": True, "total_income": monthly_salary + bonus + other_income}
    
    def get_income(self, user_id: int) -> dict:
        """Get current month income"""
        current_month = datetime.now().strftime("%Y-%m")
        incomes = self.incomes.get(user_id, [])
        
        for inc in incomes:
            if inc["month"] == current_month:
                return inc
        
        return {"monthly_salary": 0, "bonus": 0, "other_income": 0}
    
    # ============ LOAN MANAGEMENT ============
    
    def add_loan(self, user_id: int, loan_type: str, principal: float, emi: float, 
                 months_remaining: int) -> dict:
        """Add a loan"""
        loan = {
            "id": len(self.loans.get(user_id, [])) + 1,
            "user_id": user_id,
            "loan_type": loan_type,
            "principal": principal,
            "emi": emi,
            "remaining_amount": emi * months_remaining,
            "start_date": datetime.now().isoformat(),
            "end_date": (datetime.now() + timedelta(days=30*months_remaining)).isoformat(),
            "months_remaining": months_remaining
        }
        if user_id not in self.loans:
            self.loans[user_id] = []
        self.loans[user_id].append(loan)
        
        return {"success": True, "loan_id": loan["id"], "monthly_payment": emi}
    
    def get_loans(self, user_id: int) -> list:
        """Get all loans for user"""
        return self.loans.get(user_id, [])
    
    # ============ CREDIT CARD MANAGEMENT ============
    
    def add_credit_card(self, user_id: int, card_name: str, credit_limit: float, current_usage: float = 0, interest_rate: float = 0) -> dict:
        """Add a credit card"""
        card = {
            "id": len(self.credit_cards.get(user_id, [])) + 1,
            "user_id": user_id,
            "card_name": card_name,
            "credit_limit": credit_limit,
            "current_usage": current_usage,
            "interest_rate": interest_rate,
            "utilization_percentage": (current_usage / credit_limit * 100) if credit_limit > 0 else 0,
            "due_date": 15
        }
        if user_id not in self.credit_cards:
            self.credit_cards[user_id] = []
        self.credit_cards[user_id].append(card)
        
        return {"success": True, "card_id": card["id"], "available_credit": credit_limit - current_usage}
    
    def get_credit_cards(self, user_id: int) -> list:
        """Get all credit cards for user"""
        return self.credit_cards.get(user_id, [])
    
    # ============ EXPENSE MANAGEMENT ============
    
    def add_expense(self, user_id: int, amount: float, category: str, description: str = "") -> dict:
        """Log an expense"""
        expense = {
            "id": len(self.expenses.get(user_id, [])) + 1,
            "user_id": user_id,
            "amount": amount,
            "category": category.lower(),
            "description": description,
            "date": datetime.now().isoformat(),
            "is_recurring": False
        }
        if user_id not in self.expenses:
            self.expenses[user_id] = []
        self.expenses[user_id].append(expense)
        
        return {"success": True, "expense_id": expense["id"], "message": f"${amount} expense logged for {category}"}
    
    def get_expenses(self, user_id: int, days: int = 30) -> list:
        """Get expenses from last N days"""
        cutoff = datetime.now() - timedelta(days=days)
        expenses = self.expenses.get(user_id, [])
        
        return [e for e in expenses if datetime.fromisoformat(e["date"]) >= cutoff]
    
    # ============ ANALYSIS & INSIGHTS ============
    
    def get_financial_summary(self, user_id: int) -> dict:
        """Get complete financial summary"""
        
        income = self.get_income(user_id)
        loans = self.get_loans(user_id)
        credit_cards = self.get_credit_cards(user_id)
        expenses = self.get_expenses(user_id, days=30)
        
        total_income = income.get("monthly_salary", 0) + income.get("bonus", 0) + income.get("other_income", 0)
        total_loans_emi = sum([l.get("emi", 0) for l in loans])
        total_credit_usage = sum([c.get("current_usage", 0) for c in credit_cards])
        total_expenses = sum([e.get("amount", 0) for e in expenses])
        
        available_income = total_income - total_loans_emi - total_credit_usage
        net_savings = available_income - total_expenses
        
        return {
            "total_income": total_income,
            "total_loans_emi": total_loans_emi,
            "total_credit_usage": total_credit_usage,
            "net_available_income": max(0, available_income),
            "total_expenses": total_expenses,
            "savings": max(0, net_savings),
            "deficit": max(0, -net_savings),
            "savings_percentage": (net_savings / total_income * 100) if total_income > 0 else 0,
            "expense_percentage": (total_expenses / available_income * 100) if available_income > 0 else 0,
            "month": datetime.now().strftime("%B %Y")
        }
    
    def analyze_spending(self, user_id: int) -> dict:
        """Analyze spending patterns with alerts"""
        
        expenses = self.get_expenses(user_id, days=30)
        income = self.get_income(user_id)
        loans = self.get_loans(user_id)
        credit_cards = self.get_credit_cards(user_id)
        
        total_income = income.get("monthly_salary", 0) + income.get("bonus", 0) + income.get("other_income", 0)
        total_loans_emi = sum([l.get("emi", 0) for l in loans])
        total_credit_usage = sum([c.get("current_usage", 0) for c in credit_cards])
        available = total_income - total_loans_emi - total_credit_usage
        
        # Group by category
        category_expenses = {}
        for exp in expenses:
            cat = exp.get("category", "other")
            category_expenses[cat] = category_expenses.get(cat, 0) + exp.get("amount", 0)
        
        total_expenses = sum(category_expenses.values())
        
        # Use finance tools for detection
        overspending_analysis = self.finance_tools.detect_overspending(total_expenses, available, category_expenses)
        
        return overspending_analysis
    
    def get_spending_patterns(self, user_id: int, days: int = 90) -> list:
        """Get long-term spending patterns"""
        
        expenses = self.get_expenses(user_id, days=days)
        patterns = self.finance_tools.analyze_spending_trends(expenses, days)
        
        return patterns
    
    def get_insights(self, user_id: int) -> list:
        """Get AI-generated insights"""
        
        financial_summary = self.get_financial_summary(user_id)
        spending_patterns = self.get_spending_patterns(user_id)
        
        insights = self.insight_gen.generate_insights(financial_summary, spending_patterns)
        
        return insights
    
    def get_investment_recommendations(self, user_id: int) -> list:
        """Get personalized investment recommendations including hobbies and travel"""
        
        user = self.get_user(user_id)
        summary = self.get_financial_summary(user_id)
        
        if not user:
            return []
        
        available_savings = max(0, summary["savings"])
        hobbies = user.get("hobbies", "")
        
        recommendations = self.investment_tools.recommend_investments(
            age=user["age"],
            region=user["region"],
            ethical_preference=user["ethical_preference"],
            available_savings=available_savings,
            hobbies=hobbies
        )
        
        return recommendations
    
    # ============ HOBBIES MANAGEMENT ============
    
    def save_hobbies(self, user_id: int, hobbies: str) -> dict:
        """Save user's hobbies"""
        user = self.get_user(user_id)
        if not user:
            return {"success": False, "error": "User not found"}
        
        self.users[user_id]["hobbies"] = hobbies
        return {"success": True, "hobbies": hobbies}
    
    def get_hobbies(self, user_id: int) -> str:
        """Get user's hobbies"""
        user = self.get_user(user_id)
        if not user:
            return ""
        
        return user.get("hobbies", "")
    
    # ============ FULL REPORT ============
    
    def generate_ai_report(self, user_id: int) -> str:
        """Generate comprehensive AI report using CrewAI"""
        
        user = self.get_user(user_id)
        if not user:
            return "User not found"
        
        income = self.get_income(user_id)
        loans = self.get_loans(user_id)
        credit_cards = self.get_credit_cards(user_id)
        expenses = self.get_expenses(user_id, days=30)
        
        # Run crew analysis
        try:
            report = self.crew_agents.run_analysis(user, expenses, income, loans, credit_cards)
            return report
        except Exception as e:
            return f"Report generation in progress: {str(e)}"
    
    # ============ QUICK SUMMARY ============
    
    def get_quick_summary(self, user_id: int) -> dict:
        """Get quick one-page summary"""
        
        user = self.get_user(user_id)
        summary = self.get_financial_summary(user_id)
        insights = self.get_insights(user_id)
        recommendations = self.get_investment_recommendations(user_id)
        
        return {
            "user_name": user.get("name") if user else "Unknown",
            "month": summary["month"],
            "financial_health": {
                "income": summary["total_income"],
                "available_after_obligations": summary["net_available_income"],
                "spent": summary["total_expenses"],
                "saved": summary["savings"],
                "savings_rate": f"{summary['savings_percentage']:.1f}%"
            },
            "status": "🎉 Healthy" if summary['savings_percentage'] > 10 else "⚠️ Tight" if summary['savings_percentage'] > 0 else "🚨 Deficit",
            "top_3_insights": insights[:3],
            "recommended_actions": recommendations[:2] if recommendations else []
        }
