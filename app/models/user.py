"""
User Model
Represents application users with authentication and profile data
"""
from app import db
from flask_login import UserMixin
from datetime import datetime


class User(db.Model, UserMixin):
    """User model with authentication and profile information"""
    
    __tablename__ = 'user'
    
    # Primary Key
    id = db.Column(db.Integer, primary_key=True)
    
    # Authentication
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password = db.Column(db.String(200), nullable=False)
    must_change_password = db.Column(db.Boolean, default=True)
    
    # Profile Information
    name = db.Column(db.String(150), nullable=False)
    role = db.Column(db.String(50), nullable=False, default='member')  # admin, ketua, pembina, member
    class_name = db.Column(db.String(50))
    
    # Profile Picture (stored as BLOB)
    profile_picture = db.Column(db.String(255), default='default.png')
    profile_picture_data = db.Column(db.LargeBinary, nullable=True)
    profile_picture_filename = db.Column(db.String(255), default='default.png')
    
    # Organizational Relationships
    pic_id = db.Column(db.Integer, db.ForeignKey('pic.id', name='fk_user_pic'), nullable=True)
    division_id = db.Column(db.Integer, db.ForeignKey('division.id'), nullable=True)
    
    # Permissions
    can_mark_attendance = db.Column(db.Boolean, default=False)
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, onupdate=datetime.utcnow)
    
    # Relationships
    attendances = db.relationship('Attendance', backref='user', lazy=True)
    piket_assignments = db.relationship('PiketAssignment', backref='user', lazy=True)
    
    def __repr__(self):
        return f'<User {self.email}>'
    
    @property
    def is_admin(self):
        """Check if user has admin privileges"""
        return self.role in ['admin', 'ketua', 'pembina']
    
    @property
    def is_core(self):
        """Check if user is core team member"""
        return self.role in ['admin', 'ketua', 'pembina']
    
    def can_edit_session(self, session):
        """Check if user can edit a specific session"""
        if self.is_admin:
            return True
        if self.can_mark_attendance and self.pic_id == session.pic_id:
            return True
        return False
    
    def to_dict(self):
        """Convert user to dictionary"""
        return {
            'id': self.id,
            'email': self.email,
            'name': self.name,
            'role': self.role,
            'class_name': self.class_name,
            'pic_id': self.pic_id,
            'can_mark_attendance': self.can_mark_attendance
        }
