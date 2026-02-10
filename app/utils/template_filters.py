"""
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
