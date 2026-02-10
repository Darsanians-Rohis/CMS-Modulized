#!/usr/bin/env python3
"""
Master Installation and Setup Script
Complete setup for modularized Rohis Management System
"""
import os
import sys
import subprocess
from pathlib import Path

class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'

def print_header(text):
    print(f"\n{Colors.HEADER}{Colors.BOLD}{'='*60}{Colors.ENDC}")
    print(f"{Colors.HEADER}{Colors.BOLD}{text.center(60)}{Colors.ENDC}")
    print(f"{Colors.HEADER}{Colors.BOLD}{'='*60}{Colors.ENDC}\n")

def print_success(text):
    print(f"{Colors.OKGREEN}✅ {text}{Colors.ENDC}")

def print_info(text):
    print(f"{Colors.OKCYAN}ℹ️  {text}{Colors.ENDC}")

def print_warning(text):
    print(f"{Colors.WARNING}⚠️  {text}{Colors.ENDC}")

def print_error(text):
    print(f"{Colors.FAIL}❌ {text}{Colors.ENDC}")

def run_command(cmd, description):
    """Run shell command with description"""
    print_info(f"{description}...")
    try:
        result = subprocess.run(cmd, shell=True, check=True, capture_output=True, text=True)
        print_success(description)
        return True
    except subprocess.CalledProcessError as e:
        print_error(f"{description} failed")
        print(e.stderr)
        return False

