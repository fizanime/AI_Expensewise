# EXPENSEWISE: ONE-PAGE SYSTEM OVERVIEW

## 🎯 THE PROBLEM
Users don't understand their spending, can't detect overspending, and need personalized financial advice without finance jargon.

## ✨ THE SOLUTION
**Expensewise** - An AI-powered personal finance tracker using **4 CrewAI agents** that collaboratively analyze finances and provide friendly, actionable insights.

---

## 🤖 THE AGENTS (How AI Works Together)

```
User Data → Financial Analyst → Income Available = $X
             ↓
          Spending Detective → Alerts: Rent 35% (HIGH!), Food 12% (OK)
             ↓
        Investment Advisor → "Index Fund at age 28, for your $2K savings"
             ↓
      Wellness Coach Agent → "3 actions this week to improve finances"
             ↓
          Output Report with all insights combined
```

### Agent 1: **Financial Analyst**
- **Input:** Salary, Loans (EMI), Credit Cards (usage)
- **Calculation:** Net Available = Salary - Loan EMIs - Credit Obligations
- **Output:** "You have $3,800 available after $1,200 in obligations"

### Agent 2: **Spending Detective**
- **Input:** Categorized expenses (rent, food, travel, etc.)
- **Detection:** Compare vs. recommended percentages
  - Rent: 30% max | Food: 15% max | Hobbies: 10% max
- **Output:** "🚨 Rent is 35% (CRITICAL) | ✅ Food is 12% (Normal)"

### Agent 3: **Investment Advisor**
- **Input:** Age, Region, Ethical preference, Available savings
- **Logic:**
  - Age 18-35 → Growth (Medium Risk)
  - Age 35-55 → Balanced (Medium Risk)
  - Age 55+ → Conservative (Low Risk)
- **Output:** "Index Fund (10-15% return) + ESG Bonds (6-8%)"

### Agent 4: **Wellness Coach**
- **Input:** All analysis from above
- **Synthesis:** Real, actionable steps for this week
- **Output:** "💡 Set hobby budget: $40/week | Invest: $300/month in fund"

---

## 📊 REAL EXAMPLE OUTPUT

**User:** Alex, 28 years old, US, Sustainable investing preference

### Summary
```
💰 Income:      $5,700
📉 Obligations: $900 (loans)
✅ Available:   $4,800
🛒 Spent:       $2,050
💾 Savings:     $2,750
📊 Rate:        57.3% ✅ EXCELLENT
```

### Alerts
```
✅ Rent:       $1,200 (25%) - Normal
✅ Food:       $500 (10%) - Normal
⚠️ Hobbies:    $200 (5%) - Trending UP 15%
```

### AI Recommendations
```
1. 🎉 Amazing! You save 57% - way above average!
2. ⚠️ Hobbies trending up. Action: Set $40/week limit
3. 💰 Invest $500/month split:
   • 50% Index Fund (growth)
   • 30% ESG Bonds (sustainable)
   • 20% Green Energy Stocks (preference match)
```

---

## 🏗️ SYSTEM ARCHITECTURE

```
CLI Interface (Typer + Rich)
        ↓
ExpensewiseService (Orchestrator)
        ↓
┌──────────────────────────────────────┐
│  Finance Tools (Python)              │
│  • Income Calculator                 │
│  • Overspend Detector                │
│  • Trend Analyzer                    │
│  • Insight Generator                 │
└──────────────────────────────────────┘
        ↓
┌──────────────────────────────────────┐
│  CrewAI Agents (LLM)                 │
│  • Financial Analyst                 │
│  • Spending Detective                │
│  • Investment Advisor                │
│  • Wellness Coach                    │
└──────────────────────────────────────┘
        ↓
Database (SQLAlchemy)
Users → Incomes → Loans → Credit Cards → Expenses
```

---

## 🚀 CORE ALGORITHMS

### 1. Overspending Detection
```
If category_spent > category_recommended × 1.5 → 🚨 CRITICAL
If category_spent > category_recommended × 1.2 → ⚠️ WARNING
Else → ✅ NORMAL
```

### 2. Net Available Income
```
Net = Gross Income - Loan EMIs - Credit Card Obligations
Example: $5000 - $500 - $300 = $4200
```

