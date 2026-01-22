from flask import Flask, render_template, request, jsonify, session, redirect
from src.expensewise_service import ExpensewiseService
from crewai import Agent, Task, Crew
import os
from datetime import datetime
from collections import defaultdict

# Currency mapping by region
CURRENCY_SYMBOLS = {
    'US': '$',
    'UK': '£',
    'India': '₹',
    'Europe': '€',
    'Canada': 'C$',
    'Australia': 'A$',
    'Japan': '¥',
    'India': '₹',
    'Saudi Arabia': '﷼',
    'UAE': 'د.إ',
    'Mexico': '$',
    'Brazil': 'R$',
    'China': '¥',
}

def get_currency_symbol(region):
    """Get currency symbol based on region"""
    return CURRENCY_SYMBOLS.get(region, '$')

app = Flask(__name__, template_folder='templates', static_folder='static')
app.secret_key = os.getenv("SECRET_KEY", "your-secret-key-here")

# Initialize service
service = ExpensewiseService()

# ============ ROUTES ============

@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    """User registration page"""
    if request.method == 'POST':
        data = request.get_json()
        try:
            result = service.register_user(
                name=data['name'],
                email=data['email'],
                age=int(data['age']),
                region=data['region'],
                ethical_preference=data['ethical_preference']
            )
            
            if not result.get('success'):
                return jsonify({"success": False, "error": result.get('error')}), 400
            
            session['user_id'] = result['user_id']
            return jsonify({"success": True, "user_id": result['user_id']})
        except Exception as e:
            return jsonify({"success": False, "error": str(e)}), 400
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login page"""
    if request.method == 'POST':
        data = request.get_json()
        try:
            email = data.get('email')
            if not email:
                return jsonify({"success": False, "error": "Email is required"}), 400
            
            result = service.login_user(email)
            
            if not result.get('success'):
                return jsonify({"success": False, "error": result.get('error')}), 401
            
            session['user_id'] = result['user_id']
            return jsonify({"success": True, "user_id": result['user_id'], "name": result.get('name')})
        except Exception as e:
            return jsonify({"success": False, "error": str(e)}), 400
    return render_template('login.html')

@app.route('/logout', methods=['GET', 'POST'])
def logout():
    """User logout"""
    session.clear()
    return redirect('/')

@app.route('/dashboard')
def dashboard():
    """User dashboard"""
    user_id = session.get('user_id')
    if not user_id:
        return redirect('/register')
    
    user = service.get_user(user_id)
    return render_template('dashboard.html', user=user)

@app.route('/api/income', methods=['GET', 'POST'])
def income():
    """Income management API"""
    user_id = session.get('user_id')
    if not user_id:
        return jsonify({"error": "Not authenticated"}), 401
    
    if request.method == 'POST':
        data = request.get_json()
        try:
            result = service.add_income(
                user_id=user_id,
                monthly_salary=float(data['monthly_salary']),
                bonus=float(data.get('bonus', 0)),
                other_income=float(data.get('other_income', 0))
            )
            return jsonify(result)
        except Exception as e:
            return jsonify({"success": False, "error": str(e)}), 400
    
    # GET current income
    income_data = service.get_income(user_id)
    return jsonify(income_data)

@app.route('/api/hobbies', methods=['GET', 'POST'])
def hobbies():
    """Hobbies management API"""
    user_id = session.get('user_id')
    if not user_id:
        return jsonify({"error": "Not authenticated"}), 401
    
    if request.method == 'POST':
        data = request.get_json()
        try:
            hobbies_list = data.get('hobbies', '')
            result = service.save_hobbies(user_id, hobbies_list)
            if result.get("success"):
                return jsonify({"success": True, "hobbies": hobbies_list})
            return jsonify({"success": False, "error": result.get("error")}), 404
        except Exception as e:
            return jsonify({"success": False, "error": str(e)}), 400
    
    # GET hobbies
    try:
        hobbies = service.get_hobbies(user_id)
        return jsonify({"hobbies": hobbies})
    except Exception as e:
        return jsonify({"hobbies": ""})

@app.route('/api/expenses', methods=['GET', 'POST'])
def expenses():
    """Expense management API"""
    user_id = session.get('user_id')
    if not user_id:
        return jsonify({"error": "Not authenticated"}), 401
    
    if request.method == 'POST':
        data = request.get_json()
        try:
            result = service.add_expense(
                user_id=user_id,
                amount=float(data['amount']),
                category=data['category'],
                description=data.get('description', '')
            )
            return jsonify(result)
        except Exception as e:
            return jsonify({"success": False, "error": str(e)}), 400
    
    # GET all expenses
    expenses_data = service.get_expenses(user_id)
    return jsonify(expenses_data)

@app.route('/api/loans', methods=['GET', 'POST'])
def loans():
    """Loan management API"""
    user_id = session.get('user_id')
    if not user_id:
        return jsonify({"error": "Not authenticated"}), 401
    
    if request.method == 'POST':
        data = request.get_json()
        try:
            result = service.add_loan(
                user_id=user_id,
                loan_type=data['loan_type'],
                principal=float(data['principal']),
                emi=float(data['emi']),
                months_remaining=int(data['months_remaining'])
            )
            return jsonify(result)
        except Exception as e:
            return jsonify({"success": False, "error": str(e)}), 400
    
    # GET all loans
    loans_data = service.get_loans(user_id)
    return jsonify(loans_data)

@app.route('/api/credit-cards', methods=['GET', 'POST'])
def credit_cards():
    """Credit card management API"""
    user_id = session.get('user_id')
    if not user_id:
        return jsonify({"error": "Not authenticated"}), 401
    
    if request.method == 'POST':
        data = request.get_json()
        try:
            result = service.add_credit_card(
                user_id=user_id,
                card_name=data['card_name'],
                credit_limit=float(data['credit_limit']),
                current_usage=float(data['current_usage']),
                interest_rate=float(data.get('interest_rate', 0))
            )
            return jsonify(result)
        except Exception as e:
            return jsonify({"success": False, "error": str(e)}), 400
    
    # GET all credit cards
    cards_data = service.get_credit_cards(user_id)
    return jsonify(cards_data)

@app.route('/api/analysis', methods=['GET'])
def analysis():
    """Run AI analysis on user's financial data"""
    user_id = session.get('user_id')
    if not user_id:
        return jsonify({"error": "Not authenticated"}), 401
    
    try:
        user = service.get_user(user_id)
        if not user:
            return jsonify({"success": False, "error": "User not found"}), 404
        
        expenses = service.get_expenses(user_id)
        income = service.get_income(user_id)
        loans = service.get_loans(user_id)
        credit_cards = service.get_credit_cards(user_id)
        
        # Validate user has data
        if not income or (not income.get('monthly_salary') and not income.get('bonus')):
            return jsonify({"success": False, "error": "Please add income information first"}), 400
        
        # Calculate specific metrics
        total_income = income.get('monthly_salary', 0) + income.get('bonus', 0) + income.get('other_income', 0)
        total_expenses = sum([e.get('amount', 0) for e in expenses])
        total_loan_emi = sum([l.get('emi', 0) for l in loans])
        total_card_usage = sum([c.get('current_usage', 0) for c in credit_cards])
        total_card_limit = sum([c.get('limit', 0) for c in credit_cards])
        
        # Category breakdown
        expense_categories = {}
        for exp in expenses:
            cat = exp.get('category', 'Other')
            expense_categories[cat] = expense_categories.get(cat, 0) + exp.get('amount', 0)
        
        highest_expense_category = max(expense_categories, key=expense_categories.get) if expense_categories else "None"
        highest_expense_amount = max(expense_categories.values()) if expense_categories else 0
        
        hobbies = user.get('hobbies', '').split(',') if user.get('hobbies') else []
        hobbies = [h.strip() for h in hobbies if h.strip()]
        
        # Get currency symbol for user's region
        currency = get_currency_symbol(user.get('region'))
        
        # Get financial summary for analysis
        summary = service.get_financial_summary(user_id)
        
        # Generate personalized analysis based on actual data and hobbies
        from src.tools.finance_tools import InsightGenerator
        analysis_text = InsightGenerator.generate_personalized_analysis(
            user=user,
            financial_summary=summary,
            expenses=expenses,
            hobbies=hobbies,
            currency=currency
        )
        
        return jsonify({"success": True, "analysis": analysis_text})
    except Exception as e:
        import traceback
        print(traceback.format_exc())
        return jsonify({"success": False, "error": f"Analysis failed: {str(e)}"}), 500

