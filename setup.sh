#!/bin/bash

# Rohis Management System - Modular Setup Script
# This script generates all necessary files for the modularized version

echo "🕌 Setting up Modularized Rohis Management System..."

# Create directory structure
echo "📁 Creating directory structure..."
mkdir -p app/{blueprints,models,services,utils,templates,static/{css,js,images,uploads/profiles}}
mkdir -p config tests scripts instance

# Create __init__.py files
touch app/models/__init__.py
touch app/services/__init__.py
touch app/utils/__init__.py
touch app/blueprints/__init__.py
touch config/__init__.py
touch tests/__init__.py

echo "✅ Directory structure created!"

# Generate requirements.txt
cat > requirements.txt << 'EOF'
# Core Framework
Flask==3.1.2
Flask-SQLAlchemy==3.1.1
Flask-Login==0.6.3
Flask-Bcrypt==1.0.1
Flask-Migrate==4.0.4
Flask-WTF==1.2.1
Flask-APScheduler==1.12.5

# Database
SQLAlchemy==2.0.45
psycopg2-binary
alembic==1.11.1

# Utilities
python-dotenv==1.2.1
python-docx
requests==2.32.5
ummalqura

# AI/ML
groq

# Production Server
gunicorn==21.2.0

# Development
pytest
pytest-cov
black
flake8
EOF

echo "✅ Requirements.txt created!"

# Generate .env.example
cat > .env.example << 'EOF'
# Flask Configuration
SECRET_KEY=your-secret-key-here-use-secrets.token_hex(32)
FLASK_ENV=development
FLASK_APP=run.py

# Database
DATABASE_URL=sqlite:///instance/database.db

# AI Service
GROQ_API_KEY=your-groq-api-key

# Email Service (choose one)
MAILJET_API_KEY=your-mailjet-key
MAILJET_API_SECRET=your-mailjet-secret
RESEND_API_KEY=your-resend-key

# Email Settings
SENDER_EMAIL=rohis@school.edu
SENDER_NAME=Rohis Attendance System

# Upload Settings
MAX_FILE_SIZE=5242880
UPLOAD_FOLDER=static/uploads/profiles

# Scheduler (for piket reminders)
SCHEDULER_API_ENABLED=True
EOF

echo "✅ .env.example created!"

# Generate run.py (application entry point)
cat > run.py << 'EOF'
"""
Application Entry Point
Run this file to start the Flask application
"""
import os
from app import create_app

# Get environment from ENV variable
config_name = os.environ.get('FLASK_ENV', 'development')

# Create application instance
app = create_app(config_name)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
EOF

echo "✅ run.py created!"

# Generate Procfile for Heroku
cat > Procfile << 'EOF'
web: gunicorn run:app
release: flask db upgrade
EOF

echo "✅ Procfile created!"

# Generate .gitignore
cat > .gitignore << 'EOF'
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
venv/
env/
ENV/
.venv

# Flask
instance/
.webassets-cache

# Database
*.db
*.sqlite
*.sqlite3

# Environment
.env
.envrc

# IDEs
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db

# Uploads
static/uploads/*
!static/uploads/.gitkeep

# Logs
*.log

# Testing
.pytest_cache/
.coverage
htmlcov/

# Migrations (keep the folder, ignore contents except versions)
migrations/versions/*.py
!migrations/versions/.gitkeep
EOF

echo "✅ .gitignore created!"

# Create placeholder files
touch static/uploads/.gitkeep
touch migrations/versions/.gitkeep

# Generate setup instructions
cat > SETUP.md << 'EOF'
# Setup Instructions

## Quick Start

1. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your settings
   ```

4. **Initialize database**
   ```bash
   flask db init
   flask db migrate -m "Initial migration"
   flask db upgrade
   ```

5. **Seed database (optional)**
   ```bash
   python scripts/seed.py
   ```

6. **Run application**
   ```bash
   python run.py
   ```

## Development

```bash
export FLASK_ENV=development
flask run --debug
```

## Production

```bash
export FLASK_ENV=production
gunicorn -w 4 -b 0.0.0.0:5000 run:app
```

## Database Migrations

```bash
# Create migration
flask db migrate -m "Description"

# Apply migration
flask db upgrade

# Rollback
flask db downgrade
```

## Testing

```bash
pytest
pytest --cov=app
```
EOF

echo "✅ Setup instructions created!"

echo ""
echo "🎉 Modular structure created successfully!"
echo ""
echo "📋 Next steps:"
echo "   1. Copy your static files (CSS, JS, images) to app/static/"
echo "   2. Copy your templates to app/templates/"
echo "   3. Install dependencies: pip install -r requirements.txt"
echo "   4. Configure .env file"
echo "   5. Run: python run.py"
echo ""
echo "📚 See SETUP.md for detailed instructions"
