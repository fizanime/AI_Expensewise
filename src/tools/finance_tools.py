from typing import Any
from datetime import datetime, timedelta
from src.models.schemas import FinancialSummary, SpendingPattern, InvestmentRecommendation
import json

class FinanceTools:
    """Tools for financial calculations"""
    
    @staticmethod
    def calculate_available_income(monthly_salary: float, loans_emi: float, credit_obligations: float) -> dict:
        """
        Calculate net available income after loans and credit obligations
        
        Args:
            monthly_salary: Total monthly income
            loans_emi: Total EMI/loan payments
            credit_obligations: Credit card minimum payments
            
        Returns:
            Dictionary with financial breakdown
        """
        total_obligations = loans_emi + credit_obligations
        available = monthly_salary - total_obligations
        
        return {
            "gross_income": monthly_salary,
            "obligations": total_obligations,
            "net_available": max(0, available),
            "obligation_percentage": (total_obligations / monthly_salary * 100) if monthly_salary > 0 else 0
        }
    
    @staticmethod
    def detect_overspending(total_expenses: float, available_income: float, category_expenses: dict) -> dict:
        """
        Detect overspending patterns
        
        Returns dict with alerts for each category
        """
        recommended_categories = {
            "rent": 0.30,
            "food": 0.15,
            "travel": 0.10,
            "utilities": 0.10,
            "hobbies": 0.10,
            "healthcare": 0.05,
            "other": 0.20
        }
        
        alerts = []
        spending_status = {}
        
        for category, amount in category_expenses.items():
            percentage = (amount / available_income * 100) if available_income > 0 else 0
            recommended = recommended_categories.get(category, 0.15)
            recommended_amount = available_income * recommended
            
            status = "normal"
            if percentage > recommended * 100 * 1.2:  # 20% over recommended
                status = "warning"
                alerts.append(f"⚠️ {category}: spending {percentage:.1f}% (recommended: {recommended*100:.0f}%)")
            elif percentage > recommended * 100 * 1.5:  # 50% over recommended
                status = "critical"
                alerts.append(f"🚨 {category}: CRITICAL - spending {percentage:.1f}% (recommended: {recommended*100:.0f}%)")
            
            spending_status[category] = {
                "amount": amount,
                "percentage": percentage,
                "status": status
            }
        
        total_percentage = (total_expenses / available_income * 100) if available_income > 0 else 0
        
        return {
            "total_spent": total_expenses,
            "total_percentage": total_percentage,
            "available": available_income,
            "surplus": max(0, available_income - total_expenses),
            "deficit": max(0, total_expenses - available_income),
            "category_breakdown": spending_status,
            "alerts": alerts
        }
    
    @staticmethod
    def analyze_spending_trends(expenses_history: list, period_days: int = 30) -> list:
        """
        Analyze spending patterns and trends
        
        Returns list of SpendingPattern objects
        """
        patterns = []
        
        # Group by category
        category_groups = {}
        for expense in expenses_history:
            cat = expense.get("category", "other")
            if cat not in category_groups:
                category_groups[cat] = []
            category_groups[cat].append(expense.get("amount", 0))
        
        total_income = 5000  # placeholder - would come from actual data
        
        for category, amounts in category_groups.items():
            total = sum(amounts)
            avg = total / len(amounts) if amounts else 0
            percentage = (total / total_income * 100) if total_income > 0 else 0
            
            # Determine trend (simple: increasing if recent avg > overall avg)
            if len(amounts) > 1:
                recent_avg = sum(amounts[-3:]) / 3
                overall_avg = sum(amounts) / len(amounts)
                trend = "increasing" if recent_avg > overall_avg else "decreasing" if recent_avg < overall_avg else "stable"
            else:
                trend = "stable"
            
            status = "critical" if percentage > 40 else "warning" if percentage > 25 else "normal"
            
            patterns.append({
                "category": category,
                "total_spent": total,
                "percentage_of_income": percentage,
                "status": status,
                "trend": trend,
                "average_per_expense": avg
            })
        
        return patterns