@app.route('/api/investments', methods=['GET'])
def investments():
    """Get personalized investment recommendations based on hobbies and savings"""
    user_id = session.get('user_id')
    if not user_id:
        return jsonify({"success": False, "error": "User not authenticated"}), 401
    
    try:
        user = service.get_user(user_id)
        if not user:
            return jsonify({"success": False, "error": "User not found"}), 404
        
        recommendations = service.get_investment_recommendations(user_id)
        summary = service.get_financial_summary(user_id)
        
        # Categorize recommendations
        financial_investments = [r for r in recommendations if r.get('category') == 'Financial']
        hobby_investments = [r for r in recommendations if r.get('category') == 'Experience/Hobby']
        
        return jsonify({
            "success": True,
            "total_savings": summary.get('savings', 0),
            "financial_investments": financial_investments,
            "hobby_investments": hobby_investments,
            "hobbies": user.get('hobbies', '').split(',') if user.get('hobbies') else [],
            "allocation_summary": {
                "financial_allocation": "65%",
                "hobby_allocation": "35%",
                "message": "Invest 65% in financial instruments for long-term growth, 35% in hobbies/experiences for quality of life"
            }
        })
    except Exception as e:
        import traceback
        print(traceback.format_exc())
        return jsonify({"success": False, "error": f"Failed to get recommendations: {str(e)}"}), 500

