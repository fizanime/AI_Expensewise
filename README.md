# 🚀 EXPENSEWISE - AI Personal Finance Tracker

A portfolio-ready personal finance assistant powered by **CrewAI** agents that helps users track expenses, detect overspending, and get personalized investment recommendations.

## ✨ What Makes This Special

✅ **AI-Driven** - Uses CrewAI agents for intelligent financial analysis
✅ **Jargon-Free** - All advice in simple, friendly language
✅ **Personalized** - Age, region, and ethics-based recommendations
✅ **Production-Ready** - Clean architecture, database, authentication ready
✅ **Portfolio-Quality** - Professional code structure and documentation

---

## 🎯 Key Features

| Feature | Description |
|---------|-------------|
| 👤 **User Management** | Secure login, profile management, preferences |
| 💰 **Income Tracking** | Record salary, bonus, other income sources |
| 📋 **Loan Management** | Track loans and EMI payments |
| 💳 **Credit Card Monitoring** | Monitor utilization and available credit |
| 🛒 **Expense Logging** | Categorize and track all expenses |
| 🚨 **Overspend Detection** | Real-time alerts when spending is too high |
| 📈 **Spending Analysis** | Identify patterns and trends in 90 days |
| 🤖 **AI Coach** | Friendly, personalized financial insights |
| 💡 **Investment Advice** | Region/age/ethics-specific recommendations |

---

## 🏗️ Architecture Overview

### Four AI Agents Collaborate:

```
┌──────────────────────────────────────────────────┐
│           USER INPUT & DASHBOARD                 │
└─────────────────┬────────────────────────────────┘
                  │
        ┌─────────┼─────────┐
        │         │         │
    ┌───▼───┐ ┌──▼───┐ ┌──▼───┐
    │Loans  │ │Income│ │Expense│  (Data Collection)
    │Credit │ │Cards │ │Logging │
    └───┬───┘ └──┬───┘ └──┬───┘
        │        │        │
        └────────┼────────┘
                 │
        ┌────────▼────────┐
        │  Finance Tools   │  (Calculations)
        │  (Python Layer)  │
        └────────┬────────┘
                 │
    ┌────────────┼────────────┐
    │            │            │            (CrewAI Agents)
    ▼            ▼            ▼
┌─────────┐ ┌──────────┐ ┌──────────┐
│Financial│ │Spending  │ │Investment│
│Analyst  │ │Detective │ │Advisor   │
└────┬────┘ └────┬─────┘ └────┬─────┘
     │           │            │
     └───────────┼────────────┘
                 │
                 ▼
          ┌─────────────┐
          │ Wellness    │  (Final Layer)
          │ Coach Agent │
          └──────┬──────┘
                 │
                 ▼
          ┌─────────────┐
          │   Output:   │  (Results)
          │ • Summary   │
          │ • Insights  │
          │ • Alerts    │
          │ • Advice    │
          └─────────────┘
```

---

## 📊 Agent Roles

### 1️⃣ **Financial Analyst Agent**
- **Calculates** net available income after loans/obligations
- **Analyzes** financial health
- **Output:** "You have $X available after $Y obligations"

### 2️⃣ **Spending Detective Agent**
- **Tracks** expenses by category
- **Detects** overspending vs. income percentage rules
- **Identifies** spending trends (increasing/decreasing)
- **Output:** Category-wise status (Normal/Warning/Critical)

### 3️⃣ **Investment Advisor Agent**
- **Recommends** investments based on:
  - Age group (18-35: growth, 35-55: balanced, 55+: conservative)
  - Region (US 401k, India EPF, UK ISA, etc.)
  - Ethical preference (sustainable, tech, mixed)
- **Output:** "Invest in Index Fund (10-15% return, medium risk)"

### 4️⃣ **Financial Wellness Coach Agent**
- **Synthesizes** all analysis into actionable steps
- **Provides** encouragement and specific actions
- **Uses** friendly, non-judgmental language
- **Output:** "💡 3 things to do this week to improve finances"

---

## 🚀 Quick Start

### 1. **Installation**

```bash
# Clone the repository
cd AI_Expensewise

# Install dependencies
pip install -r requirements.txt

# Setup environment
cp .env.example .env
# Edit .env and add your OpenAI API key
```

### 2. **Run Demo**

```bash
python -m src.cli demo
```

This will automatically:
- Register a sample user
- Add income ($5,700)
- Add loans ($900/month total)
- Add credit cards
- Log 5 sample expenses
- Show complete financial analysis with AI insights

### 3. **Use the CLI**