def check_python_version():
    """Check Python version"""
    print_header("Checking Requirements")
    
    if sys.version_info < (3, 8):
        print_error("Python 3.8 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    
    print_success(f"Python {sys.version_info.major}.{sys.version_info.minor}")
    return True

def setup_virtual_environment():
    """Create and activate virtual environment"""
    print_header("Virtual Environment Setup")
    
    if Path('venv').exists():
        print_warning("Virtual environment already exists")
        response = input("Recreate it? (y/n): ")
        if response.lower() != 'y':
            print_info("Skipping virtual environment setup")
            return True
        run_command('rm -rf venv', "Removing old virtual environment")
    
    if not run_command('python -m venv venv', "Creating virtual environment"):
        return False
    
    print_success("Virtual environment created")
    print_info("Activate it with: source venv/bin/activate (Linux/Mac)")
    print_info("Or: venv\\Scripts\\activate (Windows)")
    return True

def install_dependencies():
    """Install Python dependencies"""
    print_header("Installing Dependencies")
    
    pip_cmd = 'venv/bin/pip' if os.name != 'nt' else 'venv\\Scripts\\pip'
    
    if not Path('requirements.txt').exists():
        print_error("requirements.txt not found")
        return False
    
    cmd = f'{pip_cmd} install -r requirements.txt'
    return run_command(cmd, "Installing Python packages")

def setup_environment():
    """Setup environment variables"""
    print_header("Environment Configuration")
    
    if Path('.env').exists():
        print_warning(".env file already exists")
        response = input("Overwrite with .env.example? (y/n): ")
        if response.lower() != 'y':
            print_info("Keeping existing .env file")
            return True
    
    if not Path('.env.example').exists():
        print_error(".env.example not found")
        return False
    
    import shutil
    shutil.copy('.env.example', '.env')
    print_success("Created .env file from .env.example")
    print_warning("IMPORTANT: Edit .env file with your configuration")
    print_info("Required: SECRET_KEY, DATABASE_URL, GROQ_API_KEY")
    return True

def initialize_database():
    """Initialize database"""
    print_header("Database Initialization")
    
    flask_cmd = 'venv/bin/flask' if os.name != 'nt' else 'venv\\Scripts\\flask'
    
    # Set environment variable
    os.environ['FLASK_APP'] = 'run.py'
    
    if not Path('migrations').exists():
        print_info("Initializing Flask-Migrate...")
        if not run_command(f'{flask_cmd} db init', "Initialize migrations"):
            return False
    
    print_info("Creating database migration...")
    if not run_command(f'{flask_cmd} db migrate -m "Initial migration"', "Create migration"):
        print_warning("Migration might already exist")
    
    print_info("Applying database migration...")
    if not run_command(f'{flask_cmd} db upgrade', "Apply migration"):
        return False
    
    print_success("Database initialized")
    return True

def generate_modular_code():
    """Generate modular code structure"""
    print_header("Generating Modular Code")
    
    if not Path('generate_code.py').exists():
        print_error("generate_code.py not found")
        return False
    
    python_cmd = 'venv/bin/python' if os.name != 'nt' else 'venv\\Scripts\\python'
    return run_command(f'{python_cmd} generate_code.py', "Generating modular structure")

def reorganize_templates():
    """Reorganize templates"""
    print_header("Reorganizing Templates")
    
    if not Path('templates').exists():
        print_warning("Source templates directory not found")
        print_info("You'll need to copy templates manually")
        print_info("See MIGRATION_GUIDE.md for details")
        return True
    
    if not Path('reorganize_templates.py').exists():
        print_error("reorganize_templates.py not found")
        return False
    
    python_cmd = 'venv/bin/python' if os.name != 'nt' else 'venv\\Scripts\\python'
    return run_command(f'{python_cmd} reorganize_templates.py', "Reorganizing templates")

def copy_static_files():
    """Copy static files"""
    print_header("Copying Static Files")
    
    if not Path('static').exists():
        print_warning("Source static directory not found")
        print_info("You'll need to copy static files manually")
        return True
    
    import shutil
    
    try:
        if Path('app/static').exists():
            print_warning("app/static already exists")
            response = input("Overwrite? (y/n): ")
            if response.lower() != 'y':
                print_info("Keeping existing static files")
                return True
            shutil.rmtree('app/static')
        
        shutil.copytree('static', 'app/static')
        print_success("Static files copied")
        return True
    except Exception as e:
        print_error(f"Error copying static files: {e}")
        return False

def run_tests():
    """Run basic tests"""
    print_header("Running Tests")
    
    flask_cmd = 'venv/bin/flask' if os.name != 'nt' else 'venv\\Scripts\\flask'
    
    print_info("Testing Flask routes...")
    if run_command(f'{flask_cmd} routes', "List all routes"):
        print_success("Routes test passed")
    else:
        print_warning("Routes test failed - check configuration")
    
    return True

def print_next_steps():
    """Print next steps"""
    print_header("Setup Complete!")
    
    print(f"{Colors.OKGREEN}🎉 Modular Rohis Management System is ready!{Colors.ENDC}\n")
    
    print(f"{Colors.BOLD}Next Steps:{Colors.ENDC}")
    print("1. Activate virtual environment:")
    print(f"   {Colors.OKCYAN}source venv/bin/activate{Colors.ENDC} (Linux/Mac)")
    print(f"   {Colors.OKCYAN}venv\\Scripts\\activate{Colors.ENDC} (Windows)\n")
    
    print("2. Edit .env file with your configuration:")
    print(f"   {Colors.OKCYAN}nano .env{Colors.ENDC}\n")
    
    print("3. (Optional) Seed database with initial data:")
    print(f"   {Colors.OKCYAN}python scripts/seed.py{Colors.ENDC}\n")
    
    print("4. Run the application:")
    print(f"   {Colors.OKCYAN}python run.py{Colors.ENDC}\n")
    
    print("5. Open browser:")
    print(f"   {Colors.OKCYAN}http://localhost:5000{Colors.ENDC}\n")
    
    print(f"{Colors.BOLD}Documentation:{Colors.ENDC}")
    print(f"   📖 README.md - Project overview")
    print(f"   📖 MIGRATION_GUIDE.md - Migration help")
    print(f"   📖 SETUP.md - Detailed setup guide\n")
    
    print(f"{Colors.BOLD}Useful Commands:{Colors.ENDC}")
    print(f"   {Colors.OKCYAN}flask routes{Colors.ENDC} - List all routes")
    print(f"   {Colors.OKCYAN}flask shell{Colors.ENDC} - Interactive Python shell")
    print(f"   {Colors.OKCYAN}flask db migrate{Colors.ENDC} - Create migration")
    print(f"   {Colors.OKCYAN}flask db upgrade{Colors.ENDC} - Apply migration\n")

def main():
    """Main setup function"""
    print(f"""
{Colors.HEADER}{Colors.BOLD}
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║        🕌 Rohis Management System - Modular Setup         ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
{Colors.ENDC}
""")
    
    steps = [
        ("Checking Python version", check_python_version),
        ("Setting up virtual environment", setup_virtual_environment),
        ("Installing dependencies", install_dependencies),
        ("Configuring environment", setup_environment),
        ("Generating modular code", generate_modular_code),
        ("Initializing database", initialize_database),
        ("Reorganizing templates", reorganize_templates),
        ("Copying static files", copy_static_files),
        ("Running tests", run_tests),
    ]
    
    for description, func in steps:
        if not func():
            print_error(f"\\nSetup failed at: {description}")
            print_info("Please fix the errors and run setup again")
            return False
    
    print_next_steps()
    return True

if __name__ == '__main__':
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print(f"\\n{Colors.WARNING}Setup cancelled by user{Colors.ENDC}")
        sys.exit(1)
    except Exception as e:
        print_error(f"Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
