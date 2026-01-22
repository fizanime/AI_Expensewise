# Quick Start Guide - ExpenseWise Web App

## 5-Minute Setup

### Step 1: Install Dependencies
```bash
cd f:\AI_Expensewise
pip install -r requirements.txt
```

### Step 2: Set Up Environment
Create a `.env` file in the root directory:
```
OPENAI_API_KEY=sk-proj-your-key-here
SECRET_KEY=your-secret-key-12345
FLASK_ENV=development
```

### Step 3: Run the Application
```bash
python app.py
```

You should see:
```
* Running on http://127.0.0.1:5000
```

### Step 4: Open in Browser
Go to: `http://localhost:5000`

## What's New

✨ **New Features Added:**

1. **Full-Featured Web Interface**
   - Beautiful, responsive design
   - Mobile-friendly layout
   - Dark-aware color scheme

2. **New UI Designer Agent**
   - AI-powered dashboard recommendations
   - Visualization suggestions
   - UX guidance for financial data

3. **Complete Dashboard**
   - Income management form
   - Expense tracking with categories
   - Loan tracking
   - Credit card monitoring
   - AI analysis results
   - UI recommendations

4. **Multiple Tabs**
   - 💵 Income - Add salary and bonuses
   - 📊 Expenses - Track spending
   - 🏦 Loans - Monitor debts
   - 💳 Credit Cards - Track card usage
   - 🤖 AI Analysis - Get recommendations
   - 🎨 UI Recommendations - Dashboard suggestions

## Testing the App

### Test User Flow:

1. **Register** (Click "Get Started" or go to /register)
   - Name: John Doe
   - Email: john@example.com
   - Age: 30
   - Region: USA
   - Ethics: ESG

2. **Add Income**
   - Monthly Salary: $5000
   - Annual Bonus: $1000

3. **Add Expenses**
   - Groceries: $400
   - Gas: $150
   - Entertainment: $200
   - Utilities: $100

4. **Add a Loan**
   - Type: Home Loan
   - Principal: $200000
   - EMI: $1200
   - Months Remaining: 240

5. **Add Credit Card**
   - Name: Visa
   - Credit Limit: $10000
   - Current Usage: $3000

6. **Click "Run AI Analysis"**
   - See financial insights from 4 AI agents

7. **Click "Get UI Recommendations"**
   - See UI/UX suggestions from the new Designer Agent

## File Structure

```
f:\AI_Expensewise/
├── app.py                          # Flask app (NEW)
├── templates/                      # HTML templates (NEW)
│   ├── base.html                   # Base layout
│   ├── index.html                  # Home page
│   ├── register.html               # Registration
│   └── dashboard.html              # Dashboard
├── static/                         # Static files (NEW)
│   ├── css/style.css               # Styling
│   └── js/main.js                  # JavaScript
└── src/
    └── agents/crew_agents.py       # Updated with UI Designer Agent
```

## Key Components

### 1. Home Page (`/`)
- Welcome message
- Feature overview
- Call-to-action button
- How it works section

### 2. Registration (`/register`)
- User information form
- 5 input fields
- Form validation
- Session creation

### 3. Dashboard (`/dashboard`)
- 6 tabs with forms
- Real-time data display
- API integration
- AI-powered features

### 4. API Routes
- `/api/income` - GET/POST income
- `/api/expenses` - GET/POST expenses
- `/api/loans` - GET/POST loans
- `/api/credit-cards` - GET/POST credit cards
- `/api/analysis` - Run AI analysis
- `/api/recommendations` - Get UI recommendations

## What the UI Designer Agent Does

The new UI Designer Agent provides recommendations for:
- **Dashboard Widgets**: Recommended components for the dashboard
- **Data Visualizations**: Best charts for financial data
- **Layout Suggestions**: Optimal arrangement of information
- **Color Coding**: Alerts for financial concerns
- **Priority Ordering**: What information to show first

## Customization

### Change Default Port
In `app.py`, modify the last line:
```python
app.run(debug=True, port=8000)  # Change 5000 to any port
```

### Modify Styling
Edit `static/css/style.css` to change:
- Colors (modify `:root` CSS variables)
- Fonts
- Spacing
- Layout

### Add More Fields
Edit the forms in `templates/dashboard.html` to add:
- New input fields
- Validation rules
- Categories

## Troubleshooting

| Problem | Solution |
|---------|----------|
| Port 5000 already in use | Change port in app.py or kill process |
| Module not found | Run `pip install -r requirements.txt` |
| No OpenAI key error | Create `.env` file with OPENAI_API_KEY |
| Forms not submitting | Check browser console for errors |
| Session lost | Enable cookies in browser |

## Next Steps

1. ✅ Set up the web app
2. ✅ Test with sample data
3. 📊 Integrate with real OpenAI API
4. 🗄️ Add persistent database
5. 📱 Create mobile app
6. 🔐 Add authentication
7. 📈 Add data visualizations

## Questions?

Refer to `WEB_APP_README.md` for detailed documentation.

Enjoy using ExpenseWise! 💰
