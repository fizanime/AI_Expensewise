from crewai import Agent, Task, Crew
from langchain_openai import ChatOpenAI
from src.tools.finance_tools import FinanceTools, InvestmentTools, InsightGenerator
import json
import os

# Initialize LLM
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("OPENAI_API_KEY environment variable is required. Please set it in your .env file.")

llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.7, openai_api_key=api_key)

class ExpenseWiseAgents:
    """Define CrewAI agents for Expensewise"""
    
    def __init__(self):
        self.finance_tools = FinanceTools()
        self.investment_tools = InvestmentTools()
        self.insight_gen = InsightGenerator()
    
    def create_financial_analyst_agent(self):
        """
        Agent: Financial Analyst
        Role: Analyze income, loans, credit cards, calculate net available money
        Goal: Provide clear financial health overview
        """
        return Agent(
            role="Financial Analyst",
            goal="Analyze user's financial position including income, loans, and credit cards to calculate net available income and identify financial obligations",
            backstory="You're an experienced financial analyst who simplifies complex finances. You focus on what money is available after obligations.",
            tools=[],  # Uses Python functions directly
            llm=llm,
            verbose=False,
            allow_delegation=False
        )
    
    def create_spending_detective_agent(self):
        """
        Agent: Spending Detective
        Role: Track expenses, detect overspending, identify patterns
        Goal: Help user understand where money is going
        """
        return Agent(
            role="Spending Detective",
            goal="Track and analyze all expenses, detect overspending patterns, identify problem categories, and explain spending trends in simple language",
            backstory="You're a spending analyst who loves finding patterns. You never use jargon - you explain things like you're talking to a friend.",
            tools=[],  # Uses Python functions directly
            llm=llm,
            verbose=False,
            allow_delegation=False
        )
    
    def create_investment_advisor_agent(self):
        """
        Agent: Investment Advisor
        Role: Recommend investments based on age, region, ethics
        Goal: Help user grow their savings safely
        """
        return Agent(
            role="Investment Advisor",
            goal="Recommend personalized investments based on age, region, and ethical preferences. Explain why each investment makes sense for the user.",
            backstory="You're an investment advisor who believes in simple, accessible investing. You explain investments as if talking to someone new to finance.",
            tools=[],  # Uses Python functions directly
            llm=llm,
            verbose=False,
            allow_delegation=False
        )
    
    def create_wellness_coach_agent(self):
        """
        Agent: Financial Wellness Coach
        Role: Provide friendly, actionable insights and recommendations
        Goal: Help user make positive financial changes
        """
        return Agent(
            role="Financial Wellness Coach",
            goal="Provide encouraging, non-judgmental insights. Give 3-5 specific, actionable steps the user can take today to improve their finances.",
            backstory="You're a supportive financial coach who celebrates wins and offers practical solutions. You never blame - you empower.",
            tools=[],  # Uses Python functions directly
            llm=llm,
            verbose=False,
            allow_delegation=False
        )
    
    def create_ui_designer_agent(self):
        """
        Agent: UI/UX Designer
        Role: Provide guidance on presenting financial data in user-friendly ways
        Goal: Ensure financial information is presented clearly and engagingly
        """
        return Agent(
            role="UI/UX Designer",
            goal="Recommend how to present financial data visually and suggest dashboard components that make complex information easy to understand.",
            backstory="You're a UX designer who specializes in fintech. You believe that good design makes financial literacy accessible to everyone.",
            tools=[],  # Uses Python functions directly
            llm=llm,
            verbose=False,
            allow_delegation=False
        )
    
    def create_tasks(self, user_data: dict, expenses: list, income: dict, loans: list, credit_cards: list):
        """Create tasks for the agents"""
        
        # Prepare data
        total_loans_emi = sum([l.get("emi", 0) for l in loans])
        total_credit_usage = sum([c.get("current_usage", 0) for c in credit_cards])
        monthly_income = income.get("monthly_salary", 0) + income.get("bonus", 0)
        
        # Calculate totals
        total_expenses = sum([e.get("amount", 0) for e in expenses])
        
        # Calculate available income
        available = monthly_income - total_loans_emi - total_credit_usage
        
        # Group expenses by category
        category_expenses = {}
        for exp in expenses:
            cat = exp.get("category", "other")
            category_expenses[cat] = category_expenses.get(cat, 0) + exp.get("amount", 0)
        
        # Prepare context
        context = {
            "user": user_data,
            "income": income,
            "monthly_income": monthly_income,
            "loans": loans,
            "total_loans_emi": total_loans_emi,
            "credit_cards": credit_cards,
            "total_credit_usage": total_credit_usage,
            "available_income": available,
            "expenses": expenses,
            "total_expenses": total_expenses,
            "category_expenses": category_expenses
        }
        
        # Task 1: Financial Analysis
        task1 = Task(
            description=f"""Analyze this user's financial position:
            - Monthly Income: ${monthly_income}
            - Loans EMI: ${total_loans_emi}
            - Credit Card Usage: ${total_credit_usage}
            - Available after obligations: ${available}
            
            Provide a clear breakdown of their financial health.""",
            agent=self.create_financial_analyst_agent(),
            expected_output="A 2-3 sentence clear explanation of financial health and net available money"
        )
        
        # Task 2: Spending Analysis
        task2 = Task(
            description=f"""Analyze spending patterns:
            - Total Expenses: ${total_expenses}
            - Available Income: ${available}
            - Category Breakdown: {json.dumps(category_expenses)}
            
            Identify overspending areas and trends in simple language.""",
            agent=self.create_spending_detective_agent(),
            expected_output="3-5 key findings about spending habits with specific problem areas and trends"
        )
        
        # Task 3: Investment Recommendations
        task3 = Task(
            description=f"""Recommend investments for this user:
            - Age: {user_data.get('age')}
            - Region: {user_data.get('region')}
            - Ethical Preference: {user_data.get('ethical_preference')}
            - Savings Available: ${max(0, available - total_expenses)}
            
            Suggest 2-3 investment options with simple explanations.""",
            agent=self.create_investment_advisor_agent(),
            expected_output="2-3 specific investment recommendations with why they're suitable and expected returns"
        )
        
        # Task 4: Action Plan
        task4 = Task(
            description=f"""Create an action plan for this user:
            - Current savings rate: {((max(0, available - total_expenses) / monthly_income * 100) if monthly_income > 0 else 0):.1f}%
            - Key concerns: {', '.join([k for k, v in category_expenses.items() if v > (monthly_income * 0.2)])}
            
            Provide 3-5 specific, actionable steps they can take this week.""",
            agent=self.create_wellness_coach_agent(),
            expected_output="3-5 specific, actionable recommendations to improve finances this week"
        )
        
        return [task1, task2, task3, task4], context
    
    def run_analysis(self, user_data: dict, expenses: list, income: dict, loans: list, credit_cards: list):
        """Run the full crew analysis"""
        
        tasks, context = self.create_tasks(user_data, expenses, income, loans, credit_cards)
        
        crew = Crew(
            agents=[
                self.create_financial_analyst_agent(),
                self.create_spending_detective_agent(),
                self.create_investment_advisor_agent(),
                self.create_wellness_coach_agent()
            ],
            tasks=tasks,
            verbose=True,
            memory=True
        )
        
        result = crew.kickoff()
        return result
