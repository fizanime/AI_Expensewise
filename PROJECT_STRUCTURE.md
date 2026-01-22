# EXPENSEWISE - PROJECT STRUCTURE

```
AI_Expensewise/
│
├── 📋 DOCUMENTATION FILES (START HERE)
│   ├── README.md                      ← Full user guide & getting started
│   ├── ARCHITECTURE.md                ← System design & agent architecture  
│   ├── ONE_PAGE_SUMMARY.md            ← Executive summary (one page!)
│   ├── QUICK_REFERENCE.md             ← CLI commands & customization
│   ├── SYSTEM_FLOW_DIAGRAMS.md        ← 10 visual flow diagrams
│   └── COMPLETION_SUMMARY.md          ← Project completion guide
│
├── 🔧 CONFIGURATION FILES
│   ├── .env.example                   ← Environment template (copy to .env)
│   ├── .gitignore                     ← Git ignore patterns
│   └── requirements.txt               ← Python dependencies
│
├── 🚀 ENTRY POINTS
│   └── main.py                        ← Interactive menu system
│
├── 📦 SOURCE CODE
│   └── src/
│       ├── __init__.py
│       │
│       ├── 🤖 agents/
│       │   ├── __init__.py
│       │   └── crew_agents.py         ← 4 CrewAI agents (110 lines)
│       │
│       ├── 🔧 tools/
│       │   ├── __init__.py
│       │   └── finance_tools.py       ← All calculations (180 lines)
│       │       ├── FinanceTools
│       │       │   ├── calculate_available_income()
│       │       │   ├── detect_overspending()
│       │       │   └── analyze_spending_trends()
│       │       ├── InvestmentTools
│       │       │   └── recommend_investments()
│       │       └── InsightGenerator
│       │           └── generate_insights()
│       │
│       ├── 💾 database/
│       │   ├── __init__.py
│       │   └── db.py                  ← SQLAlchemy models (110 lines)
│       │       ├── UserDB
│       │       ├── IncomeDB
│       │       ├── LoanDB
│       │       ├── CreditCardDB
│       │       └── ExpenseDB
│       │
│       ├── 📊 models/
│       │   ├── __init__.py
│       │   └── schemas.py             ← Pydantic schemas (80 lines)
│       │       ├── User
│       │       ├── Income
│       │       ├── Loan
│       │       ├── CreditCard
│       │       ├── Expense
│       │       ├── FinancialSummary
│       │       ├── SpendingPattern
│       │       └── InvestmentRecommendation
│       │
│       ├── 🎯 expensewise_service.py   ← Main orchestrator (280 lines)
│       │   ├── register_user()
│       │   ├── add_income()
│       │   ├── add_loan()
│       │   ├── add_credit_card()
│       │   ├── add_expense()
│       │   ├── get_financial_summary()
│       │   ├── analyze_spending()
│       │   ├── get_spending_patterns()
│       │   ├── get_insights()
│       │   ├── get_investment_recommendations()
│       │   ├── generate_ai_report()
│       │   └── get_quick_summary()
│       │
│       └── 💻 cli.py                  ← CLI Interface (420 lines)
│           ├── @register
│           ├── @profile
│           ├── @add_income
│           ├── @income
│           ├── @add_loan
│           ├── @loans
│           ├── @add_card
│           ├── @cards
│           ├── @add_expense
│           ├── @expenses
│           ├── @summary
│           ├── @spending
│           ├── @insights
│           ├── @investments
│           ├── @quick_overview
│           └── @demo
│
├── 🧪 TESTS
│   └── tests/
│       └── test_demo.py               ← 7 test cases (120 lines)
│           ├── test_user_registration()
│           ├── test_income_tracking()
│           ├── test_expense_logging()
│           ├── test_overspending_detection()
│           ├── test_investment_recommendations()
│           ├── test_financial_summary()
│           └── test_insights_generation()
│
└── 📁 GENERATED FILES (CREATED AT RUNTIME)
    └── expensewise.db                 ← SQLite database (created on first run)
```

---

## 🎯 FILE PURPOSES

### Core Functionality Files

