#!/usr/bin/env python3
"""Test personalized financial analysis"""

from src.expensewise_service import ExpensewiseService
from src.tools.finance_tools import InsightGenerator

def test_personalized_analysis():
    """Test that analysis is personalized and hobby-aware"""
    
    service = ExpensewiseService()
    
    # Register a user with hobbies
    reg_result = service.register_user(
        name="Alex Travel",
        email="alex@hobbies.com",
        age=28,
        region="US",
        ethical_preference="sustainable"
    )
    user_id = reg_result['user_id']
    
    # Add income
    service.add_income(user_id, monthly_salary=4500, bonus=500, other_income=0)
    
    # Add specific expenses
    expenses_data = [
        {'category': 'Food', 'amount': 600, 'description': 'Groceries and dining'},
        {'category': 'Travel', 'amount': 800, 'description': 'Car payments and gas'},
        {'category': 'Entertainment', 'amount': 400, 'description': 'Movies and hobbies'},
        {'category': 'Housing', 'amount': 1200, 'description': 'Rent'},
        {'category': 'Utilities', 'amount': 200, 'description': 'Power and water'},
        {'category': 'Internet', 'amount': 80, 'description': 'WiFi and streaming'},
        {'category': 'Health', 'amount': 150, 'description': 'Gym and medicine'},
    ]
    
    for exp in expenses_data:
        service.add_expense(user_id, exp['amount'], exp['category'], exp['description'])
    
    # Add hobbies
    service.save_hobbies(user_id, "Travel, Photography, Hiking")
    
    # Get user data
    user = service.get_user(user_id)
    summary = service.get_financial_summary(user_id)
    expenses = service.get_expenses(user_id)
    hobbies = user.get('hobbies', '').split(',')
    hobbies = [h.strip() for h in hobbies if h.strip()]
    
    print("=" * 70)
    print("PERSONALIZED FINANCIAL ANALYSIS TEST")
    print("=" * 70)
    print(f"\nUser: {user['name']}")
    print(f"Age: {user['age']}, Region: {user['region']}")
    print(f"Hobbies: {', '.join(hobbies)}")
    print(f"\nFinancial Summary:")
    print(f"  Income: ${summary['total_income']:.2f}")
    print(f"  Expenses: ${summary['total_expenses']:.2f}")
    print(f"  Savings: ${summary['savings']:.2f}")
    print(f"  Savings Rate: {(summary['savings']/summary['total_income']*100):.1f}%")
    print(f"\nExpenses by Category:")
    for exp in expenses:
        print(f"  - {exp['category']}: ${exp['amount']:.2f}")
    
    # Generate personalized analysis
    print("\n" + "=" * 70)
    print("GENERATED ANALYSIS:")
    print("=" * 70)
    analysis = InsightGenerator.generate_personalized_analysis(
        user=user,
        financial_summary=summary,
        expenses=expenses,
        hobbies=hobbies,
        currency="$"
    )
    print(analysis)
    
    # Verify analysis is personalized
    print("\n" + "=" * 70)
    print("VERIFICATION:")
    print("=" * 70)
    
    checks = [
        ("Contains user's actual income amount", "$5000" in analysis or "$5,000" in analysis),
        ("Contains user's highest expense category", "Housing" in analysis),
        ("Mentions hobby: Travel", "Travel" in analysis),
        ("Mentions hobby: Photography", "Photography" in analysis),
        ("Contains specific savings rate", "31.4%" in analysis),
        ("Contains action items", "Action Items" in analysis),
        ("Contains hobby-specific advice", "budget" in analysis.lower() and "hobby" in analysis.lower()),
        ("NOT generic advice", "Start tracking your expenses" not in analysis),
    ]
    
    all_passed = True
    for check_name, result in checks:
        status = "[PASS]" if result else "[FAIL]"
        print(f"{status} {check_name}")
        all_passed = all_passed and result
    
    print("\n" + "=" * 70)
    if all_passed:
        print("[PASS] ALL CHECKS PASSED - Analysis is personalized and hobby-aware!")
    else:
        print("[NOTE] Some checks failed - Review the analysis above")
    print("=" * 70)

if __name__ == '__main__':
    test_personalized_analysis()
