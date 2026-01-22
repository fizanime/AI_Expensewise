# EXPENSEWISE - QUICK REFERENCE GUIDE

## 🚀 INSTALLATION & SETUP

```bash
# Install dependencies
pip install -r requirements.txt

# Create environment file
cp .env.example .env

# Add your OpenAI API key to .env
# OPENAI_API_KEY=sk-...

# Verify installation
python tests/test_demo.py
```

---

## 📋 CLI COMMANDS

### User Management
```bash
# Register new user
python -m src.cli register "John Doe" john@example.com 28 "US" "sustainable"

# View user profile
python -m src.cli profile 1
```

### Income Management
```bash
# Record monthly income
python -m src.cli add-income 1 5000 500 200
# Format: user_id, salary, bonus, other_income

# View current income
python -m src.cli income 1
```

### Loan Management
```bash
# Add a loan
python -m src.cli add-loan 1 "student" 50000 500 24
# Format: user_id, loan_type, principal, emi, months_remaining

# View all loans
python -m src.cli loans 1
```

### Credit Card Management
```bash
# Add credit card
python -m src.cli add-card 1 "Chase Sapphire" 10000 3500
# Format: user_id, card_name, limit, current_usage

# View credit cards
python -m src.cli cards 1
```

### Expense Management
```bash
# Log an expense
python -m src.cli add-expense 1 1200 "rent" "Monthly apartment"
# Format: user_id, amount, category, description

# View expenses (last 30 days)
python -m src.cli expenses 1

# View expenses (custom period)
python -m src.cli expenses 1 --days 90
```

### Analysis & Insights
```bash
# Financial summary for the month
python -m src.cli summary 1

# Spending analysis with alerts
python -m src.cli spending 1

# Get AI insights
python -m src.cli insights 1

# Get investment recommendations
python -m src.cli investments 1

# Quick one-page overview
python -m src.cli quick-overview 1
```

### Demo
```bash
# Run complete demo with sample data
python -m src.cli demo
```

---

## 💻 PROGRAMMATIC USAGE

```python
from src.expensewise_service import ExpensewiseService

# Initialize service
service = ExpensewiseService()

# Register user
result = service.register_user(
    name="Alex Johnson",
    email="alex@example.com",
    age=28,
    region="US",
    ethical_preference="sustainable"
)
user_id = result['user_id']

# Add income
service.add_income(user_id, monthly_salary=5000, bonus=500, other_income=200)

# Add loan
service.add_loan(user_id, loan_type="student", principal=50000, emi=500, months_remaining=24)

# Add credit card
service.add_credit_card(user_id, card_name="Chase", limit=10000, current_usage=3500)

# Log expense
service.add_expense(user_id, amount=1200, category="rent", description="Monthly rent")

# Get financial summary
summary = service.get_financial_summary(user_id)
print(f"Savings Rate: {summary['savings_percentage']:.1f}%")

# Get insights
insights = service.get_insights(user_id)
for insight in insights:
    print(insight)

# Get investment recommendations
recommendations = service.get_investment_recommendations(user_id)
for rec in recommendations:
    print(f"{rec['investment_type']}: {rec['why_simple']}")

# Get quick overview
overview = service.get_quick_summary(user_id)
print(overview)
```

---

## 🧪 RUNNING TESTS

```bash
# Run all tests
python tests/test_demo.py

# Tests included:
# ✅ User registration
# ✅ Income tracking
# ✅ Expense logging
# ✅ Overspending detection
# ✅ Investment recommendations
# ✅ Financial summary
# ✅ Insights generation
```

---

## 📊 DATA FORMATS

### Expense Categories (Pre-defined)
```
- rent
- food
- travel
- hobbies
- utilities
- healthcare
- other
```

### Loan Types
```
- student
- home
- auto
- personal
```

### Regions (With region-specific logic)
```
- US (401k, Index Funds, Stock Market)
- India (EPF, Mutual Funds, Fixed Deposits)
- UK (ISA, Pensions, Bonds)
```

### Ethical Preferences
```
- sustainable (Green, ESG, Renewable Energy)
- tech (Tech stocks, Growth funds)
- mixed (Diversified portfolio)
- conservative (Bonds, Fixed deposits)
```

---

## 🤖 HOW AGENTS WORK

### Agent Collaboration Flow
```
User Provides Data
    ↓
Financial Analyst Agent
└─> Calculates net available income
    
Spending Detective Agent  
└─> Analyzes expenses, detects overspending
    
Investment Advisor Agent
└─> Recommends investments based on age/region/ethics
    
Wellness Coach Agent
└─> Synthesizes everything into actionable plan
    ↓
Final Report with All Insights
```

### What Each Agent Does

**Financial Analyst**
- Input: Income, loans, credit card usage
- Calculation: Available income = Salary - EMIs - Credit obligations
- Output: Clear financial health summary

**Spending Detective**
- Input: All expenses with categories
- Analysis: Compares to recommended percentages
- Output: Alerts for overspending, trend analysis

**Investment Advisor**
- Input: Age, region, ethical preference, available savings
- Logic: Age-based risk assessment + region-specific products
- Output: 2-3 personalized investment recommendations

**Wellness Coach**
- Input: All analysis from above agents
- Action: Synthesizes into specific, doable steps
- Output: Encouragement + 3-5 specific actions for this week

---

## 📈 TYPICAL OUTPUTS

### Financial Summary (Monthly)
```json
{
  "total_income": 5700,
  "net_available_income": 4800,
  "total_expenses": 2050,
  "savings": 2750,
  "savings_percentage": 57.3,
  "month": "December 2025"
}
```

