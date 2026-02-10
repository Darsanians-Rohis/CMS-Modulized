# 🕌 Rohis Management System (Modularized)

![Python](https://img.shields.io/badge/Python-3.11-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.1.2-green.svg)
![Status](https://img.shields.io/badge/Status-Refactored-success.svg)

A modularized version of the Rohis Management System with improved code organization, separation of concerns, and maintainability.

## 📁 Project Structure

```
rohis_refactored/
├── app/
│   ├── __init__.py              # Application factory
│   ├── blueprints/              # Route blueprints
│   │   ├── __init__.py
│   │   ├── auth.py              # Authentication routes
│   │   ├── dashboard.py         # Dashboard routes
│   │   ├── attendance.py        # Attendance management
│   │   ├── sessions.py          # Session management
│   │   ├── members.py           # Member management
│   │   ├── notulensi.py         # Meeting minutes
│   │   ├── pics.py              # PIC management
│   │   ├── piket.py             # Piket schedule
│   │   └── api.py               # API endpoints
│   ├── models/                  # Database models
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── session.py
│   │   ├── attendance.py
│   │   ├── notulensi.py
│   │   ├── pic.py
│   │   └── piket.py
│   ├── services/                # Business logic
│   │   ├── __init__.py
│   │   ├── auth_service.py
│   │   ├── attendance_service.py
│   │   ├── email_service.py
│   │   ├── ai_service.py
│   │   └── calendar_service.py
│   ├── utils/                   # Utilities
│   │   ├── __init__.py
│   │   ├── decorators.py
│   │   ├── validators.py
│   │   └── helpers.py
│   ├── static/                  # Static files
│   └── templates/               # HTML templates
├── config/
│   ├── __init__.py
│   ├── base.py                  # Base configuration
│   ├── development.py           # Dev config
│   └── production.py            # Prod config
├── migrations/                  # Database migrations
├── tests/                       # Test suite
├── run.py                       # Application entry point
├── requirements.txt
└── .env.example
```

## 🚀 Key Improvements

### 1. **Blueprint Architecture**
- Routes organized by feature domain
- Easy to add/remove features
- Better code navigation

### 2. **Service Layer**
- Business logic separated from routes
- Reusable across blueprints
- Easier to test

### 3. **Model Organization**
- One file per model
- Clear relationships
- Better maintainability

### 4. **Configuration Management**
- Environment-specific configs
- Easy deployment
- Secure credential management

### 5. **Error Handling**
- Centralized error handlers
- Consistent error responses
- Better debugging

## 📦 Installation

### Quick Start

```bash
# Clone the repository
git clone <repo-url>
cd rohis_refactored

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up environment
cp .env.example .env
# Edit .env with your configuration

# Initialize database
flask db upgrade

# Seed database (optional)
python scripts/seed.py

# Run application
python run.py
```

### Development Mode

```bash
export FLASK_ENV=development
export FLASK_APP=run.py
flask run --debug
```

### Production Mode

```bash
export FLASK_ENV=production
gunicorn -w 4 -b 0.0.0.0:5000 "run:app"
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file:

```env
# Flask
SECRET_KEY=your-secret-key-here
FLASK_ENV=development

# Database
DATABASE_URL=sqlite:///instance/database.db

# Groq AI
GROQ_API_KEY=your-groq-api-key

# Email Service (Mailjet)
MAILJET_API_KEY=your-mailjet-key
MAILJET_API_SECRET=your-mailjet-secret
SENDER_EMAIL=rohis@school.edu
SENDER_NAME=Rohis System

# Upload Settings
MAX_FILE_SIZE=5242880  # 5MB in bytes
UPLOAD_FOLDER=static/uploads/profiles
```

## 📚 Module Documentation

### Blueprints

#### Auth Blueprint (`/auth`)
- `/login` - User login
- `/logout` - User logout
- `/profile` - User profile
- `/change-password` - Password management

#### Dashboard Blueprint (`/`)
- `/` - Dashboard home
- `/dashboard/admin` - Admin dashboard
- `/dashboard/member` - Member dashboard

#### Attendance Blueprint (`/attendance`)
- `/attendance/mark` - Mark attendance
- `/attendance/core` - Core team attendance
- `/attendance/history` - View history
- `/attendance/export/<id>` - Export reports

#### Sessions Blueprint (`/sessions`)
- `/sessions/create` - Create session
- `/sessions/manage` - Manage sessions
- `/sessions/<id>/assign-pics` - Assign PICs

#### Members Blueprint (`/members`)
- `/members/list` - View members
- `/members/manage` - Manage members
- `/members/add` - Add member
- `/members/<id>/edit` - Edit member

### Services

#### AuthService
```python
from app.services import auth_service

# Login user
user = auth_service.authenticate(email, password)

# Register user
user = auth_service.register(name, email, password)

# Change password
auth_service.change_password(user, new_password)
```

#### AttendanceService
```python
from app.services import attendance_service

# Mark attendance
attendance_service.mark_attendance(session_id, user_id, status)

# Get attendance report
report = attendance_service.get_session_report(session_id)

# Export to document
doc = attendance_service.export_to_docx(session_id)
```

#### EmailService
```python
from app.services import email_service

# Send piket reminder
email_service.send_piket_reminder(recipients, day_name, date_str)

# Send custom email
email_service.send_email(to, subject, body)
```

## 🧪 Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app

# Run specific test file
pytest tests/test_auth.py

# Run with verbose output
pytest -v
```

## 🔐 Security Features

1. **Password Hashing** - Bcrypt
2. **CSRF Protection** - Flask-WTF
3. **SQL Injection Prevention** - SQLAlchemy ORM
4. **XSS Prevention** - Template escaping
5. **Secure Sessions** - Flask sessions
6. **Environment Variables** - Sensitive data protection

## 📊 Database Migrations

```bash
# Create new migration
flask db migrate -m "Description"

# Apply migrations
flask db upgrade

# Rollback migration
flask db downgrade

# View migration history
flask db history
```

## 🎨 Customization

### Adding a New Feature

1. **Create Blueprint**
```python
# app/blueprints/my_feature.py
from flask import Blueprint

my_feature = Blueprint('my_feature', __name__)

@my_feature.route('/my-route')
def my_route():
    return render_template('my_feature.html')
```

2. **Register Blueprint**
```python
# app/__init__.py
from app.blueprints.my_feature import my_feature
app.register_blueprint(my_feature, url_prefix='/my-feature')
```

3. **Create Service (if needed)**
```python
# app/services/my_service.py
class MyService:
    @staticmethod
    def do_something():
        pass
```

## 🚀 Deployment

### Heroku

```bash
heroku create rohis-app
heroku addons:create heroku-postgresql:hobby-dev
git push heroku main
heroku run flask db upgrade
heroku run python scripts/seed.py
```

### Docker

```bash
docker build -t rohis-app .
docker run -p 5000:5000 rohis-app
```

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

## 📝 License

This project is licensed under the MIT License.

## 👨‍💻 Developer

**Haidar Ali Fawwaz Nasirodin (Dadarzz)**

## 🙏 Acknowledgments

- Flask Team
- SQLAlchemy Team
- Bootstrap Team
- All contributors

---

Made with ❤️ for the Rohis community
# CMS-Modulized
