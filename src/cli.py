import typer
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from src.expensewise_service import ExpensewiseService
import json

app = typer.Typer(help="Expensewise - AI-Powered Personal Finance Tracker")
console = Console()

service = ExpensewiseService()

# ============ USER COMMANDS ============

@app.command()
def register(name: str, email: str, age: int, region: str, 
             ethical_preference: str = "mixed"):
    """Register a new user"""
    result = service.register_user(name, email, age, region, ethical_preference)
    console.print(Panel(
        f"✅ User registered successfully!\nUser ID: {result['user_id']}",
        title="Registration",
        style="green"
    ))
    return result['user_id']

@app.command()
def profile(user_id: int):
    """View user profile"""
    user = service.get_user(user_id)
    if not user:
        console.print("[red]❌ User not found[/red]")
        return
    
    table = Table(title=f"Profile - {user['name']}")
    table.add_column("Field", style="cyan")
    table.add_column("Value", style="magenta")
    
    for key, value in user.items():
        if key != "id":
            table.add_row(key.replace("_", " ").title(), str(value))
    
    console.print(table)

# ============ INCOME COMMANDS ============

@app.command()
def add_income(user_id: int, salary: float, bonus: float = 0, other: float = 0):
    """Record monthly income"""
    result = service.add_income(user_id, salary, bonus, other)
    total = salary + bonus + other
    console.print(Panel(
        f"Income recorded:\n\n"
        f"📊 Salary: ${salary:,.2f}\n"
        f"🎁 Bonus: ${bonus:,.2f}\n"
        f"💰 Other: ${other:,.2f}\n"
        f"[bold green]Total: ${total:,.2f}[/bold green]",
        title="Income Added",
        style="blue"
    ))

@app.command()
def income(user_id: int):
    """View current income"""
    inc = service.get_income(user_id)
    total = inc.get("monthly_salary", 0) + inc.get("bonus", 0) + inc.get("other_income", 0)
    
    console.print(Panel(
        f"📊 Salary: ${inc.get('monthly_salary', 0):,.2f}\n"
        f"🎁 Bonus: ${inc.get('bonus', 0):,.2f}\n"
        f"💰 Other: ${inc.get('other_income', 0):,.2f}\n"
        f"[bold]Total: ${total:,.2f}[/bold]",
        title="Monthly Income",
        style="blue"
    ))

# ============ LOAN COMMANDS ============

@app.command()
def add_loan(user_id: int, loan_type: str, principal: float, emi: float, months: int):
    """Add a loan"""
    result = service.add_loan(user_id, loan_type, principal, emi, months)
    console.print(Panel(
        f"✅ {loan_type.title()} loan added!\n\n"
        f"Principal: ${principal:,.2f}\n"
        f"Monthly Payment: ${emi:,.2f}\n"
        f"Duration: {months} months\n"
        f"Total to Pay: ${emi * months:,.2f}",
        title="Loan Added",
        style="green"
    ))

@app.command()
def loans(user_id: int):
    """View all loans"""
    loans_list = service.get_loans(user_id)
    if not loans_list:
        console.print("[yellow]No loans recorded[/yellow]")
        return
    
    table = Table(title="Your Loans")
    table.add_column("Type", style="cyan")
    table.add_column("Principal", style="magenta")
    table.add_column("Monthly EMI", style="green")
    table.add_column("Remaining", style="red")
    
    total_emi = 0
    for loan in loans_list:
        table.add_row(
            loan["loan_type"].title(),
            f"${loan['principal']:,.2f}",
            f"${loan['emi']:,.2f}",
            f"${loan['remaining_amount']:,.2f}"
        )
        total_emi += loan["emi"]
    
    console.print(table)
    console.print(f"\n[bold yellow]Total Monthly EMI: ${total_emi:,.2f}[/bold yellow]")

# ============ CREDIT CARD COMMANDS ============

@app.command()
def add_card(user_id: int, name: str, limit: float, usage: float = 0):
    """Add a credit card"""
    result = service.add_credit_card(user_id, name, limit, usage)
    available = limit - usage
    util = (usage / limit * 100) if limit > 0 else 0
    
    console.print(Panel(
        f"✅ Credit card added!\n\n"
        f"Card: {name}\n"
        f"Limit: ${limit:,.2f}\n"
        f"Current Usage: ${usage:,.2f}\n"
        f"Available: ${available:,.2f}\n"
        f"Utilization: {util:.1f}%",
        title="Card Added",
        style="green"
    ))