### Spending Analysis
```
Category Breakdown:
✅ Rent:       $1200 (25%) - NORMAL
✅ Food:       $500 (10%) - NORMAL
⚠️ Hobbies:    $200 (4%) - NORMAL but TRENDING UP
```

### Investment Recommendation
```json
{
  "investment_type": "Index Fund",
  "return_range": "10-15%",
  "risk_level": "Medium",
  "why_simple": "At your age (28), you can handle market swings",
  "amount_to_invest": 500
}
```

### Insights
```
1. 🎉 Excellent! You're saving 57% of your income
2. ⚠️ Hobbies trending up. Set a weekly budget of $40
3. 💡 Start investing $500/month in index fund
4. ✅ Your credit utilization is healthy at 35%
5. 🎯 Emergency fund should be $6,150 (3x expenses)
```

---

## 🔧 CUSTOMIZATION

### Add New Expense Category
Edit [src/tools/finance_tools.py](src/tools/finance_tools.py):
```python
recommended_categories = {
    "rent": 0.30,
    "food": 0.15,
    "travel": 0.10,
    "hobbies": 0.10,
    "utilities": 0.10,
    "healthcare": 0.05,
    "YourCategory": 0.20,  # ← Add here
    "other": 0.20
}
```

### Add New Region
Edit [src/tools/finance_tools.py](src/tools/finance_tools.py):
```python
REGION_PREFERENCES = {
    "US": ["401k", "Index Funds", "Real Estate"],
    "YourRegion": ["Product1", "Product2", "Product3"],  # ← Add
}
```

### Adjust Overspending Thresholds
Edit [src/tools/finance_tools.py](src/tools/finance_tools.py):
```python
# Current: Warning at 1.2x, Critical at 1.5x
if percentage > recommended * 100 * 1.2:  # ← Adjust here
    status = "warning"
elif percentage > recommended * 100 * 1.5:  # ← Adjust here
    status = "critical"
```

---

## 🔐 SECURITY CHECKLIST

- ✅ Store API keys in .env (never in code)
- ✅ Database connection strings in .env
- ✅ Use environment variables for secrets
- ✅ Validate all user inputs (Pydantic)
- ✅ Use SQLAlchemy ORM (prevents SQL injection)
- ✅ Hash passwords with bcrypt (if implementing auth)

---

## 📚 FILE REFERENCE

| File | Purpose |
|------|---------|
| `src/agents/crew_agents.py` | 4 CrewAI agent definitions |
| `src/tools/finance_tools.py` | Calculations & algorithms |
| `src/expensewise_service.py` | Main orchestrator service |
| `src/database/db.py` | SQLAlchemy ORM models |
| `src/models/schemas.py` | Pydantic data schemas |
| `src/cli.py` | User interface (CLI) |
| `README.md` | Full documentation |
| `ARCHITECTURE.md` | System design |
| `ONE_PAGE_SUMMARY.md` | Quick overview |

---

## 🎯 NEXT STEPS FOR EXPANSION

### Web API (FastAPI)
```python
from fastapi import FastAPI
app = FastAPI()

@app.post("/api/users/register")
async def register(user: UserSchema):
    service = ExpensewiseService()
    return service.register_user(...)
```

### Database (PostgreSQL)
```python
# Update .env
DATABASE_URL=postgresql://user:pass@localhost/expensewise

# SQLAlchemy supports it out-of-box
```

### Frontend (React)
```
Build dashboard with:
- Real-time expense logging
- Visual spending charts
- Investment portfolio tracker
- Mobile-responsive design
```

### Mobile App (React Native)
```
Port CLI to mobile:
- Push notifications for overspending
- Receipt scanning with OCR
- Offline functionality
```

---

## 🆘 TROUBLESHOOTING

**Issue:** "OpenAI API key not found"
```bash
# Solution: Add to .env
cp .env.example .env
echo "OPENAI_API_KEY=sk-..." >> .env
```

**Issue:** "Database locked"
```bash
# Solution: SQLite only allows one writer
# In production, use PostgreSQL
```

**Issue:** "Agent not responding"
```bash
# Solution: Check OpenAI API quota/rate limits
# Use smaller models for testing:
llm = ChatOpenAI(model="gpt-3.5-turbo")
```

---

## 💡 TIPS & TRICKS

**Tip 1: Run demo to understand flow**
```bash
python -m src.cli demo
# Shows complete example with all features
```

**Tip 2: Use quick-overview for fast results**
```bash
python -m src.cli quick-overview 1
# Shows 1-page summary without full analysis
```

**Tip 3: Check spending early in month**
```bash
python -m src.cli spending 1
# Helps catch overspending before it's too late
```

**Tip 4: Track all small expenses**
```bash
# Coffee: $5, Snack: $3, etc.
# They add up! Small spending reveals patterns
```

**Tip 5: Review investments quarterly**
```bash
python -m src.cli investments 1
# Market conditions change, review recommendations
```

---

## 📞 SUPPORT

- **Questions about agents?** → See ARCHITECTURE.md
- **How to extend?** → See "Customization" section above
- **Bug reports?** → Create GitHub issue
- **Feature requests?** → Check Roadmap in README.md

---

**Quick Start:** `python -m src.cli demo`

**Full Docs:** Check README.md

**Architecture:** Check ARCHITECTURE.md

**One-Page:** Check ONE_PAGE_SUMMARY.md
