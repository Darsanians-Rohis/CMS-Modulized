# 🚀 Quick Start Guide

## Get Started in 5 Minutes

### Option 1: Automated Setup (Recommended)

```bash
# Make installer executable
chmod +x install.py

# Run automated setup
python install.py
```

The installer will:
- ✅ Check Python version
- ✅ Create virtual environment
- ✅ Install dependencies
- ✅ Generate modular code
- ✅ Initialize database
- ✅ Reorganize templates
- ✅ Copy static files

### Option 2: Manual Setup

```bash
# 1. Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# OR
venv\Scripts\activate  # Windows

# 2. Install dependencies
pip install -r requirements.txt

# 3. Generate modular structure
python generate_code.py

# 4. Configure environment
cp .env.example .env
# Edit .env with your settings

# 5. Initialize database
flask db init
flask db migrate -m "Initial migration"
flask db upgrade

# 6. Copy your files
python reorganize_templates.py
cp -r ../rohis/static/* app/static/

# 7. Run application
python run.py
```

## 📝 Quick Configuration

Edit `.env` file:

```env
# Required
SECRET_KEY=your-secret-key-here
GROQ_API_KEY=your-groq-api-key

# Email (choose one)
MAILJET_API_KEY=your-key
MAILJET_API_SECRET=your-secret

# Optional
DATABASE_URL=sqlite:///instance/database.db
```

Generate SECRET_KEY:
```python
import secrets
print(secrets.token_hex(32))
```

## 🧪 Test Installation

```bash
# Activate virtual environment
source venv/bin/activate

# Check routes
flask routes

# Test in browser
python run.py
# Open: http://localhost:5000
```

## 📚 Next Steps

1. **Read Documentation**
   - `README.md` - Full documentation
   - `MIGRATION_GUIDE.md` - Migration details
   - `SETUP.md` - Detailed setup

2. **Seed Database**
   ```bash
   python scripts/seed.py
   ```

3. **Run Tests**
   ```bash
   pytest
   ```

## 🆘 Troubleshooting

### "Command not found: flask"
```bash
# Ensure virtual environment is activated
source venv/bin/activate
```

### "No module named 'app'"
```bash
# Make sure all __init__.py files exist
python generate_code.py
```

### "Database not found"
```bash
# Initialize database
flask db upgrade
```

### Templates not found
```bash
# Reorganize templates
python reorganize_templates.py
```

## 📞 Support

- Check `MIGRATION_GUIDE.md` for detailed help
- Run `python install.py` to auto-fix issues
- Review error logs in console

---

**🎯 You're ready to go!** Run `python run.py` and visit `http://localhost:5000`