@app.command()
def cards(user_id: int):
    """View all credit cards"""
    cards_list = service.get_credit_cards(user_id)
    if not cards_list:
        console.print("[yellow]No credit cards recorded[/yellow]")
        return
    
    table = Table(title="Your Credit Cards")
    table.add_column("Card Name", style="cyan")
    table.add_column("Limit", style="magenta")
    table.add_column("Usage", style="red")
    table.add_column("Available", style="green")
    table.add_column("Utilization %", style="yellow")
    
    for card in cards_list:
        util = card.get("utilization_percentage", 0)
        table.add_row(
            card["card_name"],
            f"${card['limit']:,.2f}",
            f"${card['current_usage']:,.2f}",
            f"${card['limit'] - card['current_usage']:,.2f}",
            f"{util:.1f}%"
        )
    
    console.print(table)

# ============ EXPENSE COMMANDS ============

@app.command()
def add_expense(user_id: int, amount: float, category: str, description: str = ""):
    """Log an expense"""
    result = service.add_expense(user_id, amount, category, description)
    console.print(Panel(
        f"✅ Expense logged!\n\n"
        f"Amount: ${amount:,.2f}\n"
        f"Category: {category}\n"
        f"Description: {description if description else '(none)'}",
        title="Expense Added",
        style="green"
    ))

@app.command()
def expenses(user_id: int, days: int = 30):
    """View recent expenses"""
    exp_list = service.get_expenses(user_id, days)
    if not exp_list:
        console.print("[yellow]No expenses recorded[/yellow]")
        return
    
    table = Table(title=f"Expenses (Last {days} Days)")
    table.add_column("Date", style="cyan")
    table.add_column("Category", style="magenta")
    table.add_column("Amount", style="red")
    table.add_column("Description", style="white")
    
    for exp in exp_list:
        from datetime import datetime
        date_str = datetime.fromisoformat(exp["date"]).strftime("%Y-%m-%d")
        table.add_row(
            date_str,
            exp["category"].title(),
            f"${exp['amount']:,.2f}",
            exp.get("description", "")
        )
    
    console.print(table)
    total = sum([e["amount"] for e in exp_list])
    console.print(f"\n[bold]Total Spent: ${total:,.2f}[/bold]")

# ============ ANALYSIS COMMANDS ============

@app.command()
def summary(user_id: int):
    """Get financial summary for the month"""
    summary = service.get_financial_summary(user_id)
    
    console.print(Panel(
        f"[bold]{summary['month']}[/bold]\n\n"
        f"💰 Total Income: ${summary['total_income']:,.2f}\n"
        f"📉 Loans EMI: ${summary['total_loans_emi']:,.2f}\n"
        f"💳 Credit Usage: ${summary['total_credit_usage']:,.2f}\n"
        f"✅ Available: ${summary['net_available_income']:,.2f}\n\n"
        f"🛒 Total Spent: ${summary['total_expenses']:,.2f}\n"
        f"💾 Savings: ${summary['savings']:,.2f}\n"
        f"📊 Savings Rate: [bold]{summary['savings_percentage']:.1f}%[/bold]",
        title="Financial Summary",
        style="bold blue"
    ))

@app.command()
def spending(user_id: int):
    """Analyze spending with alerts"""
    analysis = service.analyze_spending(user_id)
    
    console.print(Panel(
        f"[bold]Spending Analysis[/bold]\n\n"
        f"Total Spent: ${analysis['total_spent']:,.2f}\n"
        f"Available: ${analysis['available']:,.2f}\n"
        f"Percentage of Income: {analysis['total_percentage']:.1f}%\n\n"
        f"[bold]Surplus/Deficit:[/bold]\n"
        f"Surplus: ${analysis['surplus']:,.2f}\n"
        f"Deficit: ${analysis['deficit']:,.2f}",
        title="Spending Status",
        style="yellow"
    ))
    
    if analysis['alerts']:
        console.print("\n[bold red]⚠️ Alerts:[/bold red]")
        for alert in analysis['alerts']:
            console.print(alert)
    
    # Category breakdown
    table = Table(title="Spending by Category")
    table.add_column("Category", style="cyan")
    table.add_column("Amount", style="magenta")
    table.add_column("% of Income", style="yellow")
    table.add_column("Status", style="red")
    
    for cat, data in analysis['category_breakdown'].items():
        status_emoji = "✅" if data["status"] == "normal" else "⚠️" if data["status"] == "warning" else "🚨"
        table.add_row(
            cat.title(),
            f"${data['amount']:,.2f}",
            f"{data['percentage']:.1f}%",
            f"{status_emoji} {data['status'].title()}"
        )
    
    console.print(table)

@app.command()
def insights(user_id: int):
    """Get AI insights"""
    insight_list = service.get_insights(user_id)
    
    console.print(Panel(
        "[bold]💡 Financial Insights[/bold]\n",
        title="AI Coach",
        style="green"
    ))
    
    for i, insight in enumerate(insight_list, 1):
        console.print(f"{i}. {insight}")

