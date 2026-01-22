


# ExpenseWise Web App - Troubleshooting Guide

## 🔧 Common Issues & Solutions

### Installation Issues

#### 1. "ModuleNotFoundError: No module named 'flask'"
**Problem**: Flask is not installed
**Solutions**:
```bash
# Install all dependencies
pip install -r requirements.txt

# Or install Flask specifically
pip install flask==3.0.0

# Verify installation
python -c "import flask; print(flask.__version__)"
```

#### 2. "pip: command not found" or "pip is not recognized"
**Problem**: Python/pip not in system PATH
**Solutions**:
```bash
# Use python -m pip instead
python -m pip install -r requirements.txt

# Or use python3
python3 -m pip install -r requirements.txt

# Check Python installation
python --version
```

#### 3. Permission Denied Error
**Problem**: Insufficient permissions to install
**Solutions**:
```bash
# Use --user flag
pip install --user -r requirements.txt

# Or use virtual environment (recommended)
python -m venv venv
# Windows
venv\Scripts\activate
# Mac/Linux
source venv/bin/activate
pip install -r requirements.txt
```

---

### Running the Application

#### 4. "OPENAI_API_KEY not found" or API Key Error
**Problem**: Missing or invalid OpenAI API key
**Solutions**:
1. Create `.env` file in project root:
   ```bash
   copy .env.example .env  # Windows
   cp .env.example .env    # Mac/Linux
   ```

2. Edit `.env` and add your API key:
   ```
   OPENAI_API_KEY=sk-proj-your-actual-key-here
   ```

3. Verify the key is correct:
   - Go to https://platform.openai.com/api-keys
   - Copy entire key (including `sk-proj-` prefix)
   - Paste into `.env`

4. Restart the application after editing `.env`

#### 5. "Address already in use" or Port 5000 Error
**Problem**: Port 5000 is already in use by another application
**Solutions**:

**Option 1: Kill the process using port 5000**
```bash
# Windows (PowerShell as Admin)
Get-Process -Id (Get-NetTCPConnection -LocalPort 5000).OwningProcess | Stop-Process -Force

# Mac/Linux
lsof -ti:5000 | xargs kill -9
```

**Option 2: Use a different port**
Edit `app.py` (last line):
```python
if __name__ == '__main__':
    app.run(debug=True, port=5001)  # Change 5000 to 5001, 8000, etc.
```
Then access: `http://localhost:5001`

**Option 3: Wait and try again**
The port might be released after a few minutes

#### 6. "Cannot find module 'src'"
**Problem**: Working directory is wrong or Python path is incorrect
**Solutions**:
```bash
# Make sure you're in the project root directory
cd f:\AI_Expensewise

# Verify the directory structure
dir  # Windows
ls   # Mac/Linux

# Run from project root
python app.py

# Not from subdirectory like:
cd templates
python app.py  # ❌ Wrong!
```

---

### Web Interface Issues

#### 7. "Page not loading" or "Connection refused"
**Problem**: Flask server is not running
**Solutions**:
1. Check if you see this in terminal:
   ```
   * Running on http://127.0.0.1:5000
   ```

2. If not, start the server:
   ```bash
   python app.py
   ```

3. Try accessing the URL in browser:
   - `http://localhost:5000`
   - `http://127.0.0.1:5000`
   - `http://[your-ip]:5000`

#### 8. "Blank page" or "Page not found" (404)
**Problem**: Template files are missing or path is wrong
**Solutions**:
```bash
# Verify templates directory exists
# f:\AI_Expensewise\templates\

# Verify these files exist:
# - base.html
# - index.html
# - register.html
# - dashboard.html

# Check file names (case-sensitive on Mac/Linux)
dir templates  # Windows
ls templates   # Mac/Linux
```

#### 9. "Styling not loading" (unstyled page)
**Problem**: CSS file is missing or path is wrong
**Solutions**:
1. Verify CSS file exists:
   ```
   f:\AI_Expensewise\static\css\style.css
   ```