```bash
# Register new user
python -m src.cli register "John Doe" john@email.com 28 US sustainable

# Record income
python -m src.cli add-income 1 5000 500 200
# Salary: $5000, Bonus: $500, Other: $200

# Add a loan
python -m src.cli add-loan 1 student 50000 500 24
# Type: student, Principal: $50k, EMI: $500, Duration: 24 months

# Add credit card
python -m src.cli add-card 1 "Chase Sapphire" 10000 3500
# Limit: $10k, Current usage: $3.5k

# Log an expense
python -m src.cli add-expense 1 1200 rent "Monthly rent"

# View summary
python -m src.cli summary 1

# Get spending analysis
python -m src.cli spending 1

# Get AI insights
python -m src.cli insights 1

# Get investment recommendations
python -m src.cli investments 1

# Quick one-page overview
python -m src.cli quick-overview 1
```

---

## 💾 Data Models

### User
```python
{
  "id": 1,
  "name": "Alex Johnson",
  "email": "alex@example.com",
  "age": 28,
  "region": "US",
  "ethical_preference": "sustainable"
}
```

### Income (Monthly)
```python
{
  "monthly_salary": 5000,
  "bonus": 500,
  "other_income": 200,
  "month": "2025-12"
}
```

### Loan
```python
{
  "loan_type": "student",
  "principal": 50000,
  "emi": 500,
  "remaining_amount": 12000,
  "months_remaining": 24
}
```

### Expense
```python
{
  "amount": 1200,
  "category": "rent",
  "description": "Monthly rent",
  "date": "2025-12-29",
  "is_recurring": true
}
```

---

## 📈 Example Outputs

### Financial Summary
```
💰 FINANCIAL SUMMARY - December 2025

💰 Total Income: $5,700
📉 Loans EMI: $900
💳 Credit Usage: $1,000
✅ Available: $3,800

🛒 Total Spent: $2,000
💾 Savings: $1,800
📊 Savings Rate: 47.4%

Status: 🎉 EXCELLENT - You're saving nearly half your income!
```

### Spending Analysis with Alerts
```
Spending Analysis

Category Breakdown:
✅ Rent: $1,200 (31.6%) - NORMAL
✅ Food: $500 (13.2%) - NORMAL
⚠️  Hobbies: $200 (5.3%) - WARNING (trending up)
✅ Travel: $100 (2.6%) - NORMAL

🚨 ALERTS:
  ⚠️  Hobbies spending increased 20% from last month
```

### Investment Recommendations
```
💡 Investment Recommendations

For: 28-year-old, US resident, Sustainable investing

1. Index Funds
   Expected Return: 10-15% annually
   Risk: Medium
   Why: At your age, you can handle market ups and downs
   Amount: Invest $300/month

2. ESG Bonds
   Expected Return: 6-8% annually
   Risk: Low
   Why: Sustainable AND safe for emergency fund
   Amount: Invest $100/month

3. Green Energy Stocks
   Expected Return: 12-18% annually
   Risk: Medium-High
   Why: Aligns with your sustainable preference
   Amount: Invest $200/month
```

### Wellness Coach Insights
```
💡 Financial Wellness Insights

1. 🎉 Amazing! You're saving 47% of your income - way above average!

2. ⚠️  Hobbies spending is trending up. Last month: $150, This month: $200.
   Action: Set a weekly hobby budget of $40.

3. 💡 Your emergency fund should be $12,000 (3x expenses).
   Action: Start with $500/month to that savings account.

4. 💰 You have $1,800 left to invest.
   Action: Split 50% ESG funds, 30% index, 20% green bonds.

5. ✅ Your credit utilization is 68% - keep it under 30%.
   Action: Pay off $2,000 on your credit card this month.
```

---

## 🔧 Core Logic & Algorithms

### Overspending Detection
```
Recommended Category Percentages:
  Rent:      30% of income
  Food:      15%
  Travel:    10%
  Hobbies:   10%
  Utilities: 10%
  Healthcare:5%
  Other:     20%

Status Rules:
  Critical: If spending > recommended × 1.5 (e.g., 45% for rent)
  Warning:  If spending > recommended × 1.2 (e.g., 36% for rent)
  Normal:   If spending ≤ recommended × 1.2
```

### Investment Risk Mapping
```
Age 18-35   → Primary: Medium Risk
              Allocation: 60% growth, 40% stable

Age 35-55   → Primary: Medium Risk  
              Allocation: 50% growth, 50% stable

Age 55+     → Primary: Low Risk
              Allocation: 30% growth, 70% stable
```

### Spending Trend Analysis
```
Trend = Compare recent 3 expenses vs overall average
  If recent_avg > overall_avg × 1.1 → Increasing
  If recent_avg < overall_avg × 0.9 → Decreasing
  Else → Stable
```

---

## 📁 Project Structure

