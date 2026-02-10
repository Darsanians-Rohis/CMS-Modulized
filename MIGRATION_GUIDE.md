# 📦 Migration Guide: From Monolithic to Modular

This guide will help you migrate your existing Rohis Management System to the new modular architecture.

## 🎯 Overview

### What Changed?

#### Before (Monolithic)
```
rohis/
├── app.py (2000+ lines)
├── models.py (all models)
├── templates/
└── static/
```

#### After (Modular)
```
rohis_refactored/
├── app/
│   ├── blueprints/     # Routes by feature
│   ├── models/         # One file per model
│   ├── services/       # Business logic
│   ├── utils/          # Helpers
│   ├── templates/
│   └── static/
├── config/             # Environment configs
└── run.py             # Entry point
```

## 🚀 Quick Migration (3 Steps)

### Step 1: Generate Structure
```bash
cd rohis_refactored
chmod +x setup.sh generate_code.py
./setup.sh
python generate_code.py
```

### Step 2: Copy Existing Files
```bash
# Copy templates
cp -r ../rohis/templates/* app/templates/

# Copy static files
cp -r ../rohis/static/* app/static/

# Copy .env
cp ../rohis/.env .env
```

### Step 3: Run
```bash
pip install -r requirements.txt
python run.py
```

## 📁 Detailed File Mapping

### Configuration Files

| Old Location | New Location | Changes |
|-------------|-------------|---------|
| `.env` | `.env` | No changes needed |
| `requirements.txt` | `requirements.txt` | Added Flask-WTF |
| - | `config/__init__.py` | NEW: Environment configs |

### Python Code

| Old File | New Location | Notes |
|---------|-------------|-------|
| `app.py` (auth) | `app/blueprints/auth.py` | Login, logout, profile |
| `app.py` (dashboard) | `app/blueprints/dashboard.py` | Dashboard routes |
| `app.py` (attendance) | `app/blueprints/attendance.py` | Attendance management |
| `app.py` (sessions) | `app/blueprints/sessions.py` | Session CRUD |
| `app.py` (members) | `app/blueprints/members.py` | Member management |
| `app.py` (notulensi) | `app/blueprints/notulensi.py` | Meeting minutes |
| `app.py` (piket) | `app/blueprints/piket.py` | Piket schedule |
| `app.py` (API) | `app/blueprints/api.py` | JSON endpoints |
| `models.py` | `app/models/*.py` | Split into separate files |
| `utils.py` | `app/utils/helpers.py` | Helper functions |
| `ai.py` | `app/services/ai_service.py` | AI chatbot logic |
| `email_service.py` | `app/services/email_service.py` | Email functionality |
| `formatter.py` | `app/services/formatter.py` | Attendance formatting |
| `summarizer.py` | `app/services/summarizer.py` | Notulensi summarization |

### Templates

| Category | Old Path | New Path |
|----------|---------|----------|
| Base | `templates/base.html` | `app/templates/base.html` |
| Auth | `templates/login.html` | `app/templates/auth/login.html` |
| Auth | `templates/profile.html` | `app/templates/auth/profile.html` |
| Auth | `templates/change_password.html` | `app/templates/auth/change_password.html` |
| Dashboard | `templates/dashboard_*.html` | `app/templates/dashboard/*.html` |
| Attendance | `templates/attendance*.html` | `app/templates/attendance/*.html` |
| Members | `templates/member*.html` | `app/templates/members/*.html` |
| Notulensi | `templates/notulensi*.html` | `app/templates/notulensi/*.html` |
| Sessions | `templates/*session*.html` | `app/templates/sessions/*.html` |
| Calendar | `templates/calendar.html` | `app/templates/calendar.html` |
| Errors | - | `app/templates/errors/*.html` (NEW) |

## 🔧 Code Changes Required

### 1. Import Changes

#### Before:
```python
from app import db, bcrypt
from models import User, Session
```

#### After:
```python
from app import db
from app.models import User, Session
from app.services import AuthService
```

### 2. Route Decorators

#### Before:
```python
@app.route('/dashboard')
def dashboard():
    ...
```

#### After:
```python
from flask import Blueprint
dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/')
def index():
    ...
```

### 3. URL Generation

#### Before:
```python
redirect(url_for('dashboard'))
```

#### After:
```python
redirect(url_for('dashboard.index'))
```

### 4. Configuration Access

#### Before:
```python
app.config['SECRET_KEY']
```

#### After:
```python
from flask import current_app
current_app.config['SECRET_KEY']
```

