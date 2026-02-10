#!/usr/bin/env python3
"""
Template Reorganization Script
Copies and reorganizes templates into modular structure
"""
import os
import shutil
from pathlib import Path

# Template mapping from old to new structure
TEMPLATE_MAP = {
    # Base
    'base.html': 'base.html',
    
    # Auth
    'login.html': 'auth/login.html',
    'profile.html': 'auth/profile.html',
    'change_password.html': 'auth/change_password.html',
    
    # Dashboard
    'dashboard_admin.html': 'dashboard/admin.html',
    'dashboard_member.html': 'dashboard/member.html',
    
    # Attendance
    'attendance.html': 'attendance/mark.html',
    'attendance_mark_core.html': 'attendance/mark_core.html',
    'attendance_history.html': 'attendance/history.html',
    'attendance_history_admin.html': 'attendance/history_admin.html',
    'attendance_history_admin_view.html': 'attendance/history_view.html',
    
    # Sessions
    'create_session.html': 'sessions/create.html',
    'session_management.html': 'sessions/manage.html',
    'assign_pics.html': 'sessions/assign_pics.html',
    
    # Members
    'member_list.html': 'members/list.html',
    'member_management.html': 'members/manage.html',
    'member_management_with_pic.html': 'members/manage_with_pic.html',
    
    # Notulensi
    'notulensi.html': 'notulensi/edit.html',
    'notulensi_list.html': 'notulensi/list.html',
    'notulensi_view.html': 'notulensi/view.html',
    
    # PICs
    'manage_pic.html': 'pics/manage.html',
    'pic_management.html': 'pics/management.html',
    
    # Piket
    'admin_jadwal_piket.html': 'piket/admin_manage.html',
    'view_jadwal_piket.html': 'piket/view.html',
    'piket_logs.html': 'piket/logs.html',
    
    # Calendar
    'calendar.html': 'calendar.html',
    
    # News feed component
    'news_feed.html': 'components/news_feed.html',
    
    # Errors
    '403.html': 'errors/403.html',
}

def reorganize_templates(source_dir='templates', dest_dir='app/templates'):
    """
    Reorganize templates from old structure to new
    
    Args:
        source_dir: Source template directory
        dest_dir: Destination template directory
    """
    source_path = Path(source_dir)
    dest_path = Path(dest_dir)
    
    if not source_path.exists():
        print(f"❌ Source directory not found: {source_dir}")
        print("   Please copy your templates to the 'templates/' directory first")
        return
    
    # Create destination directories
    directories = {
        'auth', 'dashboard', 'attendance', 'sessions', 
        'members', 'notulensi', 'pics', 'piket', 
        'components', 'errors'
    }
    
    for directory in directories:
        (dest_path / directory).mkdir(parents=True, exist_ok=True)
    
    # Copy and reorganize templates
    copied = 0
    missing = []
    
    for old_name, new_path in TEMPLATE_MAP.items():
        old_file = source_path / old_name
        new_file = dest_path / new_path
        
        if old_file.exists():
            shutil.copy2(old_file, new_file)
            print(f"✅ Copied: {old_name} → {new_path}")
            copied += 1
        else:
            missing.append(old_name)
    
    # Create error templates if missing
    if not (dest_path / 'errors' / '404.html').exists():
        create_error_template(dest_path / 'errors' / '404.html', '404', 'Page Not Found')
    if not (dest_path / 'errors' / '500.html').exists():
        create_error_template(dest_path / 'errors' / '500.html', '500', 'Internal Server Error')
    
    print(f"\\n📊 Summary:")
    print(f"   ✅ Copied: {copied} templates")
    if missing:
        print(f"   ⚠️  Missing: {len(missing)} templates")
        print(f"\\n   Missing files:")
        for m in missing:
            print(f"      - {m}")
    
    print(f"\\n🎯 Next Steps:")
    print(f"   1. Update URL references in templates")
    print(f"   2. Test all pages render correctly")
    print(f"   3. See MIGRATION_GUIDE.md for URL mapping")

def create_error_template(path, code, title):
    """Create error template"""
    content = f'''{{%% extends "base.html" %%}}

{{%% block title %%}}{code} - {title}{{%% endblock %%}}

{{%% block content %%}}
<div class="container mt-5">
    <div class="row justify-content-center">
        <div class="col-md-6 text-center">
            <div class="card shadow p-5">
                <i class="fas fa-exclamation-triangle fa-4x text-warning mb-4"></i>
                <h1 class="display-4 mb-3">{code}</h1>
                <h3 class="mb-3">{title}</h3>
                <p class="text-muted mb-4">
                    <p class="text-muted mb-4">
                        {{% if {code} == 404 %}}
                        The page you're looking for doesn't exist.
                        {{% else %}}
                        An error occurred while processing your request.
                        {{% endif %}}
                    </p>
                </p>
                <a href="{{{{ url_for('dashboard.index') }}}}" class="btn btn-primary">
                    <i class="fas fa-home me-2"></i>Go Home
                </a>
            </div>
        </div>
    </div>
</div>
{{%% endblock %%}}
'''
    with open(path, 'w') as f:
        f.write(content)
    print(f"✅ Created: errors/{code}.html")

if __name__ == '__main__':
    print("\\n📁 Template Reorganization Script\\n")
    reorganize_templates()
