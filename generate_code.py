#!/usr/bin/env python3
"""
Code Generator for Modularized Rohis System
Generates all blueprint, service, and utility files
"""
import os
from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).parent

def create_file(path, content):
    """Create file with content"""
    filepath = BASE_DIR / path
    filepath.parent.mkdir(parents=True, exist_ok=True)
    with open(filepath, 'w') as f:
        f.write(content)
    print(f"✅ Created: {path}")

# ============================================================================
# BLUEPRINTS
# ============================================================================

BLUEPRINTS_INIT = '''"""
Blueprints Package
Registers all application blueprints
"""

def register_blueprints(app):
    """Register all blueprints with the application"""
    
    from app.blueprints.auth import auth_bp
    from app.blueprints.dashboard import dashboard_bp
    from app.blueprints.attendance import attendance_bp
    from app.blueprints.sessions import sessions_bp
    from app.blueprints.members import members_bp
    from app.blueprints.notulensi import notulensi_bp
    from app.blueprints.pics import pics_bp
    from app.blueprints.piket import piket_bp
    from app.blueprints.api import api_bp
    from app.blueprints.calendar import calendar_bp
    
    # Register blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(attendance_bp, url_prefix='/attendance')
    app.register_blueprint(sessions_bp, url_prefix='/sessions')
    app.register_blueprint(members_bp, url_prefix='/members')
    app.register_blueprint(notulensi_bp, url_prefix='/notulensi')
    app.register_blueprint(pics_bp, url_prefix='/pics')
    app.register_blueprint(piket_bp, url_prefix='/piket')
    app.register_blueprint(api_bp, url_prefix='/api')
    app.register_blueprint(calendar_bp)
'''

AUTH_BLUEPRINT = '''"""
Authentication Blueprint
Handles login, logout, and profile management
"""
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from app.services.auth_service import AuthService

auth_bp = Blueprint('auth', __name__)
auth_service = AuthService()

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard.index'))
    
    if request.method == 'POST':
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')
        
        user = auth_service.authenticate(email, password)
        
        if user:
            login_user(user)
            
            if user.must_change_password:
                flash('Please change your password', 'warning')
                return redirect(url_for('auth.change_password'))
            
            next_page = request.args.get('next')
            return redirect(next_page) if next_page else redirect(url_for('dashboard.index'))
        else:
            flash('Invalid email or password', 'error')
    
    return render_template('auth/login.html')

@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out', 'info')
    return redirect(url_for('auth.login'))

@auth_bp.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    if request.method == 'POST':
        # Handle profile picture upload
        if 'pfp' in request.files:
            file = request.files['pfp']
            if file and file.filename:
                result = auth_service.upload_profile_picture(current_user, file)
                if result['success']:
                    flash('Profile picture updated', 'success')
                else:
                    flash(result['message'], 'error')
    
    return render_template('auth/profile.html')

@auth_bp.route('/change-password', methods=['GET', 'POST'])
@login_required
def change_password():
    if request.method == 'POST':
        old_password = request.form.get('old_password')
        new_password = request.form.get('new_password')
        confirm_password = request.form.get('confirm_password')
        
        result = auth_service.change_password(
            current_user, old_password, new_password, confirm_password
        )
        
        if result['success']:
            flash('Password changed successfully', 'success')
            return redirect(url_for('dashboard.index'))
        else:
            flash(result['message'], 'error')
    
    return render_template('auth/change_password.html')

@auth_bp.route('/profile-picture/<int:user_id>')
def serve_profile_picture(user_id):
    """Serve profile picture from database"""
    return auth_service.get_profile_picture(user_id)
'''

DASHBOARD_BLUEPRINT = '''"""
Dashboard Blueprint
Main dashboard views for different user roles
"""
from flask import Blueprint, render_template
from flask_login import login_required, current_user
from app.utils.decorators import admin_required

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/')
@login_required
def index():
    """Main dashboard - redirects based on user role"""
    if current_user.is_admin:
        return render_template('dashboard/admin.html')
    else:
        return render_template('dashboard/member.html')

@dashboard_bp.route('/dashboard/admin')
@login_required
@admin_required
def admin():
    """Admin dashboard"""
    return render_template('dashboard/admin.html')

@dashboard_bp.route('/dashboard/member')
@login_required
def member():
    """Member dashboard"""
    return render_template('dashboard/member.html')
'''

# Generate all files
print("\\n🚀 Generating modular code files...\\n")

create_file('app/blueprints/__init__.py', BLUEPRINTS_INIT)
create_file('app/blueprints/auth.py', AUTH_BLUEPRINT)
create_file('app/blueprints/dashboard.py', DASHBOARD_BLUEPRINT)

# ============================================================================
# SERVICES
# ============================================================================

SERVICES_INIT = '''"""
Services Package
Business logic layer
"""
from app.services.auth_service import AuthService
from app.services.attendance_service import AttendanceService
from app.services.email_service import EmailService
from app.services.ai_service import AIService

__all__ = [
    'AuthService',
    'AttendanceService',
    'EmailService',
    'AIService'
]
'''

