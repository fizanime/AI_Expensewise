"""
Expensewise - AI Personal Finance Tracker
Main entry point for the application
"""

from src.expensewise_service import ExpensewiseService
from src.tools.finance_tools import FinanceTools, InvestmentTools, InsightGenerator
import json

def main():
    """Main entry point"""
    print("🚀 EXPENSEWISE - AI Personal Finance Tracker")
    print("=" * 50)
    
    service = ExpensewiseService()
    
    # Interactive menu
    while True:
        print("\n📋 MENU")
        print("1. Register User")
        print("2. Add Income")
        print("3. Add Loan")
        print("4. Add Credit Card")
        print("5. Log Expense")
        print("6. View Financial Summary")
        print("7. Analyze Spending")
        print("8. Get Insights")
        print("9. Get Investment Recommendations")
        print("10. View Quick Overview")
        print("11. Run Demo")
        print("0. Exit")
        
        choice = input("\nSelect option (0-11): ")
        
        if choice == "0":
            print("👋 Goodbye!")
            break
        
        elif choice == "1":
            name = input("Name: ")
            email = input("Email: ")
            age = int(input("Age: "))
            region = input("Region (US/India/UK): ")
            ethics = input("Ethical preference (sustainable/tech/mixed): ")
            result = service.register_user(name, email, age, region, ethics)
            print(f"✅ Registered! User ID: {result['user_id']}")
        
        elif choice == "2":
            user_id = int(input("User ID: "))
            salary = float(input("Monthly Salary: "))
            bonus = float(input("Bonus (0 if none): ") or "0")
            other = float(input("Other Income (0 if none): ") or "0")
            service.add_income(user_id, salary, bonus, other)
            print(f"✅ Income recorded!")
        
        elif choice == "3":
            user_id = int(input("User ID: "))
            loan_type = input("Loan type (student/home/auto/personal): ")
            principal = float(input("Principal amount: "))
            emi = float(input("Monthly EMI: "))
            months = int(input("Months remaining: "))
            service.add_loan(user_id, loan_type, principal, emi, months)
            print(f"✅ Loan added!")
        
        elif choice == "4":
            user_id = int(input("User ID: "))
            name = input("Card name: ")
            limit = float(input("Card limit: "))
            usage = float(input("Current usage (0 if none): ") or "0")
            service.add_credit_card(user_id, name, limit, usage)
            print(f"✅ Credit card added!")
        
        elif choice == "5":
            user_id = int(input("User ID: "))
            amount = float(input("Amount: "))
            category = input("Category (rent/food/travel/hobbies/utilities/healthcare/other): ")
            desc = input("Description: ")
            service.add_expense(user_id, amount, category, desc)
            print(f"✅ Expense logged!")
        
        elif choice == "6":
            user_id = int(input("User ID: "))
            summary = service.get_financial_summary(user_id)
            print("\n📊 FINANCIAL SUMMARY")
            print(f"Month: {summary['month']}")
            print(f"Total Income: ${summary['total_income']:,.2f}")
            print(f"Obligations: ${summary['total_loans_emi'] + summary['total_credit_usage']:,.2f}")
            print(f"Available: ${summary['net_available_income']:,.2f}")
            print(f"Total Spent: ${summary['total_expenses']:,.2f}")
            print(f"Savings: ${summary['savings']:,.2f}")
            print(f"Savings Rate: {summary['savings_percentage']:.1f}%")
        
        elif choice == "7":
            user_id = int(input("User ID: "))
            analysis = service.analyze_spending(user_id)
            print("\n📊 SPENDING ANALYSIS")
            print(f"Total Spent: ${analysis['total_spent']:,.2f}")
            print(f"Percentage of Income: {analysis['total_percentage']:.1f}%")
            if analysis['alerts']:
                print("\n⚠️ ALERTS:")
                for alert in analysis['alerts']:
                    print(f"  {alert}")
        
        elif choice == "8":
            user_id = int(input("User ID: "))
            insights = service.get_insights(user_id)
            print("\n💡 INSIGHTS")
            for i, insight in enumerate(insights, 1):
                print(f"{i}. {insight}")
        
        elif choice == "9":
            user_id = int(input("User ID: "))
            recs = service.get_investment_recommendations(user_id)
            print("\n💰 INVESTMENT RECOMMENDATIONS")
            for rec in recs:
                print(f"\n{rec['investment_type']}")
                print(f"  Return: {rec['return_range']}")
                print(f"  Risk: {rec['risk_level']}")
                print(f"  Why: {rec['why_simple']}")
                print(f"  Amount: ${rec['amount_to_invest']:,.2f}")
        
        elif choice == "10":
            user_id = int(input("User ID: "))
            overview = service.get_quick_summary(user_id)
            print("\n📈 QUICK OVERVIEW")
            print(f"User: {overview['user_name']}")
            print(f"Month: {overview['month']}")
            print(f"Status: {overview['status']}")
            print(f"\nFinancial Health:")
            for key, value in overview['financial_health'].items():
                print(f"  {key}: {value}")
        
        elif choice == "11":
            print("\n🎬 Running demo...\n")
            # Run demo with sample data
            result = service.register_user("Demo User", "demo@example.com", 28, "US", "sustainable")
            user_id = result['user_id']
            
            service.add_income(user_id, 5000, 500, 200)
            service.add_loan(user_id, "student", 50000, 500, 24)
            service.add_loan(user_id, "auto", 20000, 400, 12)
            service.add_credit_card(user_id, "Chase", 10000, 3500)
            service.add_credit_card(user_id, "AmEx", 15000, 6000)
            
            expenses = [
                (1200, "rent", "Monthly rent"),
                (400, "food", "Groceries and dining"),
                (150, "travel", "Gas and parking"),
                (100, "utilities", "Electric and water"),
                (200, "hobbies", "Books and games"),
            ]
            for amount, cat, desc in expenses:
                service.add_expense(user_id, amount, cat, desc)
            
            # Show results
            summary = service.get_financial_summary(user_id)
            print(f"✅ Demo user created (ID: {user_id})")
            print(f"\nIncome: ${summary['total_income']:,.2f}")
            print(f"Available: ${summary['net_available_income']:,.2f}")
            print(f"Spent: ${summary['total_expenses']:,.2f}")
            print(f"Savings: ${summary['savings']:,.2f} ({summary['savings_percentage']:.1f}%)")
            
            insights = service.get_insights(user_id)
            print(f"\nTop Insights:")
            for insight in insights[:3]:
                print(f"  {insight}")

if __name__ == "__main__":
    main()
