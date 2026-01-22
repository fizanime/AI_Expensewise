# ExpenseWise Web Application

A full-featured web application for financial management powered by AI agents.

## Features

- **User Registration**: Create an account with your personal information
- **Income Management**: Track your salary, bonuses, and other income
- **Expense Tracking**: Log and categorize all expenses
- **Loan Management**: Monitor home loans, car loans, personal loans, etc.
- **Credit Card Management**: Track credit card limits and usage
- **AI Financial Analysis**: Get insights from 4 AI agents:
  - Financial Analyst: Overall financial health assessment
  - Spending Detective: Expense pattern analysis and overspending detection
  - Investment Advisor: Personalized investment recommendations
  - Financial Wellness Coach: Actionable steps to improve finances
- **UI Designer Agent**: AI recommendations for dashboard visualizations
- **Beautiful Dashboard**: Modern, responsive web interface

## Project Structure

```
f:\AI_Expensewise/
├── app.py                          # Flask web application
├── requirements.txt                # Python dependencies
├── src/
│   ├── expensewise_service.py      # Main service logic
│   ├── agents/
│   │   └── crew_agents.py          # AI agents (with new UI Designer Agent)
│   ├── tools/
│   │   └── finance_tools.py        # Finance calculation tools
│   ├── database/
│   │   └── db.py                   # Database operations
│   └── models/
│       └── schemas.py              # Data models
├── templates/                      # HTML templates
│   ├── base.html                   # Base template with navbar
│   ├── index.html                  # Home page
│   ├── register.html               # Registration page
│   └── dashboard.html              # User dashboard
└── static/
    ├── css/
    │   └── style.css               # Stylesheet
    └── js/
        └── main.js                 # JavaScript utilities
```

## Installation

1. **Clone or navigate to the project directory**:
```bash
cd f:\AI_Expensewise
```

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

3. **Set up environment variables**:
Create a `.env` file in the root directory:
```
OPENAI_API_KEY=your-openai-api-key-here
SECRET_KEY=your-secret-key-here
FLASK_ENV=development
```

## Running the Application

1. **Start the Flask development server**:
```bash
python app.py
```

2. **Access the website**:
Open your browser and go to `http://localhost:5000`

## How to Use

### 1. Register
- Go to "Get Started" or navigate to `/register`
- Fill in your details:
  - Full Name
  - Email Address
  - Age
  - Region/Country
  - Investment Ethics Preference
- Click "Create Account"

### 2. Add Financial Data
Once registered, access your dashboard and fill in:
- **Income Tab**: Monthly salary, bonuses, other income
- **Expenses Tab**: Add all expenses with categories
- **Loans Tab**: Add any loans (home, car, personal, student)
- **Credit Cards Tab**: Add credit card information

### 3. Get AI Analysis
- Click the "AI Analysis" tab
- Click "Run AI Analysis" to get insights from all 4 AI agents
- Receive financial health overview, spending patterns, investment recommendations, and action steps

### 4. Get UI Recommendations
- Click the "UI Recommendations" tab
- Click "Get UI Recommendations"
- The AI Designer Agent will suggest the best dashboard visualizations for your situation

## API Endpoints

- `GET /` - Home page
- `GET/POST /register` - User registration
- `GET /dashboard` - User dashboard
- `GET/POST /api/income` - Income management
- `GET/POST /api/expenses` - Expense management
- `GET/POST /api/loans` - Loan management
- `GET/POST /api/credit-cards` - Credit card management
- `GET /api/analysis` - Run AI financial analysis
- `GET /api/recommendations` - Get UI design recommendations
- `POST /logout` - Logout

## AI Agents

### 1. Financial Analyst Agent
- Analyzes income, loans, and credit cards
- Calculates net available money
- Provides financial health overview

### 2. Spending Detective Agent
- Tracks expenses and spending patterns
- Detects overspending areas
- Identifies spending trends

### 3. Investment Advisor Agent
- Recommends personalized investments
- Considers age, region, and ethical preferences
- Explains investment rationale

### 4. Financial Wellness Coach Agent
- Provides encouraging insights
- Offers 3-5 actionable steps
- Focuses on positive behavior change

### 5. UI Designer Agent (NEW)
- Recommends dashboard components
- Suggests data visualizations
- Provides UX guidance for financial data

## Technologies Used

- **Backend**: Python, Flask
- **Frontend**: HTML5, CSS3, JavaScript
- **AI/ML**: CrewAI, LangChain, OpenAI GPT-4
- **Database**: SQLAlchemy (in-memory for demo)
- **ORM**: Pydantic for data validation

## Future Enhancements

- Persistent database (PostgreSQL/MongoDB)
- Real-time portfolio tracking
- Budget goal setting and tracking
- Interactive charts and graphs
- Export reports to PDF
- Mobile app
- Multi-currency support
- Integration with banking APIs
- Recurring expense automation
- Savings goal recommendations

## Troubleshooting

### Issue: "ModuleNotFoundError" when running app.py
**Solution**: Make sure all dependencies are installed:
```bash
pip install -r requirements.txt
```

### Issue: "OPENAI_API_KEY not found"
**Solution**: Create a `.env` file with your OpenAI API key:
```
OPENAI_API_KEY=sk-proj-...
```

### Issue: Port 5000 is already in use
**Solution**: Change the port in `app.py`:
```python
if __name__ == '__main__':
    app.run(debug=True, port=5001)  # Use a different port
```

### Issue: Form submissions not working
**Solution**: Ensure cookies are enabled in your browser and check browser console for errors

## License

This project is part of the ExpenseWise financial management system.

## Support

For issues or questions, refer to the project documentation or contact the development team.