#### [src/agents/crew_agents.py](src/agents/crew_agents.py)
**Purpose:** Define 4 specialized CrewAI agents
**Key Classes:**
- `ExpenseWiseAgents` - Main agent orchestrator
- Creates 4 agents:
  1. Financial Analyst Agent
  2. Spending Detective Agent
  3. Investment Advisor Agent
  4. Financial Wellness Coach Agent

**Methods:**
- `create_financial_analyst_agent()` - Income analyzer
- `create_spending_detective_agent()` - Expense tracker
- `create_investment_advisor_agent()` - Investment recommender
- `create_wellness_coach_agent()` - Insight generator
- `run_analysis()` - Orchestrate all agents

---

#### [src/tools/finance_tools.py](src/tools/finance_tools.py)
**Purpose:** All financial calculations and algorithms
**Key Classes:**
- `FinanceTools` - Income, expense, trend calculations
- `InvestmentTools` - Age/region/ethics-based recommendations
- `InsightGenerator` - Friendly, jargon-free insights

**Methods:**
- `calculate_available_income()` - Net income after obligations
- `detect_overspending()` - Compare to recommended percentages
- `analyze_spending_trends()` - 90-day pattern analysis
- `recommend_investments()` - Personalized recommendations
- `generate_insights()` - User-friendly messages

---

#### [src/expensewise_service.py](src/expensewise_service.py)
**Purpose:** Main orchestrator service
**Key Class:**
- `ExpensewiseService` - Coordinates all operations

**Methods:**
- User Management: `register_user()`, `get_user()`
- Income: `add_income()`, `get_income()`
- Loans: `add_loan()`, `get_loans()`
- Credit: `add_credit_card()`, `get_credit_cards()`
- Expenses: `add_expense()`, `get_expenses()`
- Analysis: `get_financial_summary()`, `analyze_spending()`, `get_insights()`
- AI: `generate_ai_report()`
- Summary: `get_quick_summary()`

---

#### [src/cli.py](src/cli.py)
**Purpose:** User-friendly CLI interface
**Framework:** Typer + Rich (beautiful formatting)

**Commands:**
```bash
register    # Register new user
profile     # View user profile
add_income  # Record income
income      # View current income
add_loan    # Add a loan
loans       # View all loans
add_card    # Add credit card
cards       # View all cards
add_expense # Log an expense
expenses    # View expenses
summary     # Get financial summary
spending    # Analyze spending with alerts
insights    # Get AI insights
investments # Get investment recommendations
quick_overview  # One-page overview
demo        # Run complete demo
```

---

#### [src/database/db.py](src/database/db.py)
**Purpose:** SQLAlchemy ORM models
**Models:**
- `UserDB` - User profiles
- `IncomeDB` - Income records
- `LoanDB` - Loan records
- `CreditCardDB` - Credit card records
- `ExpenseDB` - Expense records

**Features:**
- Relationships between tables
- SQLite by default (swap to PostgreSQL)
- Session management

---

#### [src/models/schemas.py](src/models/schemas.py)
**Purpose:** Pydantic data validation schemas
**Schemas:**
- User, Income, Loan, CreditCard, Expense
- Financial, Analysis, Recommendation models
- Input validation
- Type safety

---

### Testing Files

#### [tests/test_demo.py](tests/test_demo.py)
**Purpose:** Comprehensive test suite
**Test Cases:** 7 tests covering all major functions
**Run:** `python tests/test_demo.py`

---

### Documentation Files

| File | Size | Purpose |
|------|------|---------|
| [README.md](README.md) | ~4,000 words | Full user guide |
| [ARCHITECTURE.md](ARCHITECTURE.md) | ~3,000 words | System design & agents |
| [ONE_PAGE_SUMMARY.md](ONE_PAGE_SUMMARY.md) | ~2,000 words | Executive overview |
| [QUICK_REFERENCE.md](QUICK_REFERENCE.md) | ~2,500 words | Commands & customization |
| [SYSTEM_FLOW_DIAGRAMS.md](SYSTEM_FLOW_DIAGRAMS.md) | ~2,500 words | 10 visual flows |
| [COMPLETION_SUMMARY.md](COMPLETION_SUMMARY.md) | ~3,000 words | Project guide |

