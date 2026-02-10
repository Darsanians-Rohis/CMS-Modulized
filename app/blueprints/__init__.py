"""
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