2. Check Flask serving static files:
   - Inspect Element (F12) → Network tab
   - Look for `style.css` request
   - Should be 200 OK (not 404)

3. Browser cache issue:
   ```
   Hard refresh: Ctrl+Shift+R (Windows) or Cmd+Shift+R (Mac)
   ```

#### 10. "Forms not submitting" or "Data not saving"
**Problem**: JavaScript errors or API endpoint issues
**Solutions**:
1. Check browser console for errors:
   - Press F12 (Developer Tools)
   - Click "Console" tab
   - Look for red error messages

2. Check if API is responding:
   - Open browser console
   - Try: `fetch('/api/income')`
   - Should return data

3. Common error: "Not authenticated"
   - Make sure you've registered first
   - Check if session cookie exists
   - Try logging out and back in

---

### AI Analysis Issues

#### 11. "AI Analysis returns empty or error"
**Problem**: OpenAI API key invalid or rate limited
**Solutions**:
1. Verify API key:
   ```bash
   # In Python shell
   python
   >>> import os
   >>> from dotenv import load_dotenv
   >>> load_dotenv()
   >>> print(os.getenv('OPENAI_API_KEY'))
   ```

2. Check API key validity:
   - Go to https://platform.openai.com/api-keys
   - Verify key is active (not revoked)
   - Check usage: https://platform.openai.com/account/billing/overview

3. Rate limiting:
   - Wait a few minutes and try again
   - Check OpenAI status page
   - Consider upgrading account

4. Check error message:
   - Open browser console (F12)
   - Look for detailed error from API
   - Screenshot and search online for solution

#### 12. "CrewAI or LangChain import errors"
**Problem**: Installed version incompatibility
**Solutions**:
```bash
# Reinstall exact versions from requirements.txt
pip uninstall crewai langchain langchain-openai -y
pip install -r requirements.txt

# Verify installation
python -c "from crewai import Agent; print('CrewAI OK')"
python -c "from langchain_openai import ChatOpenAI; print('LangChain OK')"
```

---

### Registration Issues

#### 13. "Registration form not working"
**Problem**: Form submission fails silently
**Solutions**:
1. Check browser console (F12 → Console tab)
2. Verify all fields are filled:
   - Name (required)
   - Email (required, valid format)
   - Age (required, 18-120)
   - Region (required)
   - Ethics (required)

3. Try in different browser or incognito mode
4. Clear browser cache and cookies
5. Hard refresh page (Ctrl+Shift+R)

#### 14. "After registration, can't access dashboard"
**Problem**: Session not created or cookies disabled
**Solutions**:
1. Enable cookies in browser:
   - Settings → Privacy → Cookies
   - Allow cookies for localhost:5000

2. Check if user was created:
   - Go back to register page
   - Try registering with different email
   - Check browser console for errors

3. Try different browser
4. Restart Flask server

---

### Database Issues

#### 15. "Data disappears after refresh"
**Problem**: Using in-memory storage (not persistent)
**Solutions**:
- This is expected with current setup
- For persistence, implement database:
  ```bash
  # Future: Switch to PostgreSQL or SQLite
  pip install flask-sqlalchemy
  ```
- Document what's needed:
  - See `WEB_APP_README.md` for future enhancements

---

### Performance Issues

#### 16. "Page is slow" or "AI Analysis takes long time"
**Problem**: API latency or heavy processing
**Solutions**:
1. OpenAI API latency:
   - Check network speed: `speedtest.net`
   - Verify API key not rate limited
   - Consider using cheaper model or cache

2. Browser performance:
   - Check Task Manager (Windows) or Activity Monitor (Mac)
   - Close other tabs/applications
   - Clear browser cache

3. Flask development server:
   - Not optimized for production
   - Consider using production server:
     ```bash
     pip install gunicorn
     gunicorn -w 4 -b 0.0.0.0:5000 app:app
     ```

---

### Browser-Specific Issues

