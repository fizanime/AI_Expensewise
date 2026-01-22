#!/usr/bin/env python3
"""Test the /api/analysis endpoint"""

import sys
import json
from src.expensewise_service import ExpensewiseService
from src.tools.finance_tools import InsightGenerator

# Currency mapping by region
CURRENCY_SYMBOLS = {
    'US': '$',
    'UK': '£',
    'India': '₹',
    'Europe': '€',
    'Canada': 'C$',
    'Australia': 'A$',
    'Japan': '¥',
}

def get_currency_symbol(region):
    """Get currency symbol based on region"""
    return CURRENCY_SYMBOLS.get(region, '$')

def test_analysis_endpoint():
    """Simulate the /api/analysis endpoint"""
    
    service = ExpensewiseService()
    
    # Register user with hobbies
    reg_result = service.register_user(
        name="Sarah Gaming",
        email="sarah@gamer.com",
        age=32,
        region="US",
        ethical_preference="tech"
    )
    user_id = reg_result['user_id']
    print(f"[OK] User registered: {reg_result['message']}")
    
    # Add income
    service.add_income(user_id, monthly_salary=6000, bonus=1000, other_income=200)
    print("[OK] Income added: $6000 salary + $1000 bonus + $200 other")
    
    # Add specific expenses
    expenses_data = [
        {'amount': 400, 'category': 'Food'},
        {'amount': 1500, 'category': 'Housing'},
        {'amount': 300, 'category': 'Entertainment'},
        {'amount': 400, 'category': 'Gaming'},
        {'amount': 200, 'category': 'Internet'},
        {'amount': 150, 'category': 'Health'},
        {'amount': 600, 'category': 'Transport'},
    ]
    
    for exp in expenses_data:
        service.add_expense(user_id, exp['amount'], exp['category'])
    print(f"[OK] Added {len(expenses_data)} expense categories")
    
    # Add hobbies
    service.save_hobbies(user_id, "Gaming, Photography, Tech")
    print("[OK] Hobbies saved: Gaming, Photography, Tech")
    
    # Simulate /api/analysis endpoint logic
    print("\n" + "=" * 70)
    print("SIMULATING /api/analysis ENDPOINT")
    print("=" * 70)
    
    user = service.get_user(user_id)
    expenses = service.get_expenses(user_id)
    
    hobbies = user.get('hobbies', '').split(',') if user.get('hobbies') else []
    hobbies = [h.strip() for h in hobbies if h.strip()]
    
    currency = get_currency_symbol(user.get('region'))
    summary = service.get_financial_summary(user_id)
    
    # Generate personalized analysis
    analysis = InsightGenerator.generate_personalized_analysis(
        user=user,
        financial_summary=summary,
        expenses=expenses,
        hobbies=hobbies,
        currency=currency
    )
    
    # Display response
    print("\nAPI Response:")
    print(json.dumps({
        "success": True,
        "analysis": analysis[:200] + "..."  # Truncate for display
    }, indent=2))
    
    print("\n" + "=" * 70)
    print("FULL ANALYSIS OUTPUT:")
    print("=" * 70)
    print(analysis)
    
    # Verify personalization
    print("\n" + "=" * 70)
    print("PERSONALIZATION CHECKS:")
    print("=" * 70)
    
    tests = [
        ("Shows real income", "$7200" in analysis or "$7,200" in analysis),
        ("Shows real expenses", "$3550" in analysis or "$3,550" in analysis),
        ("Recognizes Gaming hobby", "Gaming" in analysis or "gaming" in analysis),
        ("Provides hobby advice", "Gaming" in analysis and ("budget" in analysis.lower() or "allocation" in analysis.lower())),
        ("Shows savings amount", "$3650" in analysis or "$3,650" in analysis),
        ("Specific to this user (not generic)", "Start tracking" not in analysis and "Set a savings goal" not in analysis),
    ]
    
    all_pass = True
    for test_name, result in tests:
        status = "[PASS]" if result else "[FAIL]"
        print(f"{status} {test_name}")
        all_pass = all_pass and result
    
    print("\n" + "=" * 70)
    if all_pass:
        print("[PASS] Endpoint returns personalized, hobby-aware analysis!")
    else:
        print("[WARN] Some checks failed")
    print("=" * 70)

if __name__ == '__main__':
    test_analysis_endpoint()