@app.command()
def investments(user_id: int):
    """Get investment recommendations"""
    recs = service.get_investment_recommendations(user_id)
    
    if not recs:
        console.print("[yellow]No recommendations available[/yellow]")
        return
    
    table = Table(title="Investment Recommendations")
    table.add_column("Investment Type", style="cyan")
    table.add_column("Expected Return", style="green")
    table.add_column("Risk Level", style="yellow")
    table.add_column("Why?", style="magenta")
    
    for rec in recs:
        table.add_row(
            rec["investment_type"],
            rec["return_range"],
            rec["risk_level"],
            rec["why_simple"][:40] + "..."
        )
    
    console.print(table)

@app.command()
def quick_overview(user_id: int):
    """Get one-page quick summary"""
    quick = service.get_quick_summary(user_id)
    
    console.print(Panel(
        f"[bold]{quick['user_name']}'s Financial Dashboard[/bold]\n"
        f"{quick['month']}\n\n"
        f"Status: {quick['status']}\n\n"
        f"[bold]💰 Financial Health[/bold]\n"
        f"Income: ${quick['financial_health']['income']:,.2f}\n"
        f"Available: ${quick['financial_health']['available_after_obligations']:,.2f}\n"
        f"Spent: ${quick['financial_health']['spent']:,.2f}\n"
        f"Saved: ${quick['financial_health']['saved']:,.2f}\n"
        f"Savings Rate: [bold green]{quick['financial_health']['savings_rate']}[/bold green]",
        title="Quick Overview",
        style="bold cyan"
    ))
    
    if quick['top_3_insights']:
        console.print("\n[bold]📈 Top Insights[/bold]")
        for insight in quick['top_3_insights']:
            console.print(f"  {insight}")

# ============ DEMO COMMAND ============

@app.command()
def demo():
    """Run a complete demo"""
    console.print(Panel("[bold cyan]EXPENSEWISE DEMO[/bold cyan]", style="bold"))
    
    # 1. Register
    console.print("\n[bold]1. Registering new user...[/bold]")
    result = service.register_user("Alex Johnson", "alex@example.com", 28, "US", "sustainable")
    user_id = result['user_id']
    console.print(f"✅ User ID: {user_id}\n")
    
    # 2. Add income
    console.print("[bold]2. Recording monthly income...[/bold]")
    service.add_income(user_id, 5000, 500, 200)
    console.print("✅ Income: $5,700\n")
    
    # 3. Add loans
    console.print("[bold]3. Adding loans...[/bold]")
    service.add_loan(user_id, "student", 50000, 500, 24)
    service.add_loan(user_id, "auto", 20000, 400, 12)
    console.print("✅ Loans: $500 + $400 = $900/month\n")
    
    # 4. Add credit cards
    console.print("[bold]4. Adding credit cards...[/bold]")
    service.add_credit_card(user_id, "Chase Sapphire", 10000, 3500)
    service.add_credit_card(user_id, "AmEx", 15000, 6000)
    console.print("✅ Credit cards added\n")
    
    # 5. Add expenses
    console.print("[bold]5. Logging expenses...[/bold]")
    expenses = [
        (1200, "rent", "Monthly rent"),
        (400, "food", "Groceries"),
        (150, "travel", "Gas"),
        (50, "hobbies", "Books"),
        (200, "utilities", "Electric/Water"),
    ]
    for amount, cat, desc in expenses:
        service.add_expense(user_id, amount, cat, desc)
    console.print("✅ Expenses logged\n")
    
    # 6. Get summary
    console.print("[bold]6. Financial Summary[/bold]")
    summary = service.get_financial_summary(user_id)
    console.print(f"Income: ${summary['total_income']:,.2f}")
    console.print(f"Available: ${summary['net_available_income']:,.2f}")
    console.print(f"Spent: ${summary['total_expenses']:,.2f}")
    console.print(f"Saved: ${summary['savings']:,.2f}")
    console.print(f"Savings Rate: {summary['savings_percentage']:.1f}%\n")
    
    # 7. Spending analysis
    console.print("[bold]7. Spending Analysis[/bold]")
    spending = service.analyze_spending(user_id)
    console.print(f"Total Percentage: {spending['total_percentage']:.1f}%")
    if spending['alerts']:
        for alert in spending['alerts']:
            console.print(alert)
    console.print()
    
    # 8. Insights
    console.print("[bold]8. AI Insights[/bold]")
    ins = service.get_insights(user_id)
    for insight in ins[:3]:
        console.print(f"  {insight}")
    console.print()
    
    # 9. Investment recommendations
    console.print("[bold]9. Investment Recommendations[/bold]")
    recs = service.get_investment_recommendations(user_id)
    for rec in recs[:2]:
        console.print(f"  • {rec['investment_type']}: {rec['why_simple']}")
    
    console.print("\n[bold green]✅ Demo Complete![/bold green]")

if __name__ == "__main__":
    app()
