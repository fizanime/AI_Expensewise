# EXPENSEWISE: AI-Powered Personal Finance Tracker
## System Architecture & Design Document

---

## 🎯 SYSTEM OVERVIEW

**Expensewise** is a CrewAI-powered personal finance assistant that helps users track expenses, detect overspending, and receive age/region-specific investment advice through AI agents.

### Core Problem Solved
- Users don't know if they're overspending
- Income after loans/credit obligations unclear
- No personalized investment guidance
- Finance language too complex for beginners

---

## 🤖 AGENT ARCHITECTURE

### 1. **Financial Analyst Agent**
```
Role: Calculate net available income
Goal: Provide clear financial health overview
Tools Used:
  - Income calculation (salary + bonus + other)
  - Loan/EMI analysis
  - Credit card obligation tracking
Output: "You have $X available after $Y in loans and $Z in credit payments"
```

### 2. **Spending Detective Agent**
```
Role: Track and analyze expenses
Goal: Detect overspending patterns
Tools Used:
  - Expense categorization
  - Overspending detection (% of income rules)
  - Trend analysis
  - Category-wise alerts
Output: "Rent is 25% (normal), Food is 18% (normal), Hobbies 12% (normal)"
```

### 3. **Investment Advisor Agent**
```
Role: Recommend investments
Goal: Personalized recommendations
Input Factors:
  - Age (18-35: growth, 35-55: balanced, 55+: conservative)
  - Region (US/India/UK: different products)
  - Ethical preference (sustainable/tech/mixed)
  - Available savings
Output: "For your age, consider Index Funds (growth) + Bonds (stability)"
```

### 4. **Financial Wellness Coach Agent**
```
Role: Provide actionable insights
Goal: Non-judgmental, friendly recommendations
Output: "💡 You're saving 15% - amazing! Here are 3 ways to save more..."
```

---

## 📊 DATA FLOW

```
User Input
    ↓
┌─────────────────────────────────┐
│  Data Collection Layer          │
│  • Income (salary, bonus)       │
│  • Loans (EMI)                  │
│  • Credit cards (usage)         │
│  • Expenses (category, amount)  │
└────────────┬────────────────────┘
             ↓
┌─────────────────────────────────┐
│  Finance Tools (Python)         │
│  • Income Calculator            │
│  • Overspend Detector           │
│  • Trend Analyzer               │
│  • Insight Generator            │
└────────────┬────────────────────┘
             ↓
┌─────────────────────────────────┐
│  CrewAI Agents (LLM)           │
│  • Financial Analyst            │
│  • Spending Detective           │
│  • Investment Advisor           │
│  • Wellness Coach               │
└────────────┬────────────────────┘
             ↓
┌─────────────────────────────────┐
│  Output Generation              │
│  • Summary reports              │
│  • Actionable insights          │
│  • Investment recommendations   │
│  • Alerts & warnings            │
└─────────────────────────────────┘
```

---

## 💾 DATABASE SCHEMA

```
USERS
├── id (PK)
├── name, email
├── age, region
├── ethical_preference

INCOMES
├── id (PK)
├── user_id (FK)
├── monthly_salary, bonus, other
└── month (YYYY-MM)

LOANS
├── id (PK)
├── user_id (FK)
├── loan_type, principal
├── emi, remaining_amount
└── start_date, end_date

CREDIT_CARDS
├── id (PK)
├── user_id (FK)
├── card_name, limit
├── current_usage, due_date

EXPENSES
├── id (PK)
├── user_id (FK)
├── amount, category
├── description, date
└── is_recurring
```

---

## 🔧 CORE LOGIC ALGORITHMS

### Income Calculation
```python
Net Available = Total Income - Loan EMIs - Credit Obligations
Example: $5000 - $500 (loans) - $300 (credit) = $4200
```

### Overspending Detection
```python
Recommended Categories:
  Rent: 30% of income
  Food: 15%
  Travel: 10%
  Hobbies: 10%
  
Status = "Critical" if actual > recommended × 1.5
Status = "Warning" if actual > recommended × 1.2
Status = "Normal" if actual <= recommended × 1.2
```

### Investment Risk Mapping
```python
Age 18-35 → Medium Risk (can recover from downturns)
Age 35-55 → Medium/Low Risk (balance growth + stability)
Age 55+  → Low Risk (preserve capital)
```

### Spending Trend Analysis
```python
If recent_3_avg > overall_avg → Increasing
If recent_3_avg < overall_avg → Decreasing
Else → Stable
```

---

## 📦 PROJECT STRUCTURE