---

## 📊 CODE STATISTICS

| Metric | Value |
|--------|-------|
| Total Python Files | 8 |
| Total Lines of Code | ~1,480 |
| Documentation Files | 6 |
| Total Words in Docs | 10,000+ |
| CrewAI Agents | 4 |
| Database Models | 5 |
| Pydantic Schemas | 11 |
| CLI Commands | 15+ |
| Test Cases | 7 |
| Functions/Methods | 50+ |

---

## 🚀 QUICK START

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Setup environment
cp .env.example .env
# Add: OPENAI_API_KEY=sk-...

# 3. Run demo
python -m src.cli demo

# 4. Run tests
python tests/test_demo.py

# 5. Use interactive menu
python main.py

# 6. Explore CLI
python -m src.cli --help
```

---

## 🔄 DATA FLOW

```
User Input (CLI)
    ↓
ExpensewiseService
    ├─> Database (SQLAlchemy)
    ├─> Finance Tools (Python)
    └─> CrewAI Agents (LLM)
        ↓
Output Report
    ├─> Financial Summary
    ├─> Spending Alerts
    ├─> AI Insights
    └─> Investment Recommendations
```

---

## 📂 ADDING NEW FEATURES

### Add New Expense Category
Edit `src/tools/finance_tools.py`:
```python
recommended_categories = {
    "your_category": 0.10,  # 10% of income
}
```

### Add New Agent
Edit `src/agents/crew_agents.py`:
```python
def create_new_agent(self):
    return Agent(
        role="Your Agent",
        goal="Your goal",
        backstory="Your story",
        llm=llm
    )
```

### Add New CLI Command
Edit `src/cli.py`:
```python
@app.command()
def your_command(param1: str):
    """Your command description"""
    # Your implementation
```

---

## 🔐 SECURITY

- ✅ API keys in .env (never in code)
- ✅ SQLAlchemy ORM (SQL injection prevention)
- ✅ Pydantic validation (input sanitization)
- ✅ Environment-based configuration
- ✅ Database session management

---

## 📈 SCALABILITY

**Current:** SQLite (in-memory + file storage)
**Next:** PostgreSQL (see `DATABASE_URL` in .env)
**Web:** FastAPI endpoints (template ready)
**Mobile:** React Native (API ready)
**Cloud:** AWS/Azure compatible

---

## 🎓 LEARNING PATH

1. Start with `README.md` - Understand the project
2. Run `python -m src.cli demo` - See it in action
3. Read `ARCHITECTURE.md` - Learn the design
4. Explore `src/expensewise_service.py` - Main orchestrator
5. Study `src/agents/crew_agents.py` - Agent patterns
6. Check `src/tools/finance_tools.py` - Algorithms
7. Review test cases - Edge cases
8. Read documentation - System flows

---

## 🎯 KEY FEATURES BY FILE

| Feature | File |
|---------|------|
| User registration | `expensewise_service.py` |
| Income tracking | `tools/finance_tools.py` |
| Overspending detection | `tools/finance_tools.py` |
| AI agents | `agents/crew_agents.py` |
| Insights | `tools/finance_tools.py` |
| Investments | `tools/finance_tools.py` |
| Database | `database/db.py` |
| CLI | `cli.py` |

---

## 📞 WHICH FILE FOR WHAT

| I want to... | Edit this file |
|-------------|----------------|
| Add an agent | `src/agents/crew_agents.py` |
| Add a calculation | `src/tools/finance_tools.py` |
| Add a command | `src/cli.py` |
| Add a model | `src/models/schemas.py` |
| Change database | `src/database/db.py` |
| Fix a service method | `src/expensewise_service.py` |
| Understand architecture | `ARCHITECTURE.md` |
| Learn commands | `QUICK_REFERENCE.md` |
| See flows | `SYSTEM_FLOW_DIAGRAMS.md` |

---

**Total Project:** 20+ Files | 1,480 lines of code | 10,000+ words of docs | Production-ready

**Start exploring:** Navigate to any file in the `src/` directory!