class InvestmentTools:
    """Tools for investment recommendations"""
    
    INVESTMENT_DATA = {
        "low_risk": [
            {"type": "Fixed Deposit", "return": "5-8%", "description": "Safe savings with guaranteed returns"},
            {"type": "Government Bonds", "return": "6-7%", "description": "Government-backed, very safe"},
            {"type": "Savings Account", "return": "3-5%", "description": "Most liquid, lowest risk"},
        ],
        "medium_risk": [
            {"type": "Balanced Mutual Fund", "return": "8-12%", "description": "Mix of stocks and bonds"},
            {"type": "Index Funds", "return": "10-15%", "description": "Diversified stock market exposure"},
            {"type": "Corporate Bonds", "return": "7-10%", "description": "Corporate-backed securities"},
        ],
        "high_risk": [
            {"type": "Growth Stocks", "return": "15-25%", "description": "Individual growing companies"},
            {"type": "Crypto", "return": "Variable", "description": "High volatility, high potential"},
        ]
    }
    
    AGE_RISK_MAPPING = {
        "young": {"range": (18, 35), "default_risk": "medium_risk", "reason": "Time to recover from market downturns"},
        "mid": {"range": (35, 55), "default_risk": "medium_risk", "reason": "Balance growth with stability"},
        "senior": {"range": (55, 120), "default_risk": "low_risk", "reason": "Preserve capital near retirement"}
    }
    
    REGION_PREFERENCES = {
        "US": ["401k", "Index Funds", "Real Estate"],
        "India": ["EPF", "Mutual Funds", "Fixed Deposits"],
        "UK": ["ISA", "Pension", "Bonds"],
        "default": ["Savings", "Index Funds", "Bonds"]
    }
    
    ETHICAL_PREFERENCES = {
        "sustainable": ["Green Bonds", "ESG Funds", "Renewable Energy Stocks"],
        "tech": ["Tech Stocks", "Growth Funds", "Startups"],
        "mixed": ["Balanced Portfolio", "Diversified Funds"],
        "conservative": ["Bonds", "Fixed Deposits", "Government Securities"]
    }
    
    HOBBY_INVESTMENTS = {
        "photography": {"type": "Photography Equipment Fund", "allocation": 20, "description": "Invest in quality cameras and lenses"},
        "music": {"type": "Music Production Fund", "allocation": 20, "description": "Invest in instruments and recording equipment"},
        "gaming": {"type": "Gaming Tech Fund", "allocation": 15, "description": "High-performance gaming gear and hardware"},
        "travel": {"type": "Travel Experience Fund", "allocation": 25, "description": "Invest in trips, experiences, and adventure gear"},
        "fitness": {"type": "Fitness & Wellness Fund", "allocation": 20, "description": "Gym membership, equipment, and sports gear"},
        "cooking": {"type": "Culinary Equipment Fund", "allocation": 15, "description": "Quality kitchen tools and cooking classes"},
        "art": {"type": "Art & Creative Fund", "allocation": 20, "description": "Art supplies, courses, and creative tools"},
        "reading": {"type": "Knowledge & Books Fund", "allocation": 10, "description": "Books, courses, and educational subscriptions"},
        "sports": {"type": "Sports & Adventure Fund", "allocation": 20, "description": "Sports equipment and adventure experiences"},
        "yoga": {"type": "Wellness & Yoga Fund", "allocation": 15, "description": "Yoga classes, meditation apps, wellness retreats"},
        "dancing": {"type": "Dance & Performance Fund", "allocation": 20, "description": "Dance classes, performances, and attire"},
        "movies": {"type": "Entertainment Fund", "allocation": 10, "description": "Streaming subscriptions and cinema experiences"},
    }
    
    @staticmethod
    def get_age_category(age: int) -> str:
        """Determine age category"""
        if age < 35:
            return "young"
        elif age < 55:
            return "mid"
        else:
            return "senior"
    
    @staticmethod
    def recommend_investments(age: int, region: str, ethical_preference: str, available_savings: float, hobbies: str = "") -> list:
        """
        Generate personalized investment recommendations based on age, risk, ethics, and hobbies
        """
        age_cat = InvestmentTools.get_age_category(age)
        age_data = InvestmentTools.AGE_RISK_MAPPING[age_cat]
        risk_level = age_data["default_risk"]
        
        # Get base recommendations for risk level
        recommendations = InvestmentTools.INVESTMENT_DATA.get(risk_level, [])
        
        # Get region-specific options
        region_options = InvestmentTools.REGION_PREFERENCES.get(region, InvestmentTools.REGION_PREFERENCES["default"])
        
        result = []
        
        # Parse hobbies
        hobby_list = [h.strip().lower() for h in hobbies.split(',') if h.strip()]
        
        # If user has savings and hobbies, create hobby-based recommendations
        if available_savings > 0 and hobby_list:
            # Financial investments (60-70% of savings)
            finance_percentage = 0.65
            finance_amount = available_savings * finance_percentage
            
            # Hobby/experience investments (30-40% of savings)
            hobby_percentage = 0.35
            hobby_amount = available_savings * hobby_percentage
            
            # Add financial investments (split 65% equally among all financial investments)
            num_fin_recommendations = len(recommendations)
            if num_fin_recommendations > 0:
                per_investment_percentage = 65 // num_fin_recommendations
                for inv in recommendations:
                    rec = {
                        "investment_type": inv["type"],
                        "category": "Financial",
                        "return_range": inv["return"],
                        "why_simple": inv["description"],
                        "reason": f"Core financial growth for {age_cat} investor",
                        "risk_level": risk_level.replace("_", " ").title(),
                        "allocation_percentage": per_investment_percentage,
                        "amount_to_invest": finance_amount / num_fin_recommendations
                    }
                    result.append(rec)
            
            # Add hobby-based experience investments (split 35% equally among hobbies)
            valid_hobbies = [h for h in hobby_list if h in InvestmentTools.HOBBY_INVESTMENTS]
            if valid_hobbies:
                per_hobby_percentage = 35 // len(valid_hobbies)
                for hobby in valid_hobbies:
                    hobby_data = InvestmentTools.HOBBY_INVESTMENTS[hobby]
                    rec = {
                        "investment_type": hobby_data["type"],
                        "category": "Experience/Hobby",
                        "hobby": hobby.title(),
                        "allocation_percentage": per_hobby_percentage,
                        "why_simple": hobby_data["description"],
                        "reason": f"Invest in your passion: {hobby.title()}. Share 35% of savings equally among your hobbies",
                        "amount_to_invest": hobby_amount / len(valid_hobbies),
                        "is_hobby_investment": True
                    }
                    result.append(rec)
        else:
            # Default financial recommendations when no hobbies or no savings
            for inv in recommendations:
                rec = {
                    "investment_type": inv["type"],
                    "category": "Financial",
                    "return_range": inv["return"],
                    "why_simple": inv["description"],
                    "reason": f"Suitable for your age ({age}) and {age_cat} life stage",
                    "risk_level": risk_level.replace("_", " ").title(),
                    "age_group": age_cat,
                    "region": region,
                    "ethical_alignment": ethical_preference,
                    "allocation_percentage": 100 // len(recommendations),
                    "amount_to_invest": (available_savings * (100 // len(recommendations))) / 100
                }
                result.append(rec)
        
        return result

class InsightGenerator:
    """Generate friendly, jargon-free insights"""
    
    FRIENDLY_MESSAGES = {
        "good_savings": "🎉 Great job! You're saving money. Keep it up!",
        "tight_budget": "💡 Your expenses are close to your income. Let's find ways to cut back.",
        "overspending": "⚠️ You're spending more than you earn. We need to make changes.",
        "good_category": "✅ {category} spending looks healthy!",
        "high_category": "⚠️ {category} is taking a big chunk of your income.",
        "food_high": "🍽️ Food spending is high. Try meal planning or cooking at home.",
        "travel_high": "🚗 Travel costs are up. Consider carpooling or public transport.",
        "hobbies_high": "🎮 Hobbies are expensive. Maybe cut back on non-essentials.",
    }
    
    @staticmethod
    def generate_insights(financial_summary: dict, spending_patterns: list) -> list:
        """
        Generate human-readable insights
        """
        insights = []
        
        # Savings insight
        savings_rate = financial_summary.get("savings_percentage", 0)
        if savings_rate > 20:
            insights.append("🎉 Excellent! You're saving over 20% of your income.")
        elif savings_rate > 10:
            insights.append("✅ Good savings rate. You're on track!")
        elif savings_rate > 0:
            insights.append("💡 You're saving a little. Aim for 10-20%.")
        else:
            insights.append("⚠️ You're not saving. Let's cut expenses to free up money.")
        
        # Category insights
        for pattern in spending_patterns:
            if pattern["status"] == "critical":
                insights.append(f"🚨 {pattern['category'].title()} is too high ({pattern['percentage_of_income']:.0f}%). Cut back!")
            elif pattern["status"] == "warning":
                insights.append(f"⚠️ {pattern['category'].title()} is high ({pattern['percentage_of_income']:.0f}%). Consider reducing.")
        
        # Debt insight
        obligations = financial_summary.get("total_loans_emi", 0) + financial_summary.get("total_credit_usage", 0)
        if obligations > 0:
            obligation_pct = (obligations / financial_summary.get("total_income", 1)) * 100
            if obligation_pct > 40:
                insights.append("⚠️ Your loan/credit payments are high. Focus on paying them down.")
            elif obligation_pct > 20:
                insights.append("✅ Your debt is manageable. Good job!")
        
        return insights
    
    @staticmethod
    def generate_personalized_analysis(user: dict, financial_summary: dict, expenses: list, hobbies: list, currency: str = "$") -> str:
        """
        Generate highly personalized, hobby-aware financial analysis
        Based on actual expense data and hobbies
        """
        
        if not expenses:
            return f"👋 Welcome! Start by adding your income and expenses to get personalized analysis."
        
        # Calculate key metrics
        total_income = financial_summary.get("total_income", 0)
        total_expenses = financial_summary.get("total_expenses", 0)
        savings = financial_summary.get("savings", 0)
        savings_rate = (savings / total_income * 100) if total_income > 0 else 0
        
        # Categorize expenses
        expense_categories = {}
        for exp in expenses:
            cat = exp.get('category', 'Other')
            expense_categories[cat] = expense_categories.get(cat, 0) + exp.get('amount', 0)
        
        # Find highest and lowest expense categories
        if expense_categories:
            highest_cat = max(expense_categories, key=expense_categories.get)
            highest_amount = expense_categories[highest_cat]
            highest_pct = (highest_amount / total_income * 100) if total_income > 0 else 0
        else:
            highest_cat = "Other"
            highest_amount = 0
            highest_pct = 0
        
        # Build analysis
        analysis = f"""
## 💰 Your Personalized Financial Analysis

### 📊 Your Current Situation
- **Monthly Income**: {currency}{total_income:,.2f}
- **Total Expenses**: {currency}{total_expenses:,.2f}
- **Monthly Savings**: {currency}{savings:,.2f}
- **Savings Rate**: {savings_rate:.1f}%

### 🎯 Expense Breakdown
Your spending is concentrated in these areas:
"""
        
        # Add expense categories sorted by amount
        sorted_expenses = sorted(expense_categories.items(), key=lambda x: x[1], reverse=True)
        for cat, amount in sorted_expenses:
            pct = (amount / total_income * 100) if total_income > 0 else 0
            analysis += f"\n- **{cat.title()}**: {currency}{amount:,.2f} ({pct:.1f}% of income)"
        
        # Personalized observations
        analysis += f"\n\n### 🔍 What This Means For You\n"
        
        if highest_pct > 40:
            analysis += f"⚠️ **{highest_cat.title()} is your biggest expense** at {highest_pct:.1f}% of income. This is a priority area to review.\n"
        elif highest_pct > 25:
            analysis += f"📍 **{highest_cat.title()} is significant** at {highest_pct:.1f}% of income. Consider ways to optimize here.\n"
        
        if savings_rate >= 25:
            analysis += f"✅ **Excellent savings rate!** You're saving {savings_rate:.1f}% of your income. Keep up this momentum!\n"
        elif savings_rate >= 15:
            analysis += f"✅ **Good job saving!** You're putting away {savings_rate:.1f}% monthly. Try to push towards 20%.\n"
        elif savings_rate >= 5:
            analysis += f"💡 **You're saving something**, which is great ({savings_rate:.1f}%). The goal is to reach 15-20% of income.\n"
        else:
            analysis += f"⚠️ **Savings are tight** at only {savings_rate:.1f}% of income. Let's find opportunities to cut back.\n"
        
        # NEW: Money Habits Analysis
        analysis += f"\n### 💡 Your Money Habits Analysis\n\n"
        
        # Analyze spending patterns
        sorted_expenses = sorted(expense_categories.items(), key=lambda x: x[1], reverse=True)
        
        if len(sorted_expenses) >= 1:
            top_expense = sorted_expenses[0]
            analysis += f"**Biggest Spending Habit**: {top_expense[0].title()} ({currency}{top_expense[1]:,.2f}/month)\n"
            analysis += f"  This represents {(top_expense[1]/total_income*100):.1f}% of your monthly income.\n\n"
        
        if len(sorted_expenses) >= 2:
            second_expense = sorted_expenses[1]
            analysis += f"**Second Priority**: {second_expense[0].title()} ({currency}{second_expense[1]:,.2f}/month)\n"
            analysis += f"  Combined top 2 categories = {((top_expense[1]+second_expense[1])/total_income*100):.1f}% of income.\n\n"
        
        if len(sorted_expenses) >= 3:
            third_expense = sorted_expenses[2]
            analysis += f"**Third Largest**: {third_expense[0].title()} ({currency}{third_expense[1]:,.2f}/month)\n\n"
        
        # Analyze spending patterns and habits
        analysis += f"**Your Spending Pattern**: "
        essential_categories = ['housing', 'utilities', 'food', 'health', 'internet']
        essential_total = sum(amount for cat, amount in sorted_expenses if cat.lower() in essential_categories)
        discretionary_total = total_expenses - essential_total
        essential_pct = (essential_total / total_income * 100) if total_income > 0 else 0
        discretionary_pct = (discretionary_total / total_income * 100) if total_income > 0 else 0
        
        analysis += f"\n  - Essential Expenses: {currency}{essential_total:,.2f} ({essential_pct:.1f}% of income)\n"
        analysis += f"  - Discretionary Spending: {currency}{discretionary_total:,.2f} ({discretionary_pct:.1f}% of income)\n\n"
        
        if discretionary_pct > 30:
            analysis += f"⚠️ **Note**: Your discretionary spending ({discretionary_pct:.1f}%) is higher than typical (ideal: 20-25%). This is where you can save the most!\n"
        else:
            analysis += f"✅ **Good Balance**: Your discretionary spending ({discretionary_pct:.1f}%) is well-controlled.\n"
        
        analysis += "\n"
        
        # Hobby-specific recommendations
        if hobbies:
            analysis += f"\n### 🎯 Hobby-Based Opportunities\n"
            analysis += f"You mentioned these interests: {', '.join(hobbies)}\n\n"
            
            hobby_suggestions = {
                'travel': "Your travel hobby is awesome! Consider:\n  - Setting aside 10-15% of savings for a travel fund\n  - Researching budget-friendly destinations that match your ethical values\n  - Using your hobby investment to explore sustainable tourism",
                'gaming': "Gaming enthusiast! Ideas:\n  - Set a monthly gaming budget (10-15% of hobby allocation)\n  - Consider game subscriptions vs individual purchases\n  - Join gaming communities to share costs on group events",
                'fitness': "Fitness focus is great for health!\n  - Allocate 10-15% for gym membership or home equipment\n  - Look for budget workout alternatives (free YouTube, outdoor activities)\n  - Invest in one quality piece of equipment that'll last",
                'reading': "Bookworm here! Smart options:\n  - Library memberships are free or low-cost\n  - E-books are cheaper than physical books\n  - Reading community groups often share book costs",
                'cooking': "Love to cook? Consider:\n  - Meal planning saves 20-30% on groceries\n  - Buy quality knives/tools once, use them for years\n  - Dedicate 5-10% of hobby fund to cooking gear",
                'music': "Musical talent! Ideas:\n  - Invest 15% of hobby funds in lessons or quality instruments\n  - Join community orchestras/bands for affordable group experiences\n  - Online resources for learning are often free or cheap",
                'photography': "Photography passion!\n  - Start with smartphone, invest in quality camera gear over time\n  - Online courses are cheap, learning is free\n  - Sell photos to offset hobby costs",
                'art': "Creative spirit! Consider:\n  - Quality supplies last longer than cheap ones\n  - Many art forms (charcoal, pencil) are low-cost\n  - Community art classes are affordable and social",
                'yoga': "Yoga practice is awesome!\n  - Free YouTube classes vs gym memberships\n  - One good yoga mat + props, all you need initially\n  - Outdoor yoga (parks) is completely free",
                'sports': "Sports enthusiast!\n  - Community sports leagues often cheaper than private gyms\n  - Buy quality, used sports equipment\n  - Invest in one sport deeply vs many superficially",
                'dancing': "Dance is amazing!\n  - Group classes cheaper than private lessons\n  - Community centers often have dance programs\n  - Dedicate hobby fund to lessons, practice is free",
                'movies': "Movie buff!\n  - Streaming service bundle = better value\n  - Movie nights at home save money vs cinema\n  - Free streaming services available (with ads)",
            }
            
            shown_hobbies = 0
            for hobby in hobbies:
                hobby_lower = hobby.lower().strip()
                if hobby_lower in hobby_suggestions and shown_hobbies < 2:
                    analysis += f"\n**{hobby}**: {hobby_suggestions[hobby_lower]}\n"
                    shown_hobbies += 1
        
        # Specific action items based on data
        analysis += f"\n### 💰 Where You Can Cut Expenses\n\n"
        
        # Analyze each category and suggest cuts
        cutting_suggestions = {
            'food': "🍽️ **Food/Groceries** - Typical saving: 15-25%\n  • Meal plan weekly (prevents impulse buys)\n  • Buy generic brands instead of name brands\n  • Use grocery lists and avoid shopping hungry\n  • Cook at home instead of eating out (saves 50-70%)\n  • Buy in bulk for non-perishable items",
            'entertainment': "🎬 **Entertainment** - Typical saving: 20-40%\n  • Reduce paid streaming services (keep 1-2 max)\n  • Use free entertainment (libraries, free streaming with ads)\n  • Have game nights at home instead of going out\n  • Check for free community events in your area\n  • Set a monthly entertainment budget and stick to it",
            'transport': "🚗 **Transport/Travel** - Typical saving: 20-35%\n  • Use public transportation instead of driving\n  • Carpool with coworkers or friends\n  • Walk or bike for short distances\n  • Combine errands into one trip to save gas\n  • Review car insurance - shop around for better rates",
            'shopping': "🛍️ **Shopping/Discretionary** - Typical saving: 30-50%\n  • Wait 30 days before buying non-essentials\n  • Unsubscribe from marketing emails\n  • Use cashback and coupon apps\n  • Buy second-hand when possible\n  • Avoid impulse purchases in stores",
            'utilities': "💡 **Utilities** - Typical saving: 10-20%\n  • Use LED light bulbs (75% less energy)\n  • Adjust thermostat 2-3 degrees\n  • Unplug devices when not in use\n  • Take shorter showers\n  • Compare utility providers for better rates",
            'health': "🏥 **Health/Fitness** - Typical saving: 15-30%\n  • Cancel gym membership, use YouTube workouts (free)\n  • Buy generic medications instead of brands\n  • Preventive care is cheaper than emergency care\n  • Look for community fitness programs\n  • Walk or exercise outdoors for free",
        }
        
        # Add cutting suggestions for top categories
        for i, (cat, amount) in enumerate(sorted_expenses[:3]):
            cat_lower = cat.lower()
            for key in cutting_suggestions:
                if key in cat_lower:
                    analysis += f"{cutting_suggestions[key]}\n\n"
                    break
            else:
                # Generic suggestion if category doesn't match
                analysis += f"**{cat.title()}** - Review this {amount/total_income*100:.1f}% of your budget\n"
                analysis += f"  • Track where every dollar goes in this category\n"
                analysis += f"  • Look for subscriptions or recurring charges you've forgotten about\n"
                analysis += f"  • Compare your spending to industry averages\n"
                analysis += f"  • Set a monthly limit and challenge yourself to stay under it\n\n"
        
        # Calculate potential savings
        analysis += f"\n### 🎯 Potential Monthly Savings Breakdown\n\n"
        
        for i, (cat, amount) in enumerate(sorted_expenses[:3]):
            cat_lower = cat.lower()
            savings_percentage = 0
            
            # Set realistic savings for each category
            if 'food' in cat_lower:
                savings_percentage = 20
            elif 'entertainment' in cat_lower or 'shopping' in cat_lower:
                savings_percentage = 30
            elif 'transport' in cat_lower:
                savings_percentage = 25
            elif 'utilities' in cat_lower:
                savings_percentage = 15
            elif 'health' in cat_lower or 'fitness' in cat_lower:
                savings_percentage = 20
            else:
                savings_percentage = 15
            
            potential_saving = amount * (savings_percentage / 100)
            if potential_saving > 0:
                analysis += f"• **{cat.title()}**: Cut {savings_percentage}% = Save {currency}{potential_saving:,.2f}/month (= {currency}{potential_saving*12:,.2f}/year)\n"
        
        total_potential = sum(amount * 0.20 for _, amount in sorted_expenses[:3])
        analysis += f"\n**Total Potential Savings**: {currency}{total_potential:,.2f}/month = {currency}{total_potential*12:,.2f}/year\n"
        
        analysis += f"\n### ✅ Action Items (Starting This Week)\n\n"
        
        action_items = []
        
        # Action 1: Based on highest expense
        if highest_pct > 25:
            action_items.append(f"**Review {highest_cat.title()}**: You're spending {currency}{highest_amount:,.2f}/month here. Can you cut 10%? That's {currency}{highest_amount*0.1:,.2f} extra to save.")
        
        # Action 2: Based on savings rate
        if savings_rate < 10:
            action_items.append(f"**Find 5% in expenses**: Review all {len(expense_categories)} categories. Cut just 5% across the board = {currency}{total_expenses*0.05:,.2f} more monthly savings!")
        
        # Action 3: Based on hobbies
        if hobbies:
            action_items.append(f"**Allocate hobby funds**: Set aside {currency}{savings * 0.35:,.2f}/month (35% of savings) for {hobbies[0]} investments. Buy quality that lasts.")
        else:
            action_items.append(f"**Add hobbies**: What brings you joy? Track hobby expenses separately - it helps with smart allocation.")
        
        # Action 4: Based on income level
        action_items.append(f"**Build your {savings_rate:.0f}% savings rate to 15-20%**: Even {currency}{total_income*0.05:,.2f} extra monthly becomes {currency}{total_income*0.05*12:,.2f}/year!")
        
        for i, action in enumerate(action_items, 1):
            analysis += f"{i}. {action}\n"
        
        # Final encouragement
        analysis += f"\n### 💪 You've Got This!\n"
        analysis += f"The fact that you're tracking expenses means you're already winning. Every small optimization compounds over time. You're building a better financial future! 🎉"
        
        return analysis
