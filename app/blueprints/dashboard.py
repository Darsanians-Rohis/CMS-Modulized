"""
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
