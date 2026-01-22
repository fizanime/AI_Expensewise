# EXPENSEWISE SYSTEM FLOW DIAGRAMS

## 1. HIGH-LEVEL ARCHITECTURE

```
┌─────────────────────────────────────────────────────────────────┐
│                      EXPENSEWISE SYSTEM                         │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│                    User Interface Layer                         │
├─────────────────────────────────────────────────────────────────┤
│                          CLI (Typer)                            │
│  • Register • Add Income • Add Expense • View Summary           │
│  • Analyze Spending • Get Insights • Get Investments            │
└────────────────────┬────────────────────────────────────────────┘
                     │
┌────────────────────┴────────────────────────────────────────────┐
│               ExpensewiseService (Orchestrator)                 │
├─────────────────────────────────────────────────────────────────┤
│  Coordinates between:                                           │
│  • Database (SQLAlchemy) - Data persistence                     │
│  • Finance Tools (Python) - Calculations                        │
│  • CrewAI Agents (LLM) - AI Analysis                            │
└────────────────────┬────────────────────────────────────────────┘
                     │
        ┌────────────┼────────────┐
        │            │            │
        ▼            ▼            ▼
    ┌───────┐   ┌──────────┐  ┌──────────────┐
    │  DB   │   │Finance   │  │ CrewAI       │
    │(SQLite)   │Tools     │  │Agents        │
    └───────┘   └──────────┘  └──────────────┘
```

---

## 2. DATA FLOW (User Registration to Insights)

```
START: User Registration
  ↓
  ├─> User Details (name, email, age, region, ethics)
  │    ↓
  │   Database: Create USER record
  │    ↓
SUCCESS: "User registered with ID 1"

  ↓
STEP 2: Income Recording
  ├─> Input: Salary $5000, Bonus $500
  │    ↓
  │   Database: Create INCOME record
  │    ↓
SUCCESS: "Income recorded for December 2025"

  ↓
STEP 3: Add Loans
  ├─> Input: Student loan EMI $500/month
  │    ↓
  │   Database: Create LOAN record
  │    ↓
SUCCESS: "Loan added, monthly payment: $500"

  ↓
STEP 4: Add Credit Card
  ├─> Input: Chase, Limit $10k, Usage $3.5k
  │    ↓
  │   Database: Create CREDIT_CARD record
  │    ↓
SUCCESS: "Card added, utilization: 35%"

  ↓
STEP 5: Log Expenses (Multiple)
  ├─> Input: Rent $1200, Food $400, Travel $150, etc.
  │    ↓
  │   Database: Create EXPENSE records (multiple)
  │    ↓
SUCCESS: "5 expenses logged"

  ↓
STEP 6: Request Financial Summary
  ├─> ExpensewiseService.get_financial_summary(user_id=1)
  │    ├─> Query: Get all INCOME records
  │    ├─> Query: Get all LOAN records → Calculate total EMI
  │    ├─> Query: Get all CREDIT_CARD records → Calculate total usage
  │    ├─> Query: Get all EXPENSE records → Calculate total spent
  │    ├─> Calculate: Available = Income - EMI - Credit
  │    └─> Calculate: Savings = Available - Spent
  │         ↓
  │    Return: {total_income: 5500, net_available: 4300, ...}
  │
SUCCESS: Summary displayed

  ↓
STEP 7: Request Spending Analysis
  ├─> ExpensewiseService.analyze_spending(user_id=1)
  │    ├─> Get all expenses → Group by category
  │    ├─> FinanceTools.detect_overspending()
  │    │    └─> Compare each category to recommended %
  │    │        • Rent: 1200 of 4300 = 28% (recommended 30%) ✅
  │    │        • Food: 400 of 4300 = 9% (recommended 15%) ✅
  │    └─> Generate alerts for exceeded categories
  │
SUCCESS: Analysis displayed with status indicators

  ↓
STEP 8: Request AI Insights
  ├─> ExpensewiseService.get_insights(user_id=1)
  │    ├─> Get financial_summary
  │    ├─> Get spending_patterns
  │    ├─> InsightGenerator.generate_insights()
  │    │    └─> Create friendly messages
  │    │        • Savings insight
  │    │        • Category insights  
  │    │        • Debt insight
  │    └─> Return list of insights
  │
SUCCESS: Insights displayed (non-technical language)

  ↓
STEP 9: Request Investment Recommendations
  ├─> ExpensewiseService.get_investment_recommendations(user_id=1)
  │    ├─> Get user (age, region, ethics)
  │    ├─> Get financial summary (available_savings)
  │    ├─> InvestmentTools.recommend_investments()
  │    │    ├─> Determine age category (Young: 18-35)
  │    │    ├─> Select risk level (Medium)
  │    │    ├─> Get region-specific products (US: 401k, Index, Real Estate)
  │    │    ├─> Filter by ethics (Sustainable: ESG, Green Bonds)
  │    │    └─> Allocate percentages to each recommendation
  │    └─> Return: [{type: "Index Fund", return: "10-15%", ...}, ...]
  │
SUCCESS: Recommendations displayed

  ↓
END: User has complete financial picture
```

