"""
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
