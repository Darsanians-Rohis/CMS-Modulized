"""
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