---

## 3. CrewAI AGENT COLLABORATION

```
                         USER DATA INPUT
              (Income, Loans, Credit, Expenses)
                            │
                            ▼
        ┌───────────────────────────────────────────┐
        │   AGENT 1: FINANCIAL ANALYST              │
        ├───────────────────────────────────────────┤
        │ Role: Calculate net available income      │
        │ Input:  Salary $5000, EMI $500, CC $300   │
        │ Process: Net = 5000 - 500 - 300 = 4200    │
        │ Output: "Available income: $4,200"        │
        └───────────────────┬───────────────────────┘
                            │
                            ▼
        ┌───────────────────────────────────────────┐
        │   AGENT 2: SPENDING DETECTIVE             │
        ├───────────────────────────────────────────┤
        │ Role: Detect overspending patterns        │
        │ Input:  Expenses: Rent $1200, Food $400   │
        │ Process: Compare to recommended %:        │
        │   • Rent: 1200/4200 = 28.6% vs 30% ✅     │
        │   • Food: 400/4200 = 9.5% vs 15% ✅       │
        │ Output: "Spending is normal"              │
        │         "Hobbies trending up 15%"         │
        └───────────────────┬───────────────────────┘
                            │
                            ▼
        ┌───────────────────────────────────────────┐
        │   AGENT 3: INVESTMENT ADVISOR             │
        ├───────────────────────────────────────────┤
        │ Role: Recommend investments               │
        │ Input:  Age 28, Region US, Ethics Sust.   │
        │         Savings $2000                     │
        │ Process:                                  │
        │   Age 28 → Young → Medium risk            │
        │   Region US → 401k, Index, Real Estate    │
        │   Ethics Sustainable → ESG, Green Bonds   │
        │   Available $2000 → 50% Index, 50% ESG    │
        │ Output: "Index Fund (10-15%, $1000)"      │
        │         "ESG Bonds (6-8%, $1000)"         │
        └───────────────────┬───────────────────────┘
                            │
                            ▼
        ┌───────────────────────────────────────────┐
        │   AGENT 4: WELLNESS COACH                 │
        ├───────────────────────────────────────────┤
        │ Role: Synthesize into actionable plan     │
        │ Input: All above analysis + insights      │
        │ Process:                                  │
        │   1. Celebrate: "Amazing! Save 47%!"     │
        │   2. Alert: "Hobbies trending up"        │
        │   3. Action: "Set $40/week hobby budget" │
        │   4. Plan: "Invest $1000/month"          │
        │   5. Check: "Review in 30 days"          │
        │ Output:                                   │
        │   💡 5 specific, actionable steps         │
        └───────────────────┬───────────────────────┘
                            │
                            ▼
                    FINAL REPORT
                (Complete Financial Roadmap)
```

---

## 4. OVERSPENDING DETECTION LOGIC

```
CATEGORY: HOBBIES
SPENT THIS MONTH: $200

Step 1: Get Available Income
└─> Available = $4,200

Step 2: Calculate Percentage
└─> Percentage = 200 / 4200 = 4.76%

Step 3: Get Recommended Percentage
└─> Recommended = 10% (from system)

Step 4: Compare
└─> 4.76% < 10% ✅ NORMAL
    ├─ If Spent > 10% × 1.2 (12%) → ⚠️ WARNING
    ├─ If Spent > 10% × 1.5 (15%) → 🚨 CRITICAL

Decision Tree:
    Does spent > recommended × 1.5? 
    ├─ YES → 🚨 CRITICAL (User spends 50% more than recommended)
    ├─ NO → Does spent > recommended × 1.2?
    │   ├─ YES → ⚠️ WARNING (User spends 20% more than recommended)
    │   └─ NO → ✅ NORMAL (User spending is healthy)
```

