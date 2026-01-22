#!/usr/bin/env python3
"""Complete integration test - register, add data, get personalized analysis"""

from src.expensewise_service import ExpensewiseService
from src.tools.finance_tools import InsightGenerator

CURRENCY_SYMBOLS = {'US': '$', 'UK': '£', 'India': '₹', 'Europe': '€'}

def get_currency(region):
    return CURRENCY_SYMBOLS.get(region, '$')

def test_complete_flow():
    """Test complete user flow: register -> add data -> get analysis"""
    
    print("\n" + "=" * 70)
    print("COMPLETE INTEGRATION TEST")
    print("=" * 70)
    
    service = ExpensewiseService()
    
    # STEP 1: Register
    print("\n[STEP 1] REGISTER NEW USER")
    print("-" * 70)
    reg = service.register_user(
        name="Emma Creative",
        email="emma@creative.com",
        age=26,
        region="US",
        ethical_preference="sustainable"
    )
    user_id = reg['user_id']
    print(f"[OK] {reg['message']}")
    
    # STEP 2: Add income
    print("\n[STEP 2] ADD INCOME")
    print("-" * 70)
    service.add_income(user_id, monthly_salary=4500, bonus=500, other_income=300)
    print("[OK] Income: $4,500 (salary) + $500 (bonus) + $300 (other) = $5,300/month")
    
    # STEP 3: Add expenses
    print("\n[STEP 3] ADD EXPENSES")
    print("-" * 70)
    expenses = [
        ('Housing', 1100),
        ('Food', 400),
        ('Entertainment', 350),
        ('Art Supplies', 200),
        ('Transport', 300),
        ('Utilities', 150),
        ('Internet', 80),
        ('Health', 120),
    ]
    for cat, amt in expenses:
        service.add_expense(user_id, amt, cat)
    total = sum(amt for _, amt in expenses)
    print(f"[OK] Added {len(expenses)} expense categories (Total: ${total})")
    
    # STEP 4: Add hobbies
    print("\n[STEP 4] ADD HOBBIES")
    print("-" * 70)
    service.save_hobbies(user_id, "Art, Photography, Reading")
    print("[OK] Hobbies: Art, Photography, Reading")
    
    # STEP 5: Get financial summary
    print("\n[STEP 5] CALCULATE FINANCIAL SUMMARY")
    print("-" * 70)
    summary = service.get_financial_summary(user_id)
    print(f"[OK] Income: ${summary['total_income']:.2f}")
    print(f"[OK] Expenses: ${summary['total_expenses']:.2f}")
    print(f"[OK] Savings: ${summary['savings']:.2f}")
    print(f"[OK] Savings Rate: {(summary['savings']/summary['total_income']*100):.1f}%")
    
    # STEP 6: Get personalized analysis
    print("\n[STEP 6] GENERATE PERSONALIZED ANALYSIS")
    print("-" * 70)
    user = service.get_user(user_id)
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
    
    print("[OK] Analysis generated")
    
    # STEP 7: Display analysis
    print("\n[STEP 7] DISPLAY PERSONALIZED ANALYSIS")
    print("=" * 70)
    print(analysis)
    print("=" * 70)
    
    # STEP 8: Verify personalization
    print("\n[STEP 8] VERIFICATION")
    print("-" * 70)
    
    checks = {
        "Shows Emma's income": "$5,300" in analysis or "$5300" in analysis,
        "Shows Emma's expenses": "$2700" in analysis or "$2,700" in analysis,
        "Shows Emma's savings": "$2,600" in analysis or "$2600" in analysis,
        "Mentions Art hobby": "Art" in analysis,
        "Mentions Photography": "Photography" in analysis,
        "Mentions Reading": "Reading" in analysis,
        "Provides hobby advice": "Allocate" in analysis and "hobby" in analysis.lower(),
        "Shows action items": "Action Items" in analysis,
        "Not generic": "Start tracking" not in analysis,
    }
    
    all_pass = True
    for check, result in checks.items():
        status = "[PASS]" if result else "[FAIL]"
        print(f"{status} {check}")
        all_pass = all_pass and result
    
    print("\n" + "=" * 70)
    if all_pass:
        print("[SUCCESS] Complete flow works! Analysis is fully personalized.")
    else:
        print("[FAILED] Some checks didn't pass")
    print("=" * 70)

if __name__ == '__main__':
    test_complete_flow()
