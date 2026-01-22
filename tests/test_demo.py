"""
Test suite for Expensewise
"""

from src.expensewise_service import ExpensewiseService
from src.tools.finance_tools import FinanceTools, InvestmentTools, InsightGenerator

def test_user_registration():
    """Test user registration"""
    service = ExpensewiseService()
    result = service.register_user("John Doe", "john@example.com", 28, "US", "sustainable")
    assert result['success'] == True
    assert result['user_id'] == 1
    print("✅ User registration test passed")

def test_income_tracking():
    """Test income recording"""
    service = ExpensewiseService()
    service.register_user("Jane Doe", "jane@example.com", 32, "India", "tech")
    income = service.add_income(1, 5000, 500, 0)
    assert income['success'] == True
    assert income['total_income'] == 5500
    print("✅ Income tracking test passed")

def test_expense_logging():
    """Test expense logging"""
    service = ExpensewiseService()
    service.register_user("Bob Smith", "bob@example.com", 45, "UK", "mixed")
    service.add_income(1, 6000, 0, 0)
    
    service.add_expense(1, 1200, "rent", "Monthly rent")
    service.add_expense(1, 300, "food", "Groceries")
    service.add_expense(1, 100, "travel", "Fuel")
    
    expenses = service.get_expenses(1, 30)
    assert len(expenses) == 3
    assert sum([e['amount'] for e in expenses]) == 1600
    print("✅ Expense logging test passed")

def test_overspending_detection():
    """Test overspending detection"""
    tools = FinanceTools()
    
    category_expenses = {
        "rent": 2400,    # 40% of 6000 - too high
        "food": 600,     # 10% - normal
        "travel": 300,   # 5% - normal
    }
    
    analysis = tools.detect_overspending(3300, 6000, category_expenses)
    assert analysis['category_breakdown']['rent']['status'] in ['warning', 'critical']
    print("✅ Overspending detection test passed")

def test_investment_recommendations():
    """Test investment recommendations"""
    advisor = InvestmentTools()
    
    recs = advisor.recommend_investments(age=28, region="US", 
                                        ethical_preference="sustainable",
                                        available_savings=2000)
    
    assert len(recs) > 0
    assert recs[0]['age_group'] == 'young'
    assert recs[0]['region'] == 'US'
    print("✅ Investment recommendations test passed")

def test_financial_summary():
    """Test complete financial summary"""
    service = ExpensewiseService()
    service.register_user("Alice", "alice@example.com", 35, "US", "mixed")
    
    service.add_income(1, 7000, 1000, 500)
    service.add_loan(1, "home", 300000, 1500, 180)
    service.add_loan(1, "student", 50000, 300, 60)
    service.add_credit_card(1, "Chase", 10000, 4000)
    
    service.add_expense(1, 1500, "rent", "Apartment")
    service.add_expense(1, 500, "food", "Groceries")
    service.add_expense(1, 200, "travel", "Gas")
    service.add_expense(1, 100, "utilities", "Power")
    
    summary = service.get_financial_summary(1)
    
    assert summary['total_income'] == 8500
    assert summary['total_loans_emi'] == 1800
    assert summary['total_credit_usage'] == 4000
    assert summary['net_available_income'] == 2700
    assert summary['total_expenses'] == 2300
    assert summary['savings'] == 400
    
    print("✅ Financial summary test passed")

def test_insights_generation():
    """Test insight generation"""
    gen = InsightGenerator()
    
    financial_summary = {
        "total_income": 5000,
        "savings": 1000,
        "savings_percentage": 20,
        "total_loans_emi": 500,
        "total_credit_usage": 200
    }
    
    spending_patterns = [
        {
            "category": "food",
            "total_spent": 800,
            "percentage_of_income": 16,
            "status": "normal",
            "trend": "stable"
        }
    ]
    
    insights = gen.generate_insights(financial_summary, spending_patterns)
    assert len(insights) > 0
    print("✅ Insights generation test passed")

def run_all_tests():
    """Run all tests"""
    print("🧪 Running Expensewise Tests\n")
    
    try:
        test_user_registration()
        test_income_tracking()
        test_expense_logging()
        test_overspending_detection()
        test_investment_recommendations()
        test_financial_summary()
        test_insights_generation()
        
        print("\n✅ ALL TESTS PASSED!")
    except AssertionError as e:
        print(f"\n❌ Test failed: {e}")
    except Exception as e:
        print(f"\n❌ Error: {e}")

if __name__ == "__main__":
    run_all_tests()