## 🎨 Template Updates

### Update URL References

#### Before:
```jinja2
<a href="{{ url_for('dashboard_admin') }}">Dashboard</a>
<a href="{{ url_for('attendance_mark') }}">Attendance</a>
```

#### After:
```jinja2
<a href="{{ url_for('dashboard.admin') }}">Dashboard</a>
<a href="{{ url_for('attendance.mark') }}">Attendance</a>
```

### Blueprint Name Mapping

| Old Name | New Name |
|----------|----------|
| `dashboard_admin` | `dashboard.admin` |
| `dashboard_member` | `dashboard.member` |
| `attendance_mark` | `attendance.mark` |
| `attendance_history` | `attendance.history` |
| `create_session` | `sessions.create` |
| `member_list` | `members.list` |
| `member_management` | `members.manage` |
| `notulensi_list` | `notulensi.list` |
| `manage_pics` | `pics.manage` |
| `calendar` | `calendar.view` |

## 🔍 Testing Migration

### 1. Check All Routes
```bash
flask routes
```

Expected output shows all blueprints:
```
auth.login        GET,POST  /login
auth.logout       GET       /logout
dashboard.index   GET       /
attendance.mark   GET,POST  /attendance/mark
...
```

### 2. Test Login
```bash
curl -X POST http://localhost:5000/login \
  -d "email=test@school.edu&password=test"
```

### 3. Check Database
```bash
flask shell
>>> from app.models import User
>>> User.query.count()
```

## 🐛 Common Issues & Fixes

### Issue: "No module named 'app.blueprints'"

**Fix:**
```bash
# Make sure all __init__.py files exist
touch app/__init__.py
touch app/blueprints/__init__.py
touch app/models/__init__.py
touch app/services/__init__.py
touch app/utils/__init__.py
```

### Issue: "Blueprint not found"

**Fix:** Check `app/blueprints/__init__.py`:
```python
def register_blueprints(app):
    from app.blueprints.auth import auth_bp
    app.register_blueprint(auth_bp)
    # ... register all blueprints
```

### Issue: "Cannot import name 'db'"

**Fix:** Check imports in models:
```python
from app import db  # Correct
# not: from models import db
```

### Issue: Templates not found

**Fix:** Update template paths:
```python
# Use forward slashes, even on Windows
return render_template('auth/login.html')
```

### Issue: Static files 404

**Fix:** Check `app/static/` structure:
```
app/static/
├── css/
├── js/
├── images/
└── uploads/
```

## 📊 Benefits of New Structure

### 1. **Maintainability**
- Each blueprint handles one feature
- Easy to find and fix bugs
- Clear separation of concerns

### 2. **Scalability**
- Add new features without touching existing code
- Team can work on different blueprints simultaneously
- Easy to add/remove modules

### 3. **Testing**
- Test each blueprint independently
- Mock services easily
- Better test coverage

### 4. **Deployment**
- Environment-specific configs
- Easy to toggle features
- Better error handling

## 🎓 Learning Resources

### Flask Blueprints
- [Official Docs](https://flask.palletsprojects.com/en/2.3.x/blueprints/)
- [Tutorial](https://realpython.com/flask-blueprint/)

### Application Factory
- [Flask Docs](https://flask.palletsprojects.com/en/2.3.x/patterns/appfactories/)

### Project Structure
- [Best Practices](https://flask.palletsprojects.com/en/2.3.x/tutorial/layout/)

## 💡 Pro Tips

1. **Start Small**: Migrate one blueprint at a time
2. **Test Often**: Run tests after each migration
3. **Use Git**: Commit after each successful migration
4. **Keep Old Code**: Don't delete until fully migrated
5. **Update Docs**: Document your changes

## ✅ Migration Checklist

- [ ] Generated modular structure
- [ ] Copied static files
- [ ] Copied templates
- [ ] Updated template URL references
- [ ] Tested all routes work
- [ ] Tested database operations
- [ ] Tested file uploads
- [ ] Tested email sending
- [ ] Tested AI chatbot
- [ ] Updated documentation
- [ ] Committed changes

## 🆘 Need Help?

If you encounter issues:

1. Check error logs
2. Verify all `__init__.py` files exist
3. Check import statements
4. Verify blueprint registration
5. Test with `flask shell`

## 🎉 Success!

Once migration is complete, you'll have:

- ✅ Clean, organized codebase
- ✅ Easy to maintain and extend
- ✅ Better testing capabilities
- ✅ Production-ready structure
- ✅ Team-friendly development

Happy coding! 🚀