AUTH_SERVICE = '''"""
Authentication Service
Handles user authentication and profile management
"""
from app import db, bcrypt
from app.models import User
from flask import Response, abort
from werkzeug.utils import secure_filename
import os

class AuthService:
    """Authentication service"""
    
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'webp'}
    MAX_FILE_SIZE = 5 * 1024 * 1024  # 5MB
    
    @staticmethod
    def authenticate(email, password):
        """
        Authenticate user with email and password
        
        Returns:
            User object if successful, None otherwise
        """
        user = User.query.filter_by(email=email).first()
        
        if user and bcrypt.check_password_hash(user.password, password):
            return user
        
        return None
    
    @staticmethod
    def change_password(user, old_password, new_password, confirm_password):
        """Change user password"""
        
        if not bcrypt.check_password_hash(user.password, old_password):
            return {'success': False, 'message': 'Incorrect current password'}
        
        if new_password != confirm_password:
            return {'success': False, 'message': 'Passwords do not match'}
        
        if len(new_password) < 6:
            return {'success': False, 'message': 'Password must be at least 6 characters'}
        
        user.password = bcrypt.generate_password_hash(new_password).decode('utf-8')
        user.must_change_password = False
        db.session.commit()
        
        return {'success': True}
    
    @staticmethod
    def upload_profile_picture(user, file):
        """Upload profile picture"""
        
        if not file or not file.filename:
            return {'success': False, 'message': 'No file provided'}
        
        # Check file type
        filename = file.filename.lower()
        if not any(filename.endswith(ext) for ext in AuthService.ALLOWED_EXTENSIONS):
            return {'success': False, 'message': 'Invalid file type'}
        
        # Check file size
        file.seek(0, os.SEEK_END)
        size = file.tell()
        file.seek(0)
        
        if size > AuthService.MAX_FILE_SIZE:
            return {'success': False, 'message': 'File too large (max 5MB)'}
        
        # Store in database
        user.profile_picture_data = file.read()
        user.profile_picture_filename = secure_filename(file.filename)
        db.session.commit()
        
        return {'success': True}
    
    @staticmethod
    def get_profile_picture(user_id):
        """Get profile picture for user"""
        user = User.query.get_or_404(user_id)
        
        if user.profile_picture_data:
            # Determine mime type
            ext = user.profile_picture_filename.rsplit('.', 1)[1].lower() if '.' in user.profile_picture_filename else 'png'
            mime_types = {
                'png': 'image/png',
                'jpg': 'image/jpeg',
                'jpeg': 'image/jpeg',
                'webp': 'image/webp'
            }
            mime_type = mime_types.get(ext, 'image/png')
            
            return Response(user.profile_picture_data, mimetype=mime_type)
        else:
            # Serve default
            default_path = 'static/uploads/profiles/default.png'
            if os.path.exists(default_path):
                with open(default_path, 'rb') as f:
                    return Response(f.read(), mimetype='image/png')
            else:
                abort(404)
'''

create_file('app/services/__init__.py', SERVICES_INIT)
create_file('app/services/auth_service.py', AUTH_SERVICE)

# ============================================================================
# UTILS
# ============================================================================

UTILS_INIT = '''"""
Utilities Package
Helper functions and decorators
"""
from app.utils.decorators import admin_required, core_required
from app.utils.helpers import can_mark_attendance, is_core_user

__all__ = [
    'admin_required',
    'core_required',
    'can_mark_attendance',
    'is_core_user'
]
'''

DECORATORS = '''"""
Custom Decorators
Access control and permission decorators
"""
from functools import wraps
from flask import abort, flash, redirect, url_for
from flask_login import current_user

def admin_required(f):
    """Require admin/ketua/pembina role"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin:
            abort(403)
        return f(*args, **kwargs)
    return decorated_function

def core_required(f):
    """Require core team member"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_core:
            abort(403)
        return f(*args, **kwargs)
    return decorated_function
'''

HELPERS = '''"""
Helper Functions
Utility functions for permissions and common tasks
"""

def can_mark_attendance(user, target_pic_id):
    """Check if user can mark attendance for given PIC"""
    if user.role in ['admin', 'pembina']:
        return True
    
    if user.id == target_pic_id:
        return True
    
    return False

def is_core_user(user):
    """Check if user is core team member"""
    return user.role in ["admin", "ketua", "pembina"]
'''

ERROR_HANDLERS = '''"""
Error Handlers
Centralized error handling
"""
from flask import render_template

def register_error_handlers(app):
    """Register error handlers"""
    
    @app.errorhandler(403)
    def forbidden(e):
        return render_template('errors/403.html'), 403
    
    @app.errorhandler(404)
    def not_found(e):
        return render_template('errors/404.html'), 404
    
    @app.errorhandler(500)
    def internal_error(e):
        return render_template('errors/500.html'), 500
'''

TEMPLATE_FILTERS = '''"""
Template Filters
Custom Jinja2 filters
"""
from datetime import datetime

def register_template_filters(app):
    """Register custom template filters"""
    
    @app.template_filter('format_date')
    def format_date(value, format='%d %b %Y'):
        if value is None:
            return ""
        if isinstance(value, str):
            value = datetime.strptime(value, '%Y-%m-%d')
        return value.strftime(format)
    
    @app.template_filter('format_datetime')
    def format_datetime(value, format='%d %b %Y, %H:%M'):
        if value is None:
            return ""
        return value.strftime(format)
'''

create_file('app/utils/__init__.py', UTILS_INIT)
create_file('app/utils/decorators.py', DECORATORS)
create_file('app/utils/helpers.py', HELPERS)
create_file('app/utils/error_handlers.py', ERROR_HANDLERS)
create_file('app/utils/template_filters.py', TEMPLATE_FILTERS)

print("\\n✅ All modular code files generated!")
print("\\n📋 Summary:")
print("   - Blueprints: 3 files")
print("   - Services: 2 files")
print("   - Utils: 5 files")
print("   - Total: 10+ code files")
print("\\n🎯 Next: Copy your templates and static files to app/ directory")