---

## 5. INVESTMENT RECOMMENDATION LOGIC

```
USER INPUT:
  Age: 28
  Region: US
  Ethical Preference: Sustainable
  Available Savings: $2000

DECISION TREE:

├─ Step 1: Determine Age Category
│  └─ Age 28 → Young (18-35) → Default: Medium Risk
│
├─ Step 2: Determine Risk Allocation
│  └─ Young → 60% Growth, 40% Stability
│
├─ Step 3: Get Region Products
│  └─ US → [401k, Index Funds, Real Estate, Bonds]
│
├─ Step 4: Get Ethical Products
│  └─ Sustainable → [Green Bonds, ESG Funds, Renewable Energy]
│
├─ Step 5: Filter & Match
│  ├─ Index Fund (10-15%) ✅ Growth + Region match
│  ├─ ESG Bonds (6-8%) ✅ Stability + Ethics match
│  └─ Renewable Energy Stocks (12-18%) ✅ Growth + Ethics match
│
└─ Step 6: Allocate
   ├─ Index Fund: 50% → $1000 investment
   ├─ ESG Bonds: 30% → $600 investment
   └─ Renewable: 20% → $400 investment

FINAL RECOMMENDATION:
┌─────────────────────────────────────────────┐
│ 1. Index Fund - $1000                       │
│    Return: 10-15% | Risk: Medium            │
│    Why: Growth at your age, broad exposure  │
│                                             │
│ 2. ESG Bonds - $600                         │
│    Return: 6-8% | Risk: Low                 │
│    Why: Safe + Sustainable preference       │
│                                             │
│ 3. Renewable Energy - $400                  │
│    Return: 12-18% | Risk: Medium-High       │
│    Why: Your ethics + growth potential      │
└─────────────────────────────────────────────┘
```

---

## 6. DATABASE SCHEMA RELATIONSHIPS

```
USER
├─ has many INCOMES
│  └─ monthly_salary, bonus, other_income
│
├─ has many LOANS
│  └─ loan_type, emi, remaining_amount
│
├─ has many CREDIT_CARDS
│  └─ card_name, limit, current_usage
│
└─ has many EXPENSES
   └─ amount, category, date

Example for User ID=1:
┌─ INCOMES
│  └─ [Dec 2025: $5000 salary + $500 bonus]
│
├─ LOANS  
│  ├─ [Student: $500 EMI]
│  └─ [Auto: $400 EMI]
│
├─ CREDIT_CARDS
│  ├─ [Chase: $10000 limit, $3500 usage]
│  └─ [AmEx: $15000 limit, $6000 usage]
│
└─ EXPENSES
   ├─ [Dec 1: $1200 Rent]
   ├─ [Dec 2: $400 Food]
   ├─ [Dec 5: $150 Travel]
   └─ [Dec 10: $200 Hobbies]
```

---

## 7. CLI COMMAND FLOW

```
USER RUNS: python -m src.cli summary 1

├─ 1. Typer parses command
│  └─ Command: summary, Args: user_id=1
│
├─ 2. Route to handler function
│  └─ def summary(user_id: int)
│
├─ 3. Call service method
│  └─ ExpensewiseService.get_financial_summary(1)
│
├─ 4. Service queries database
│  ├─> SELECT * FROM incomes WHERE user_id=1
│  ├─> SELECT * FROM loans WHERE user_id=1
│  ├─> SELECT * FROM credit_cards WHERE user_id=1
│  └─> SELECT * FROM expenses WHERE user_id=1
│
├─ 5. Service calculates
│  ├─> total_income = salary + bonus + other
│  ├─> total_emi = sum of all loan EMIs
│  ├─> total_credit = sum of credit usage
│  ├─> net_available = income - emi - credit
│  ├─> total_expenses = sum of all expenses
│  └─> savings = net_available - expenses
│
├─ 6. Format response
│  └─ {total_income, net_available, ..., month}
│
├─ 7. Present to user (Rich formatting)
│  └─ Beautiful panel with formatted data
│
└─ END: User sees formatted financial summary
```

---

## 8. INSIGHT GENERATION PROCESS

