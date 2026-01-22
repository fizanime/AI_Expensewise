#!/usr/bin/env python3
"""Test with user's actual data - India region"""

from src.expensewise_service import ExpensewiseService
from src.tools.finance_tools import InsightGenerator

CURRENCY_SYMBOLS = {'US': '$', 'UK': '£', 'India': '₹', 'Europe': '€'}

def get_currency(region):
    return CURRENCY_SYMBOLS.get(region, '$')

def test_india_analysis():
    """Test with India region and rupees"""
    
    service = ExpensewiseService()
    
    # Register user with India region
    reg = service.register_user(
        name="Rajesh Kumar",
        email="rajesh@india.com",
        age=30,
        region="India",
        ethical_preference="mixed"
    )
    user_id = reg['user_id']
    print(f"[OK] User registered: {reg['message']}")
    
    # Add income - 26,000 rupees
    service.add_income(user_id, monthly_salary=26000, bonus=0, other_income=0)
    print("[OK] Income added: 26,000 rupees")
    
    # Add expenses - 23,000 total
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
    
    total_exp = sum(amt for _, amt in expenses)
    print(f"[OK] Expenses added: {total_exp} rupees")
    
    # Add hobbies
    service.save_hobbies(user_id, "Cricket, Movies")
    print("[OK] Hobbies: Cricket, Movies")
    
    # Generate analysis
    user = service.get_user(user_id)
    summary = service.get_financial_summary(user_id)
    user_expenses = service.get_expenses(user_id)
    hobbies = [h.strip() for h in user['hobbies'].split(',')]
    currency = get_currency(user['region'])
    
    print(f"\n[DEBUG] Analysis inputs:")
    print(f"  User: {user['name']}")
    print(f"  Income: {currency}{summary['total_income']:.2f}")
    print(f"  Expenses: {currency}{summary['total_expenses']:.2f}")
    print(f"  Savings: {currency}{summary['savings']:.2f}")
    print(f"  Expense count: {len(user_expenses)}")
    print(f"  Hobbies: {hobbies}")
    
    analysis = InsightGenerator.generate_personalized_analysis(
        user=user,
        financial_summary=summary,
        expenses=user_expenses,
        hobbies=hobbies,
        currency=currency
    )
    
    print("\n" + "=" * 70)
    print("ANALYSIS OUTPUT:")
    print("=" * 70)
    print(analysis)
    
    # Verify all sections are present
    print("\n" + "=" * 70)
    print("VERIFICATION:")
    print("=" * 70)
    
    checks = [
        ("Has Current Situation", "Your Current Situation" in analysis),
        ("Has Expense Breakdown", "Expense Breakdown" in analysis),
        ("Has Money Habits", "Money Habits Analysis" in analysis),
        ("Has Hobby section", "Hobby-Based" in analysis),
        ("Has Cutting Expenses section", "Cut Expenses" in analysis or "Where You Can Cut" in analysis),
        ("Has Potential Savings", "Potential" in analysis and "Savings" in analysis),
        ("Has Action Items", "Action Items" in analysis),
        ("Shows Rupee currency", "₹" in analysis),
        ("Shows income 26000", "26,000" in analysis or "26000" in analysis),
        ("Shows expenses", "23,000" in analysis or "23000" in analysis or "Rent" in analysis),
        ("Not just summary", len(analysis) > 1000),
    ]
    
    all_pass = True
    for check_name, result in checks:
        status = "[PASS]" if result else "[FAIL]"
        print(f"{status} {check_name}")
        all_pass = all_pass and result
    
    print("\n" + "=" * 70)
    print(f"Total characters in analysis: {len(analysis)}")
    if all_pass:
        print("[SUCCESS] Full analysis with all sections!")
    else:
        print("[WARN] Some checks failed - analysis may be truncated")
    print("=" * 70)

if __name__ == '__main__':
    test_india_analysis()
