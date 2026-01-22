# ExpenseWise Web UI Structure

## Page Hierarchy

```
ExpenseWise Website
├── Home Page (/)
│   ├── Navigation Bar
│   │   ├── Logo: 💰 ExpenseWise
│   │   ├── Links: Home, Get Started
│   │   └── Responsive Mobile Menu
│   ├── Hero Section
│   │   ├── Headline: Your AI-Powered Financial Companion
│   │   ├── Subheading: Get personalized insights...
│   │   └── CTA Button: "Start Your Financial Journey"
│   ├── Features Section
│   │   ├── 📊 Financial Analysis
│   │   ├── 🔍 Spending Patterns
│   │   ├── 💼 Investment Advice
│   │   ├── 🎯 Action Plans
│   │   ├── 🎨 Smart UI Design
│   │   └── 🔒 Secure & Private
│   ├── How It Works Section
│   │   ├── Step 1: Register
│   │   ├── Step 2: Add Financial Data
│   │   ├── Step 3: Get AI Analysis
│   │   └── Step 4: Take Action
│   └── Footer
│
├── Registration Page (/register)
│   ├── Navigation Bar
│   ├── Registration Card
│   │   ├── Heading: Create Your ExpenseWise Account
│   │   ├── Form Fields
│   │   │   ├── Full Name (text input)
│   │   │   ├── Email Address (email input)
│   │   │   ├── Age (number input)
│   │   │   ├── Region/Country (select dropdown)
│   │   │   └── Investment Ethics Preference (select dropdown)
│   │   ├── Submit Button: "Create Account"
│   │   ├── Login Link: "Already have an account?"
│   │   └── Status Messages
│   └── Footer
│
└── Dashboard Page (/dashboard)
    ├── Navigation Bar (with Logout button)
    ├── Dashboard Header
    │   ├── Heading: Welcome, [Name]! 👋
    │   └── Subheading: Your Financial Dashboard
    ├── Tab Navigation
    │   ├── 💵 Income
    │   ├── 📊 Expenses
    │   ├── 🏦 Loans
    │   ├── 💳 Credit Cards
    │   ├── 🤖 AI Analysis
    │   └── 🎨 UI Recommendations
    │
    ├── Tab 1: Income Management
    │   ├── Form Card
    │   │   ├── Monthly Salary Input
    │   │   ├── Annual Bonus Input
    │   │   ├── Other Income Input
    │   │   └── Submit Button: "Add Income"
    │   └── Income Display
    │       ├── Monthly Salary: $X
    │       ├── Bonus: $X
    │       ├── Other Income: $X
    │       └── Total Income: $X
    │
    ├── Tab 2: Expense Tracking
    │   ├── Form Card
    │   │   ├── Description Input
    │   │   ├── Amount Input
    │   │   ├── Category Dropdown
    │   │   │   ├── Food
    │   │   │   ├── Transportation
    │   │   │   ├── Entertainment
    │   │   │   ├── Utilities
    │   │   │   ├── Healthcare
    │   │   │   ├── Shopping
    │   │   │   └── Other
    │   │   └── Submit Button: "Add Expense"
    │   └── Expenses Display
    │       └── List of Recent Expenses
    │
    ├── Tab 3: Loan Management
    │   ├── Form Card
    │   │   ├── Loan Type Dropdown
    │   │   │   ├── Home Loan
    │   │   │   ├── Car Loan
    │   │   │   ├── Personal Loan
    │   │   │   ├── Student Loan
    │   │   │   └── Other
    │   │   ├── Principal Amount Input
    │   │   ├── Monthly EMI Input
    │   │   ├── Months Remaining Input
    │   │   └── Submit Button: "Add Loan"
    │   └── Loans Display
    │       └── List of Active Loans
    │
    ├── Tab 4: Credit Card Management
    │   ├── Form Card
    │   │   ├── Card Name Input
    │   │   ├── Credit Limit Input
    │   │   ├── Current Usage Input
    │   │   ├── Interest Rate Input
    │   │   └── Submit Button: "Add Card"
    │   └── Cards Display
    │       └── List of Credit Cards
    │
    ├── Tab 5: AI Financial Analysis
    │   ├── Button: "Run AI Analysis"
    │   └── Analysis Display
    │       └── [Results from all 4 AI agents]
    │
    ├── Tab 6: Dashboard UI Recommendations (NEW)
    │   ├── Button: "Get UI Recommendations"
    │   └── Recommendations Display
    │       └── [Suggestions from UI Designer Agent]
    │
    └── Footer
```

## Color Scheme

```
Primary Colors:
  - Indigo (#4f46e5) - Main brand color
  - Green (#10b981) - Success states
  - Red (#ef4444) - Danger/Error states
  - Yellow (#f59e0b) - Warning states

Neutral Colors:
  - Light Background (#f9fafb)
  - Dark Text (#1f2937)
  - Border (#e5e7eb)
  - White - Cards and backgrounds
```