```
Input: Financial Summary + Spending Patterns

┌─────────────────────────────────────────────┐
│ Savings Rate Analysis                       │
├─────────────────────────────────────────────┤
│ savings_percentage = 47%                    │
│                                             │
│ if > 20%: "🎉 Excellent! You save 47%"    │
│ if > 10%: "✅ Good savings rate"            │
│ if > 0%:  "💡 You're saving a little"      │
│ else:     "⚠️ You're not saving"            │
│                                             │
│ SELECTED: "🎉 Excellent! You save 47%"    │
└─────────────────────────────────────────────┘

┌─────────────────────────────────────────────┐
│ Category Analysis                           │
├─────────────────────────────────────────────┤
│ For each spending pattern:                  │
│                                             │
│ Hobbies: 4% (normal)                       │
│ └─ status = "normal" → No insight          │
│                                             │
│ Rent: 29% (normal)                         │
│ └─ status = "normal" → No insight          │
│                                             │
│ Food: 10% (normal)                         │
│ └─ status = "normal" → No insight          │
│                                             │
│ (All normal, so no category alerts)        │
└─────────────────────────────────────────────┘

┌─────────────────────────────────────────────┐
│ Debt Analysis                               │
├─────────────────────────────────────────────┤
│ obligations = 500 + 400 + 300 = $1200      │
│ obligation_pct = 1200 / 5500 = 21.8%       │
│                                             │
│ if > 40%: "⚠️ Debt is high"                 │
│ if > 20%: "✅ Your debt is manageable"      │
│                                             │
│ SELECTED: "✅ Your debt is manageable"     │
└─────────────────────────────────────────────┘

FINAL INSIGHTS LIST:
1. 🎉 Excellent! You save 47%
2. ✅ Your debt is manageable
3. (More insights if categories have issues)
```

---

## 9. REQUEST-RESPONSE CYCLE

```
USER REQUEST:
  python -m src.cli insights 1

┌──────────────────────┐
│  1. CLI receives      │
│     user_id = 1      │
└────────────┬─────────┘
             │
┌────────────▼────────────────────┐
│  2. Service called               │
│     get_insights(user_id=1)      │
└────────────┬────────────────────┘
             │
┌────────────▼──────────────────────────┐
│  3. Get financial data                │
│     • Financial summary (calculations) │
│     • Spending patterns (trends)       │
└────────────┬───────────────────────────┘
             │
┌────────────▼──────────────────────────┐
│  4. Generate insights                 │
│     • Savings insight                  │
│     • Category insights                │
│     • Debt insight                     │
└────────────┬───────────────────────────┘
             │
┌────────────▼──────────────────────────┐
│  5. Return list of insights           │
│     [                                  │
│       "🎉 Excellent! You save 47%",   │
│       "✅ Your debt is manageable",    │
│       ...                              │
│     ]                                  │
└────────────┬───────────────────────────┘
             │
┌────────────▼──────────────────────────┐
│  6. CLI formats with Rich             │
│     Numbered list with colors          │
│     and emoji indicators               │
└────────────┬───────────────────────────┘
             │
┌────────────▼──────────────────────────┐
│  7. Display to user                   │
│     💡 Financial Insights              │
│     1. 🎉 Excellent! You save 47%    │
│     2. ✅ Your debt is manageable     │
│     ...                                │
└──────────────────────────────────────┘

USER SEES: Formatted, colored insights
```

---

## 10. DATA PERSISTENCE

```
┌─────────────────────────────────────┐
│  Application Runtime                │
│  ┌─────────────────────────────────┐
│  │ ExpensewiseService              │
│  │ • In-memory dictionaries        │
│  │ • users = {1: {...}, 2: {...}} │
│  │ • expenses = {1: [...], 2: [...]}
│  └─────────────────────────────────┘
└─────────────────────────────────────┘
         │
         │ (Data persistent only
         │  during session)
         │
         ▼
┌─────────────────────────────────────┐
│  SQLAlchemy (ORM) - Ready to add    │
│  ┌─────────────────────────────────┐
│  │ Create USER record in DB        │
│  │ Create EXPENSE records in DB    │
│  │ Query and join related records  │
│  │ Update and delete safely        │
│  └─────────────────────────────────┘
└─────────────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────┐
│  Database File (SQLite)             │
│  ├─ users table                     │
│  ├─ incomes table                   │
│  ├─ loans table                     │
│  ├─ credit_cards table              │
│  └─ expenses table                  │
└─────────────────────────────────────┘

CURRENT STATE: In-memory only
PRODUCTION: Switch to SQLite + SQLAlchemy
SCALING: PostgreSQL + connection pooling
```

---

**This document provides visual understanding of how Expensewise flows data through the system from user input to final insights.**
