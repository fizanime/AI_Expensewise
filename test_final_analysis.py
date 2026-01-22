#!/usr/bin/env python3
"""Final verification - Full analysis output with all sections"""

from src.expensewise_service import ExpensewiseService
from src.tools.finance_tools import InsightGenerator

CURRENCY_SYMBOLS = {'US': '$', 'UK': '£', 'India': '₹', 'Europe': '€'}

def get_currency(region):
    return CURRENCY_SYMBOLS.get(region, '$')

def test_full_analysis():
    """Test complete analysis with all sections"""
    
    service = ExpensewiseService()
    
    # Register user
    reg = service.register_user(
        name="Complete Test User",
        email="complete@test.com",
        age=28,
        region="India",
        ethical_preference="mixed"
    )
    user_id = reg['user_id']
    
    # Add income
    service.add_income(user_id, monthly_salary=26000, bonus=0, other_income=0)
    
    # Add realistic expenses
    expenses = [
        ('Rent', 10000),
        ('Food', 5000),
        ('Transport', 3000),
        ('Entertainment', 2500),
        ('Utilities', 1500),
        ('Shopping', 1000),
    ]
    
    for cat, amt in expenses:
        service.add_expense(user_id, amt, cat)
    
    # Add hobbies
    service.save_hobbies(user_id, "Cricket, Movies, Reading")
    
    # Generate analysis
    user = service.get_user(user_id)
    summary = service.get_financial_summary(user_id)
    user_expenses = service.get_expenses(user_id)
    hobbies = [h.strip() for h in user['hobbies'].split(',')]
    currency = get_currency(user['region'])
    
    analysis = InsightGenerator.generate_personalized_analysis(
        user=user,
        financial_summary=summary,
        expenses=user_expenses,
        hobbies=hobbies,
        currency=currency
    )
    
    print("=" * 70)
    print("COMPLETE ANALYSIS OUTPUT - FULL VERSION")
    print("=" * 70)
    print(analysis)
    print("\n" + "=" * 70)
    
    # Extract sections for verification
    sections = {
        "Current Situation": "Your Current Situation" in analysis,
        "Expense Breakdown": "Expense Breakdown" in analysis,
        "Money Habits": "Money Habits Analysis" in analysis,
        "Biggest Spending Habit": "Biggest Spending Habit" in analysis,
        "Spending Pattern": "Spending Pattern" in analysis,
        "Discretionary": "Discretionary" in analysis,
        "Hobby-Based Opportunities": "Hobby-Based" in analysis,
        "Where You Can Cut": "Where You Can Cut" in analysis or "Cut Expenses" in analysis,
        "Cutting Advice": "Food/Groceries" in analysis or "Transport" in analysis,
        "Potential Monthly Savings": "Potential Monthly Savings" in analysis,
        "Action Items": "Action Items" in analysis,
        "Allocation for hobbies": "Allocate hobby funds" in analysis,
        "Final Encouragement": "You've Got This" in analysis,
    }
    
    print("\nSECTIONS FOUND IN ANALYSIS:")
    print("-" * 70)
    all_found = True
    for section, found in sections.items():
        status = "✓" if found else "✗"
        print(f"{status} {section}")
        all_found = all_found and found
    
    print("\n" + "=" * 70)
    print(f"Analysis Length: {len(analysis)} characters")
    print(f"Analysis Lines: {len(analysis.splitlines())} lines")
    
    if all_found:
        print("\n[SUCCESS] Full comprehensive analysis with all sections!")
    else:
        print("\n[WARN] Missing some sections")
    print("=" * 70)

if __name__ == '__main__':
    test_full_analysis()