## Responsive Breakpoints

```
Mobile First:
  - Mobile: 0px - 767px (single column)
  - Tablet: 768px - 1023px (2 columns)
  - Desktop: 1024px+ (3+ columns)

Grid Layouts:
  - Features: 1 column → 3 columns
  - Form Row: 1 column → 2 columns
  - Navigation: Stacked → Horizontal
```

## Component Specifications

### Navbar
```
Height: 60px
Background: White
Shadow: Light shadow
Content: Logo (left), Nav Links (right)
Mobile: Hamburger menu toggle
```

### Hero Section
```
Height: 400px
Background: Gradient (Indigo → Indigo-600)
Text: White
CTA Button: White background, Indigo text
Padding: 5rem vertical
```

### Feature Card
```
Width: 300px (min)
Padding: 2rem
Background: White
Border Radius: 8px
Shadow: Light (hover: elevated)
Transition: 0.3s smooth
Emoji: Large text (3rem)
```

### Form
```
Width: 100% (max 500px on desktop)
Background: White
Padding: 2.5rem
Border Radius: 8px
Shadow: Large
Input Height: 40px
Border: 1px solid #e5e7eb
Focus: Border indigo, box shadow indigo-100
```

### Tabs
```
Button Width: flex (100/num_tabs)
Min Width: 150px
Height: 44px
Border Bottom: 3px
Active: Indigo border and text
Hover: Indigo text
Transition: 0.3s smooth
```

### Dashboard
```
Width: 100%
Background: White
Container Max Width: 1200px
Padding: 2rem
Border Radius: 8px
Shadow: Large
```

## Typography

```
Font Family: System fonts (-apple-system, Segoe UI, etc.)

Heading 1: 2.5rem bold (Hero)
Heading 2: 2rem bold (Section titles)
Heading 3: 1.3rem bold (Card titles)

Body: 1rem normal
Label: 0.95rem medium
Small: 0.875rem

Line Height: 1.6 (body), 1.2 (headings)
```

## Spacing

```
Base Unit: 1rem (16px)

Common Spacings:
  - 0.5rem (8px)
  - 1rem (16px)
  - 1.5rem (24px)
  - 2rem (32px)
  - 3rem (48px)
  - 4rem (64px)

Grid Gap: 2rem
Form Gap: 1rem
Tab Padding: 1rem
```

## Interactive Elements

### Buttons
```
Primary Button:
  - Background: Indigo
  - Text: White
  - Padding: 0.75rem 1.5rem
  - Border Radius: 4px
  - Hover: Darker indigo
  - Transition: 0.3s

Secondary Button:
  - Background: Transparent
  - Border: 1px solid
  - Hover: Background color

CTA Button:
  - Background: White
  - Text: Indigo
  - Padding: 1rem 2rem
  - Hover: Lift up 2px
```

### Input Fields
```
Border: 1px solid #e5e7eb
Border Radius: 4px
Padding: 0.75rem
Focus: Border indigo, shadow indigo-100
Font Size: 1rem
Width: 100%
Transition: 0.3s
```

### Messages
```
Success:
  - Background: #d1fae5 (light green)
  - Text: #065f46 (dark green)
  - Border: 1px #a7f3d0

Error:
  - Background: #fee2e2 (light red)
  - Text: #991b1b (dark red)
  - Border: 1px #fca5a5

Padding: 1rem
Border Radius: 4px
```

## Animations

```
Smooth Transition: 0.3s ease
Hover Effects: translateY(-5px), box-shadow
Loading Spin: 0.8s linear infinite

Keyframes:
  @keyframes spin {
    to { transform: rotate(360deg); }
  }
```

## Accessibility

```
✓ Semantic HTML (nav, main, footer, form)
✓ Proper Label Associations
✓ Input Type Validation (email, number, etc.)
✓ Color Contrast: WCAG AA compliant
✓ Focus States: Visible outline
✓ Alt Text: For all meaningful images
✓ Keyboard Navigation: Tab order logical
```

## Performance Optimization

```
✓ CSS: Minimal, well-organized
✓ JavaScript: No heavy frameworks (vanilla JS)
✓ Images: Emoji for icons (no image files)
✓ Fonts: System fonts (no downloads)
✓ Bundle Size: < 200KB total

Load Time Target: < 2 seconds
Lighthouse Score Target: 90+
```

## Browser Support

```
✓ Chrome (latest)
✓ Firefox (latest)
✓ Safari (latest)
✓ Edge (latest)
✓ Mobile browsers (iOS Safari, Chrome Mobile)
```

---

**Design Notes:**
- Mobile-first responsive design
- Accessibility compliant
- Performance optimized
- User-friendly interface
- Professional aesthetic
- AI-powered recommendations