```
AI_Expensewise/
├── src/
│   ├── agents/
│   │   └── crew_agents.py         (Agent definitions)
│   ├── tools/
│   │   └── finance_tools.py        (Calculation & analysis)
│   ├── database/
│   │   └── db.py                   (SQLAlchemy ORM)
│   ├── models/
│   │   └── schemas.py              (Pydantic schemas)
│   ├── expensewise_service.py       (Main orchestrator)
│   └── cli.py                       (CLI interface)
├── tests/
│   └── test_demo.py
├── requirements.txt
├── .env.example
└── README.md
```

---

## 🚀 QUICK START

### Installation
```bash
# 1. Clone & setup
cd AI_Expensewise
pip install -r requirements.txt

# 2. Configure
cp .env.example .env
# Edit .env with your OpenAI API key

# 3. Run demo
python -m src.cli demo
```

### Basic Commands
```bash
# Register user
python -m src.cli register "John Doe" john@email.com 28 US sustainable

# Add income
python -m src.cli add-income 1 5000 500 200

# Add expense
python -m src.cli add-expense 1 1200 rent "Monthly rent"

# View summary
python -m src.cli summary 1

# Get insights
python -m src.cli insights 1
```

---

## 🎓 KEY FEATURES

| Feature | How It Works |
|---------|-------------|
| **Income Tracking** | Records salary, bonus, other income by month |
| **Loan Management** | Tracks EMI payments across multiple loans |
| **Credit Card Monitoring** | Shows utilization % and available credit |
| **Expense Logging** | Categorizes expenses automatically |
| **Overspend Detection** | Alerts when category spending > recommended % |
| **Spending Trends** | Shows if spending increasing/decreasing |
| **AI Insights** | LLM generates friendly, actionable advice |
| **Investment Advice** | Age/region/ethics-based recommendations |

---

## 🔐 SECURITY & BEST PRACTICES

- ✅ Password hashing (bcrypt in production)
- ✅ SQLAlchemy ORM (SQL injection prevention)
- ✅ Environment variables for secrets
- ✅ Input validation with Pydantic
- ✅ No jargon in user outputs
- ✅ Age-appropriate recommendations

---

## 📈 EXPECTED OUTPUTS

### Financial Summary (Monthly)
```
Income: $5,700
Obligations: $800 (loans + credit)
Available: $4,900
Spent: $2,000
Saved: $2,900
Savings Rate: 59% ✅
```

### Spending Alerts
```
🚨 CRITICAL: Rent is 25% (normal but watch)
⚠️ WARNING: Food is 18% (normal)
✅ NORMAL: Travel 8% (good!)
```

### Investment Recommendation
```
Investment: Balanced Index Fund
Return: 10-15% annually
Why: For your age (28), you can handle market swings
Risk: Medium
Amount: Invest 20% of savings ($580/month)
```

### Wellness Coach Insight
```
💡 You're doing great saving 59% of income!
Here's what to do this week:
1. Set aside $100 for emergency fund
2. Consider investing $200 in index fund
3. Try one "no-spend" day
```

---

## 🎯 TECHNICAL SPECIFICATIONS

**Language:** Python 3.9+
**LLM:** OpenAI GPT-4 Turbo
**Framework:** CrewAI 0.28.8
**Database:** SQLite (easily switchable)
**CLI:** Typer + Rich
**ORM:** SQLAlchemy 2.0

---

## 📝 DESIGN PRINCIPLES

1. **Simplicity First** - No finance jargon for users
2. **Actionable** - Every recommendation has 1 specific action
3. **Personalized** - Age, region, ethics all matter
4. **Transparent** - Show calculations, not black boxes
5. **Encouraging** - Celebrate wins, don't shame
6. **Ethical** - Respect user preferences on investments

---

## 🔄 AGENT COLLABORATION FLOW

```
User provides data
    ↓
Financial Analyst calculates available income
    ↓
Spending Detective analyzes patterns
    ↓
Investment Advisor prepares recommendations
    ↓
Wellness Coach synthesizes into actionable plan
    ↓
Output: One cohesive financial roadmap
```

---

## 🎁 BONUS FEATURES (Future)

- [ ] Mobile app (React Native)
- [ ] Recurring expense automation
- [ ] Goal-based savings plans
- [ ] Multi-currency support
- [ ] API for third-party apps
- [ ] Real-time SMS alerts
- [ ] Tax optimization suggestions
- [ ] Peer benchmarking

---

## 📞 SUPPORT

For questions or contributions:
- Create an issue on GitHub
- Email: support@expensewise.ai
- Check README.md for detailed CLI commands

---

**Built with ❤️ using CrewAI | Portfolio-Ready | Production-Grade**
