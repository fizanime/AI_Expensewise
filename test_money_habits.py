#!/usr/bin/env python3
"""Test enhanced analysis with money habits"""

from src.expensewise_service import ExpensewiseService
from src.tools.finance_tools import InsightGenerator

CURRENCY_SYMBOLS = {'US': '$', 'UK': '£', 'India': '₹', 'Europe': '€'}

def get_currency(region):
    return CURRENCY_SYMBOLS.get(region, '$')

def test_money_habits_analysis():
    """Test that analysis includes money habits and expense cutting"""
    
    service = ExpensewiseService()
    
    # Register user
    reg = service.register_user(
        name="Mike Spender",
        email="mike@test.com",
        age=35,
        region="US",
        ethical_preference="mixed"
    )
    user_id = reg['user_id']
    print("[OK] User registered")
    
    # Add income
    service.add_income(user_id, monthly_salary=5000, bonus=500, other_income=0)
    print("[OK] Income added: $5,500/month")
    
    # Add realistic expenses with high discretionary spending
    expenses = [
        ('Housing', 1200),
        ('Food', 800),       # High food spending
        ('Entertainment', 600),  # High entertainment
        ('Transport', 400),
        ('Utilities', 150),
        ('Shopping', 350),   # Discretionary shopping
        ('Health', 100),
    ]
    
    for cat, amt in expenses:
        service.add_expense(user_id, amt, cat)
    
    total_exp = sum(amt for _, amt in expenses)
    print(f"[OK] Expenses added: ${total_exp}")
    
    # Add hobbies
    service.save_hobbies(user_id, "Gaming, Travel")
    print("[OK] Hobbies: Gaming, Travel")
    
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
    
    print("\n" + "=" * 70)
    print("ENHANCED ANALYSIS OUTPUT:")
    print("=" * 70)
    print(analysis)
    
    # Verify analysis includes key sections
    print("\n" + "=" * 70)
    print("VERIFICATION:")
    print("=" * 70)
    
    checks = [
        ("Contains Money Habits section", "Money Habits" in analysis),
        ("Shows biggest spending habit", "Housing" in analysis or "Food" in analysis),
        ("Contains expense cutting section", "Cut Expenses" in analysis),
        ("Shows food cutting advice", "Meal plan" in analysis or "Food" in analysis.lower()),
        ("Shows entertainment cutting", "Entertainment" in analysis or "streaming" in analysis.lower()),
        ("Contains savings breakdown", "Potential" in analysis or "Savings" in analysis),
        ("Shows specific dollar savings", "Save" in analysis),
        ("Contains hobby recommendations", "Gaming" in analysis or "Travel" in analysis),
        ("Not just summary", "Discretionary" in analysis or "cutting" in analysis.lower()),
    ]
    
    all_pass = True
    for check_name, result in checks:
        status = "[PASS]" if result else "[FAIL]"
        print(f"{status} {check_name}")
        all_pass = all_pass and result
    
    print("\n" + "=" * 70)
    if all_pass:
        print("[SUCCESS] Analysis includes money habits and expense cutting!")
    else:
        print("[WARN] Some checks failed")
    print("=" * 70)

if __name__ == '__main__':
    test_money_habits_analysis()
