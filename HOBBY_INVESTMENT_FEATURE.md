# 💰 Hobby-Based Investment Recommendations Feature

## Overview
Users can now get **personalized investment recommendations** based on their hobbies, interests, and available savings. The system intelligently allocates 65% of savings to financial instruments and 35% to hobby/experience-based investments.

## Key Features

### 1. **Smart Allocation Strategy**
- **65% Financial Investments**: Long-term wealth growth through stocks, bonds, mutual funds
- **35% Hobby & Experience Fund**: Quality of life now through travel, hobbies, and interests

### 2. **Supported Hobbies**
The system recognizes and recommends investments for:
- **Photography** → Photography Equipment Fund
- **Music** → Music Production Fund
- **Gaming** → Gaming Tech Fund
- **Travel** → Travel Experience Fund
- **Fitness** → Fitness & Wellness Fund
- **Cooking** → Culinary Equipment Fund
- **Art** → Art & Creative Fund
- **Reading** → Knowledge & Books Fund
- **Sports** → Sports & Adventure Fund
- **Yoga** → Wellness & Yoga Fund
- **Dancing** → Dance & Performance Fund
- **Movies** → Entertainment Fund

### 3. **Two-Tab System**

#### Financial Investments Tab
Shows traditional investment options:
- Return ranges (e.g., "8-12%")
- Risk levels (Low, Medium, High)
- Allocation percentages
- Specific amount to invest
- Investment descriptions

#### Hobby Investments Tab
Shows hobby/experience-based allocations:
- Hobby category (e.g., Travel, Photography)
- Equipment or experience fund
- Allocation percentage
- Amount available for that hobby
- Usage guidance

## User Flow

1. **User enters hobbies** in the 🎯 Hobbies tab
   - Example: "Reading, Travel, Photography, Gaming"
   - Comma-separated format
   
2. **System analyzes savings**
   - Calculates monthly savings amount
   - Determines available funds for investment
   
3. **AI generates recommendations**
   - 65% allocated to financial instruments based on age/region/ethics
   - 35% allocated to user's hobbies based on interests
   
4. **User views recommendations** in the 💰 Investments tab
   - See financial growth investments
   - See hobby-specific investment opportunities
   - Total savings amount displayed

## Technical Implementation

### Backend Changes

**src/tools/finance_tools.py**
- Added `HOBBY_INVESTMENTS` dictionary with 12 hobby types
- Updated `recommend_investments()` method to accept hobbies parameter
- Implemented smart allocation logic (65/35 split)

**src/expensewise_service.py**
- Updated `get_investment_recommendations()` to pass hobbies to investment tool

**app.py**
- New endpoint: `GET /api/investments`
- Returns categorized financial and hobby investments
- Includes allocation summary and total savings

### Frontend Changes

**templates/dashboard.html**
- New tab button: 💰 Investments
- New investment recommendations tab with:
  - Allocation summary card (purple gradient)
  - Savings amount display
  - Financial investments grid
  - Hobby investments grid
  - Refresh button for recommendations

**JavaScript Functions**
- `loadInvestments()` - Fetches and displays recommendations
- Responsive grid layout for investment cards
- Currency formatting based on user's region

## Example Output

### For a user earning $3,500/month with $400 savings and hobbies: "Travel, Gaming, Photography"

**Financial Investments (65% = $260)**
- Balanced Mutual Fund: $87 (8-12% return)
- Index Funds: $87 (10-15% return)
- Corporate Bonds: $86 (7-10% return)

**Hobby Investments (35% = $140)**
- Travel Experience Fund: $47 (for travel hobby)
- Gaming Tech Fund: $47 (for gaming hobby)
- Photography Equipment Fund: $46 (for photography hobby)

## Benefits

✅ **Balanced Approach**: Save for future AND enjoy life now
✅ **Personalized**: Recommendations based on actual hobbies
✅ **Data-Driven**: Uses real savings amount and user profile
✅ **Clear Allocation**: Shows exactly where money goes
✅ **Actionable**: Specific amounts and investment types
✅ **Regional Support**: Works with all currencies

## How to Use

1. Go to the **🎯 Hobbies** tab
2. Enter your hobbies (e.g., "Travel, Photography, Gaming")
3. Click **Save Hobbies**
4. Go to the **💰 Investments** tab
5. Click **Refresh Recommendations** to see your personalized allocations
6. Review both financial and hobby-based investment options

## Future Enhancements

- [ ] Investment tracking dashboard
- [ ] Hobby spending vs. recommendation comparison
- [ ] ROI tracking for hobby investments
- [ ] Seasonal hobby recommendations
- [ ] AI tips for hobby-specific investments
- [ ] Integration with real investment platforms
- [ ] Budget vs. actual hobby spending analytics

## API Reference

### GET /api/investments
**Response:**
```json
{
  "success": true,
  "total_savings": 400.00,
  "financial_investments": [
    {
      "investment_type": "Balanced Mutual Fund",
      "category": "Financial",
      "return_range": "8-12%",
      "allocation_percentage": 22,
      "amount_to_invest": 86.67
    }
  ],
  "hobby_investments": [
    {
      "investment_type": "Travel Experience Fund",
      "category": "Experience/Hobby",
      "hobby": "Travel",
      "allocation_percentage": 35,
      "amount_to_invest": 140.00,
      "is_hobby_investment": true
    }
  ],
  "hobbies": ["Travel", "Gaming", "Photography"],
  "allocation_summary": {
    "financial_allocation": "65%",
    "hobby_allocation": "35%",
    "message": "Invest 65% in financial instruments for long-term growth, 35% in hobbies/experiences for quality of life"
  }
}
```

## Testing the Feature

1. **Register** with hobbies: "Travel, Gaming, Photography"
2. **Add Income**: $3000/month
3. **Add Expenses**: Various categories (total ~$2500)
4. **View Savings**: Should show ~$500
5. **Go to Investments tab**
6. **Verify**:
   - Financial investments show ~$325 total
   - Hobby investments show ~$175 total
   - Each hobby gets proportional allocation

---

**Version**: 1.0  
**Status**: ✅ Active  
**Last Updated**: January 2026
