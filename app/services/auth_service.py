"""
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