```
AI_Expensewise/
├── src/
│   ├── __init__.py
│   ├── agents/
│   │   ├── __init__.py
│   │   └── crew_agents.py          ← CrewAI agent definitions
│   │
│   ├── tools/
│   │   ├── __init__.py
│   │   └── finance_tools.py         ← All calculations & algorithms
│   │
│   ├── database/
│   │   ├── __init__.py
│   │   └── db.py                    ← SQLAlchemy models & session
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   └── schemas.py               ← Pydantic schemas
│   │
│   ├── expensewise_service.py        ← Main orchestrator
│   └── cli.py                        ← CLI interface (Typer + Rich)
│
├── tests/
│   └── test_demo.py                 ← Test cases
│
├── ARCHITECTURE.md                  ← System design (this file)
├── README.md                         ← User guide
├── requirements.txt                 ← Dependencies
├── .env.example                     ← Environment template
└── .gitignore
```

---

## 🔐 Security Features

- ✅ Environment variables for API keys (never in code)
- ✅ SQLAlchemy ORM (prevents SQL injection)
- ✅ Pydantic validation (input sanitization)
- ✅ Password hashing ready (bcrypt integration)
- ✅ User authentication framework

---

## 📚 Technology Stack

| Layer | Technology |
|-------|-----------|
| **LLM** | OpenAI GPT-4 Turbo |
| **AI Framework** | CrewAI 0.28.8 |
| **Language Model** | LangChain |
| **Backend** | Python 3.9+ |
| **Database** | SQLite (+ SQLAlchemy) |
| **CLI** | Typer + Rich |
| **Validation** | Pydantic |
| **HTTP** | FastAPI (ready for web) |

---

## 🎓 Learning Path

This project teaches:
1. **CrewAI** - Multi-agent orchestration
2. **LangChain** - LLM integration
3. **System Design** - Architecture patterns
4. **Finance Logic** - Real-world algorithms
5. **Database Design** - Schema & relationships
6. **CLI Development** - User-friendly interfaces
7. **Best Practices** - Clean code, testing, documentation

---

## 🚀 Deployment

### Local Development
```bash
python -m src.cli demo
```

### Web API (Ready for FastAPI)
```python
# Coming soon: FastAPI endpoints for web/mobile
# - POST /api/users/register
# - POST /api/expenses/add
# - GET /api/summary/{user_id}
# - GET /api/insights/{user_id}
```

### Docker (Ready)
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "-m", "src.cli"]
```

---

## 📊 Sample Statistics (From Demo)

```
User: Alex Johnson (28 years old, US, Sustainable)

Income:        $5,700/month
Obligations:   $900 (loans)
Available:     $4,800
Spent:         $2,050
Saved:         $2,750
Savings Rate:  57.3% ✅

Top Insight:    "Excellent saving rate! Consider investing $500/month"
Top Warning:    "Hobbies spending trending up 15% - set limits"
Top Investment: "Index Fund + ESG Bonds (balanced risk-return)"
```

---

## 🎁 Features Roadmap

- [ ] Mobile app (React Native)
- [ ] Web dashboard (React)
- [ ] Telegram bot integration
- [ ] SMS alerts
- [ ] Tax optimization
- [ ] Goal-based savings plans
- [ ] Multi-currency support
- [ ] Peer benchmarking
- [ ] Real-time notifications
- [ ] Invoice scanning (OCR)

---

## 🤝 Contributing

Contributions welcome! This is a learning project designed for:
- Portfolio building
- CrewAI mastery
- Finance app architecture
- LLM integration patterns

---

## 📞 Support & Questions

- **Architecture Questions?** → See [ARCHITECTURE.md](ARCHITECTURE.md)
- **How to use?** → See examples above
- **Run demo?** → `python -m src.cli demo`
- **Custom setup?** → Check `.env.example`

---

## 📄 License

MIT License - Feel free to use for portfolios & learning

---

## 🎓 What You'll Learn

Building this project teaches:
✅ Multi-agent AI systems (CrewAI)
✅ LLM integration & prompting
✅ Real-world financial algorithms
✅ Database design & ORM
✅ CLI & user experience
✅ System architecture
✅ Production-ready code patterns

---

## 🌟 Why This Project Stands Out

1. **Real Problem** - Actually helps people with finances
2. **Production-Ready** - Clean code, proper architecture
3. **Educational** - Learn cutting-edge AI patterns
4. **Extensible** - Ready for web, mobile, APIs
5. **Ethical** - Doesn't use finance jargon, respects user values
6. **Personalized** - Age, region, ethics all matter
7. **Portfolio-Quality** - Show employers this code with pride

---

**Built with ❤️ using CrewAI | Ready for Portfolio | Production-Grade Architecture**

Start with: `python -m src.cli demo`
