"""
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
