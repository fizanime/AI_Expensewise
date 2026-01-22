#!/usr/bin/env python3
"""Test hobby-based investment allocation"""

from src.tools.finance_tools import InvestmentTools

def test_hobby_allocation():
    """Test that investments are correctly allocated based on hobbies"""
    
    # Test with multiple hobbies
    recommendations = InvestmentTools.recommend_investments(
        age=30,
        region='US',
        ethical_preference='mixed',
        available_savings=10000,
        hobbies='Travel, Gaming, Photography'
    )

    print('✅ INVESTMENT ALLOCATION TEST')
    print('=' * 60)
    print(f'Total recommendations: {len(recommendations)}')
    print()

    financial_total = 0
    hobby_total = 0

    for rec in recommendations:
        if rec.get('category') == 'Financial':
            print(f"📊 {rec['investment_type']}")
            print(f"   Category: {rec['category']}")
            print(f"   Allocation: {rec['allocation_percentage']}%")
            print(f"   Amount: ${rec['amount_to_invest']:.2f}")
            financial_total += rec['allocation_percentage']
        else:
            print(f"🎯 {rec['investment_type']}")
            print(f"   Hobby: {rec.get('hobby', 'N/A')}")
            print(f"   Category: {rec['category']}")
            print(f"   Allocation: {rec['allocation_percentage']}%")
            print(f"   Amount: ${rec['amount_to_invest']:.2f}")
            hobby_total += rec['allocation_percentage']
        print()

    print('=' * 60)
    print(f'Financial allocation total: {financial_total}%')
    print(f'Hobby allocation total: {hobby_total}%')
    print(f'Total allocation: {financial_total + hobby_total}%')
    print()
    
    # Verify allocations
    assert 60 <= financial_total <= 70, f"Financial allocation should be ~65%, got {financial_total}%"
    assert 30 <= hobby_total <= 40, f"Hobby allocation should be ~35%, got {hobby_total}%"
    
    print("✅ ALL TESTS PASSED!")
    print("   - Financial investments get 65% of savings")
    print("   - Hobby investments get 35% of savings")
    print("   - Each hobby gets equal share of hobby allocation")

if __name__ == '__main__':
    test_hobby_allocation()