#### 17. "Works in Chrome but not in Firefox/Safari"
**Problem**: Browser compatibility or cookie settings
**Solutions**:
1. Clear browser cache and cookies
2. Disable browser extensions
3. Try incognito/private mode
4. Update browser to latest version
5. Check browser console for specific errors

#### 18. "Mobile browser issues"
**Problem**: Responsive design not working
**Solutions**:
1. Hard refresh: Pull-down refresh (mobile Safari)
2. Clear app data in browser settings
3. Test in different mobile browser
4. Check viewport meta tag is in HTML (should be in base.html)

---

### Advanced Troubleshooting

#### 19. Debug Mode Issues
**To enable detailed logging**:

1. Edit `app.py`:
   ```python
   app = Flask(__name__, template_folder='templates', static_folder='static')
   app.debug = True  # Enable debug mode
   ```

2. Check logs:
   - Terminal will show all requests
   - Flask will reload on file changes
   - Error details will be displayed

#### 20. Environment Variables Not Loading
**Problem**: `.env` file not being read
**Solutions**:
1. Verify `.env` file location:
   ```
   f:\AI_Expensewise\.env
   ```
   (In root directory, not in src/)

2. Verify format:
   ```
   OPENAI_API_KEY=sk-proj-...
   SECRET_KEY=your-secret
   FLASK_ENV=development
   ```
   (No quotes needed, one per line)

3. Verify `python-dotenv` is installed:
   ```bash
   pip install python-dotenv
   ```

4. Force reload in Python:
   ```bash
   # Restart Flask server
   # Press Ctrl+C to stop
   # Run `python app.py` again
   ```

---

## 📋 Diagnostic Checklist

Before contacting support, verify:

- [ ] All files exist in correct directories
- [ ] All dependencies installed (`pip list | grep flask`)
- [ ] `.env` file created with valid OpenAI API key
- [ ] Flask server running (see terminal message)
- [ ] Accessing correct URL (`http://localhost:5000`)
- [ ] Browser cookies enabled
- [ ] No port conflicts
- [ ] No firewall blocking port 5000
- [ ] Python version is 3.8+ (`python --version`)
- [ ] Browser console has no errors (F12 → Console)

---

## 🆘 Getting Help

### If Issue Persists:

1. **Check Documentation**:
   - `QUICK_START_WEB.md` - Setup issues
   - `WEB_APP_README.md` - Feature documentation
   - `WEB_APP_IMPLEMENTATION.md` - Technical details

2. **Look at Error Messages**:
   - Terminal: Python errors
   - Browser Console (F12): JavaScript errors
   - Network Tab: API errors

3. **Enable Debug Mode**:
   - Add `DEBUG=True` in `.env`
   - Restart Flask
   - Check detailed error messages

4. **Try Minimal Test**:
   ```python
   # Create test.py
   from flask import Flask
   app = Flask(__name__)
   
   @app.route('/')
   def hello():
       return 'Flask works!'
   
   if __name__ == '__main__':
       app.run(debug=True)
   ```
   Run: `python test.py`
   If this works, issue is in ExpenseWise code

5. **Check System Resources**:
   ```bash
   # See running processes
   # Windows (PowerShell)
   Get-Process | Where-Object {$_.ProcessName -like "*python*"}
   
   # Mac/Linux
   ps aux | grep python
   ```

---

## 📊 Quick Reference

| Issue | Quick Fix |
|-------|-----------|
| Port in use | `app.run(debug=True, port=5001)` |
| No modules | `pip install -r requirements.txt` |
| No API key | Create `.env` with `OPENAI_API_KEY=...` |
| Page not loading | `python app.py` and go to `localhost:5000` |
| CSS not showing | Hard refresh `Ctrl+Shift+R` |
| Forms not working | Check F12 console, enable cookies |
| AI returns error | Verify API key valid and has credits |
| Registration fails | Fill all fields, check console errors |
| Data disappears | Expected (in-memory), use database for persistence |

---

Happy troubleshooting! 🚀

If you're stuck, refer to `WEB_APP_README.md` or the implementation files for more details.