### 3. Spending Trend Analysis
```
Recent_Avg = Average of last 3 expenses
Overall_Avg = Average of all expenses
If Recent_Avg > Overall_Avg × 1.1 → Increasing 📈
If Recent_Avg < Overall_Avg × 0.9 → Decreasing 📉
Else → Stable ➡️
```

### 4. Investment Risk by Age
```
Age 18-35 (Young):   60% growth, 40% stability
Age 35-55 (Mid):     50% growth, 50% stability  
Age 55+ (Senior):    30% growth, 70% stability
```

---

## 💾 DATA MODEL (Simplified)

```
USER
├── Profile (name, age, region, ethics)
├── INCOME (monthly salary + bonuses)
├── LOANS (type, EMI, months left)
├── CREDIT CARDS (limit, usage %)
└── EXPENSES (amount, category, date)
```

---

## ✅ KEY FEATURES

| Feature | How It Works |
|---------|------------|
| **Income Tracking** | Record salary, bonus, other sources |
| **Loan Management** | Track EMI obligations monthly |
| **Credit Monitoring** | Show utilization % and alerts |
| **Expense Logging** | Auto-categorize by type |
| **Overspend Detection** | Real-time % of income alerts |
| **Trend Analysis** | 90-day pattern detection |
| **AI Insights** | LLM generates friendly advice |
| **Investment Advice** | Age/region/ethics-based picks |

---

## 🎓 WHAT MAKES IT SPECIAL

✅ **No Jargon** - "Discretionary spending" = "Hobbies"
✅ **Personalized** - Age matters, region matters, ethics matter
✅ **Actionable** - Every insight has 1 specific action
✅ **Multi-Agent** - 4 AI agents work together, not alone
✅ **Real-World** - Actually helps with personal finances
✅ **Portfolio-Ready** - Clean code, proper architecture
✅ **Ethical** - Respects user values in investments

---

## 📁 PROJECT STRUCTURE

```
src/
├── agents/crew_agents.py        ← 4 AI agents
├── tools/finance_tools.py        ← All calculations
├── database/db.py               ← SQLAlchemy models
├── models/schemas.py            ← Pydantic types
├── expensewise_service.py        ← Orchestrator
└── cli.py                        ← User interface
```

---

## 🎬 QUICK START

```bash
# 1. Install
pip install -r requirements.txt

# 2. Setup
cp .env.example .env
# Add OpenAI API key

# 3. Run demo
python -m src.cli demo

# 4. Use
python -m src.cli register "John" john@example.com 28 US sustainable
python -m src.cli add-income 1 5000 500 200
python -m src.cli add-expense 1 1200 rent "Monthly rent"
python -m src.cli summary 1
python -m src.cli insights 1
```

---

## 🔐 SECURITY

- ✅ Passwords hashed (bcrypt ready)
- ✅ SQL injection prevented (SQLAlchemy ORM)
- ✅ Input validated (Pydantic)
- ✅ API keys in .env (never in code)

---

## 🧠 LEARNING OUTCOMES

Building this teaches:
1. **CrewAI** - Multi-agent AI orchestration
2. **LangChain** - LLM integration patterns
3. **System Design** - Real-world architecture
4. **Finance Logic** - Practical algorithms
5. **Database Design** - Schema relationships
6. **CLI Development** - User-friendly interfaces
7. **Best Practices** - Production-ready code

---

## 📊 DEMO STATISTICS

After running demo with sample user (28yr, US, Sustainable):

```
Income:             $5,700/month
Available:          $4,800/month
Spent:              $2,050/month
Saved:              $2,750/month
Savings Rate:       57.3% ✅

Top Alert:  Hobbies trending up 15%
Action:     Set $40/week hobby budget
Best Rec:   Invest $500/month (50% Index, 30% ESG, 20% Green)
```

---

## 🎁 READY FOR

- ✅ Portfolio presentation
- ✅ System design interviews
- ✅ AI/ML engineering roles
- ✅ Fintech startup pitches
- ✅ Web/API expansion
- ✅ Mobile app development

---

**Built with CrewAI | Production-Ready | Portfolio-Grade**

Start: `python -m src.cli demo`
