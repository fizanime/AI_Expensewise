# 🧪 Testing Guide - Hobby-Based Investment Recommendations

## Quick Start Testing

### Step 1: Start the Flask Server
```bash
cd f:\AI_Expensewise
.\.venv\Scripts\python.exe app.py
```
Server runs at: `http://localhost:5000`

### Step 2: Register a Test User
1. Go to `http://localhost:5000`
2. Click "Register"
3. Fill in details:
   - **Name**: John Travel Enthusiast
   - **Email**: traveler@test.com
   - **Age**: 30
   - **Region**: US (or India, UK, etc.)
   - **Ethical Preference**: Mixed
4. Click "Register"

### Step 3: Add Financial Data
#### Add Income
- Monthly Salary: **3000**
- Annual Bonus: **6000** (Monthly equiv: 500)
- Other Income: **0**
- Total: **3500/month**

#### Add Expenses
- Food: $300
- Transportation: $200
- Entertainment: $250
- Utilities: $150
- Healthcare: $100
- Shopping: $250
- Other: $500
- **Total: ~$1750/month**

**Expected Savings**: ~$1750/month

#### Add Hobbies
Go to **🎯 Hobbies** tab:
1. Enter: `Travel, Photography, Gaming, Fitness`
2. Click "Save Hobbies"
3. Verify hobbies display in colored pills

### Step 4: Test Investment Recommendations
1. Click **💰 Investments** tab
2. You should see:

```
📈 Smart Allocation Strategy
├── 65% Financial Investments
└── 35% Hobby & Experience Fund

Available to Invest This Month
└── $1750.00

📊 Financial Growth Investments (65%)
├── Card 1: Balanced Mutual Fund
├── Card 2: Index Funds
└── Card 3: Corporate Bonds

🎯 Your Hobbies & Interests Investments (35%)
├── Card 1: TRAVEL - Travel Experience Fund
├── Card 2: PHOTOGRAPHY - Photography Equipment Fund
├── Card 3: GAMING - Gaming Tech Fund
└── Card 4: FITNESS - Fitness & Wellness Fund
```

## Verification Checklist

### Backend Tests

#### 1. Service Layer - Hobbies Initialization
```python
python
>>> from src.expensewise_service import ExpensewiseService
>>> service = ExpensewiseService()
>>> result = service.register_user("Test User", "test@test.com", 30, "US", "mixed")
>>> user_id = result["user_id"]
>>> user = service.get_user(user_id)
>>> print(user.get('hobbies'))  # Should print: ""
>>> 
>>> # Save hobbies
>>> service.save_hobbies(user_id, "Travel, Photography")
>>> print(service.get_hobbies(user_id))  # Should print: "Travel, Photography"
```

Expected Output:
```
✅ Hobbies field initialized as empty string
✅ Hobbies saved successfully
✅ Hobbies retrieved correctly
```

#### 2. Investment Tool - Hobby Mapping
```python
>>> from src.tools.finance_tools import InvestmentTools
>>> 
>>> # Test hobby recognition
>>> hobbies = "travel, photography, gaming"
>>> recommendations = InvestmentTools.recommend_investments(
...     age=30,
...     region="US",
...     ethical_preference="mixed",
...     available_savings=1750,
...     hobbies=hobbies
... )
>>> 
>>> # Verify output structure
>>> financial = [r for r in recommendations if r.get('category') == 'Financial']
>>> hobbies_inv = [r for r in recommendations if r.get('category') == 'Experience/Hobby']
>>> 
>>> print(f"Financial investments: {len(financial)}")
>>> print(f"Hobby investments: {len(hobbies_inv)}")
```

Expected Output:
```
Financial investments: 3
Hobby investments: 3
```

#### 3. Service Layer - Complete Recommendations
```python
>>> # Add income and expenses
>>> service.add_income(user_id, 3000, 500, 0)
>>> service.add_expense(user_id, 300, "food", "groceries")
>>> service.add_expense(user_id, 200, "travel", "taxi")
>>> # ... add more expenses
>>> 
>>> recommendations = service.get_investment_recommendations(user_id)
>>> 
>>> for rec in recommendations[:3]:
...     print(f"{rec['investment_type']}: ${rec['amount_to_invest']:.2f}")
```

Expected Output:
```
Balanced Mutual Fund: $381.67
Index Funds: $381.67
Corporate Bonds: $381.67
```

### API Tests

#### 1. Get Investments Endpoint
```bash
# Make HTTP GET request
curl -X GET http://localhost:5000/api/investments \
  -H "Cookie: session=YOUR_SESSION_COOKIE"

# Or use browser DevTools Console:
fetch('/api/investments').then(r => r.json()).then(d => console.log(d))
```

Expected Response:
```json
{
  "success": true,
  "total_savings": 1750.00,
  "financial_investments": [
    {
      "investment_type": "Balanced Mutual Fund",
      "category": "Financial",
      "return_range": "8-12%",
      "allocation_percentage": 22,
      "amount_to_invest": 381.67
    }
  ],
  "hobby_investments": [
    {
      "investment_type": "Travel Experience Fund",
      "category": "Experience/Hobby",
      "hobby": "Travel",
      "allocation_percentage": 25,
      "amount_to_invest": 612.50,
      "is_hobby_investment": true
    }
  ],
  "hobbies": ["Travel", "Photography", "Gaming", "Fitness"],
  "allocation_summary": {
    "financial_allocation": "65%",
    "hobby_allocation": "35%"
  }
}
```