@app.route('/api/recommendations', methods=['GET'])
def recommendations():
    """Get AI-powered UI/UX recommendations for dashboard"""
    user_id = session.get('user_id')
    if not user_id:
        return jsonify({"error": "Not authenticated"}), 401
    
    try:
        user = service.get_user(user_id)
        if not user:
            return jsonify({"success": False, "error": "User not found"}), 404
        
        expenses = service.get_expenses(user_id)
        income = service.get_income(user_id)
        
        # Prepare data for UI agent
        total_income = income.get('monthly_salary', 0) + income.get('bonus', 0)
        total_expenses = sum([e.get('amount', 0) for e in expenses])
        
        ui_agent = service.crew_agents.create_ui_designer_agent()
        
        # Create a simple task for UI recommendations
        task = Task(
            description=f"""Based on this user's financial data:
            - Monthly Income: ${total_income}
            - Total Monthly Expenses: ${total_expenses}
            - Number of Expenses: {len(expenses)}
            - User Region: {user.get('region', 'Unknown')}
            
            Recommend the best dashboard widgets and visualizations to help them understand their finances better.""",
            agent=ui_agent,
            expected_output="3-5 specific dashboard recommendations with explanation of why each would be helpful"
        )
        
        crew = Crew(
            agents=[ui_agent],
            tasks=[task],
            verbose=False,
            memory=False
        )
        
        result = crew.kickoff()
        return jsonify({"success": True, "recommendations": str(result)})
    except Exception as e:
        import traceback
        print(traceback.format_exc())
        return jsonify({"success": False, "error": str(e)}), 500

@app.route('/api/charts/expense-breakdown', methods=['GET'])
def expense_breakdown():
    """Get expense breakdown data for pie chart"""
    user_id = session.get('user_id')
    if not user_id:
        return jsonify({"error": "Not authenticated"}), 401
    
    try:
        expenses = service.get_expenses(user_id)
        user = service.get_user(user_id)
        currency = get_currency_symbol(user.get('region', 'US'))
        
        # Group expenses by category
        category_totals = defaultdict(float)
        for expense in expenses:
            category = expense.get('category', 'Other')
            amount = expense.get('amount', 0)
            category_totals[category] += amount
        
        # Format for pie chart
        labels = list(category_totals.keys())
        data = list(category_totals.values())
        colors = ['#FF6384', '#36A2EB', '#FFCE56', '#4BC0C0', '#9966FF', '#FF9F40', '#FF6384']
        
        return jsonify({
            "success": True,
            "labels": labels,
            "data": data,
            "currency": currency,
            "colors": colors[:len(labels)]
        })
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route('/api/charts/income-vs-expenses', methods=['GET'])
def income_vs_expenses():
    """Get income vs expenses data for line graph"""
    user_id = session.get('user_id')
    if not user_id:
        return jsonify({"error": "Not authenticated"}), 401
    
    try:
        expenses = service.get_expenses(user_id)
        income = service.get_income(user_id)
        user = service.get_user(user_id)
        currency = get_currency_symbol(user.get('region', 'US'))
        
        # Group expenses by date
        daily_expenses = defaultdict(float)
        for expense in expenses:
            date = expense.get('date', '').split('T')[0]  # Get date only
            amount = expense.get('amount', 0)
            daily_expenses[date] += amount
        
        # Sort dates
        sorted_dates = sorted(daily_expenses.keys())
        
        # Calculate cumulative values
        total_income = income.get('monthly_salary', 0) + income.get('bonus', 0) + income.get('other_income', 0)
        
        return jsonify({
            "success": True,
            "dates": sorted_dates,
            "income": [total_income] * len(sorted_dates),
            "expenses": [daily_expenses[d] for d in sorted_dates],
            "currency": currency
        })
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route('/api/charts/transaction-history', methods=['GET'])
def transaction_history():
    """Get latest transactions for table"""
    user_id = session.get('user_id')
    if not user_id:
        return jsonify({"error": "Not authenticated"}), 401
    
    try:
        expenses = service.get_expenses(user_id)
        user = service.get_user(user_id)
        currency = get_currency_symbol(user.get('region', 'US'))
        
        # Sort by date (newest first) and limit to 20
        sorted_expenses = sorted(expenses, key=lambda x: x.get('date', ''), reverse=True)[:20]
        
        transactions = []
        for exp in sorted_expenses:
            transactions.append({
                'date': exp.get('date', '').split('T')[0],
                'category': exp.get('category', 'Other'),
                'description': exp.get('description', ''),
                'amount': exp.get('amount', 0)
            })
        
        return jsonify({
            "success": True,
            "transactions": transactions,
            "currency": currency
        })
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route('/api/charts/financial-summary', methods=['GET'])
def financial_summary_api():
    """Get financial summary for dashboard"""
    user_id = session.get('user_id')
    if not user_id:
        return jsonify({"error": "Not authenticated"}), 401
    
    try:
        summary = service.get_financial_summary(user_id)
        user = service.get_user(user_id)
        currency = get_currency_symbol(user.get('region', 'US'))
        
        return jsonify({
            "success": True,
            "total_income": summary.get('total_income', 0),
            "total_expenses": summary.get('total_expenses', 0),
            "net_available": summary.get('net_available_income', 0),
            "savings": summary.get('savings', 0),
            "savings_rate": summary.get('savings_percentage', 0),
            "currency": currency
        })
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({"error": "Not found"}), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({"error": "Internal server error"}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