### Frontend Tests

#### 1. Tab Navigation
- [ ] Click "💰 Investments" tab
- [ ] Tab content loads
- [ ] No console errors

#### 2. Allocation Display
- [ ] Allocation strategy card shows (purple background)
- [ ] "65% Financial | 35% Hobby" text visible
- [ ] Savings amount displays correctly

#### 3. Financial Investments Grid
- [ ] 3 cards display (Balanced Fund, Index Funds, Bonds)
- [ ] Blue left border on each card
- [ ] Return ranges show (8-12%, 10-15%, 7-10%)
- [ ] Amounts display with currency symbol
- [ ] Allocation percentages sum to ~66%

#### 4. Hobby Investments Grid
- [ ] Cards display for each hobby
- [ ] Red left border on each card
- [ ] Emoji + HOBBY_NAME format (e.g., "🎯 TRAVEL")
- [ ] Amounts display
- [ ] No cards if no hobbies entered

#### 5. Responsive Design
- [ ] Desktop: Multiple columns
- [ ] Tablet: 2 columns (resize browser)
- [ ] Mobile: 1 column (set viewport to 375px)

#### 6. Refresh Functionality
- [ ] Click "Refresh Recommendations" button
- [ ] Data reloads
- [ ] No page reload needed

### Edge Cases

#### Test 1: User with No Hobbies
```
1. Register user
2. DON'T add hobbies
3. Go to Investments tab
4. Should show:
   - Financial investments
   - Message: "Add hobbies to see hobby-based recommendations"
```

#### Test 2: User with Very Low Savings
```
1. Add income: $1000
2. Add expenses: $950
3. Savings: $50
4. Add hobbies: Travel, Gaming
5. Go to Investments
6. Financial: ~$32.50
7. Hobbies: ~$17.50 (split between 2)
```

#### Test 3: Multiple Hobbies (max test)
```
1. Add hobbies: "Travel, Photography, Gaming, Fitness, Music, Cooking, Art, Reading, Sports, Yoga, Dancing, Movies"
2. Save
3. Go to Investments
4. All 12 hobby types should show cards
5. Each gets equal allocation of the 35%
```

#### Test 4: Unrecognized Hobbies
```
1. Add hobbies: "XYZ, Travel, ABC, Gaming"
2. Save
3. Go to Investments
4. Should show:
   - Travel Experience Fund (recognized)
   - Gaming Tech Fund (recognized)
   - NO cards for XYZ and ABC
```

#### Test 5: Region-Specific Currency
```
Test each region:
1. US → $ symbol
2. India → ₹ symbol
3. UK → £ symbol
4. Europe → € symbol
5. Canada → C$ symbol
6. Australia → A$ symbol
7. Japan → ¥ symbol

Verify amounts show correct currency.
```

## Performance Tests

### Load Time Test
```javascript
// Browser console
console.time('investments');
await fetch('/api/investments').then(r => r.json());
console.timeEnd('investments');

// Should show: investments: 150-300ms
```

### Response Size Test
```javascript
// Browser console
fetch('/api/investments')
  .then(r => r.blob())
  .then(b => console.log('Size:', b.size, 'bytes'))

// Should show: ~2-3 KB
```

### Rendering Speed Test
```javascript
// Browser console
console.time('render');
loadInvestments();
console.timeEnd('render');

// Should show: render: 50-150ms
```

## Security Tests

### 1. Authentication Check
```
1. Open browser DevTools
2. Copy session cookie
3. Delete cookie
4. Try to load investments
5. Should see: "User not authenticated" error (401)
```

### 2. SQL Injection Test
```
1. Go to Hobbies tab
2. Try to enter: "Travel'; DROP TABLE users; --"
3. Save
4. Should save as-is (escaped)
5. Go to Investments - should still work
```

### 3. XSS Test
```
1. Go to Hobbies tab
2. Try: "<script>alert('XSS')</script>"
3. Save
4. Should NOT execute script
5. Display as text
```

## Troubleshooting

### Issue: 404 on /api/investments
**Solution**: Restart Flask server

### Issue: Hobbies don't appear in Investments
**Solution**: 
1. Check browser console for errors
2. Verify hobbies were saved to /api/hobbies
3. Ensure hobbies match recognized types (case-insensitive)

### Issue: Amounts don't add up
**Solution**: Check the math:
- Savings × 0.65 ÷ 3 = Each financial investment
- Savings × 0.35 ÷ hobby_count = Each hobby investment

### Issue: Wrong currency displayed
**Solution**:
1. Check region selected during registration
2. View source to verify currency_symbols mapping

## Browser Compatibility

Test on:
- [ ] Chrome 90+
- [ ] Firefox 88+
- [ ] Safari 14+
- [ ] Edge 90+
- [ ] Mobile Chrome
- [ ] Mobile Safari

## Success Criteria

✅ All 3 financial investments display
✅ All matched hobby investments display
✅ Allocation percentages correct (65/35)
✅ Amounts calculated correctly
✅ Currency shows for user's region
✅ Responsive layout works
✅ No console errors
✅ Session authentication works
✅ Data persists on refresh
✅ Performance < 500ms

---

**Testing Status**: Ready
**Date**: January 2026
**Version**: 1.0
