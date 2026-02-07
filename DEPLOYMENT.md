# Sky Teams Portal - Deployment & Configuration Guide

## Quick Start Guide

### For Development

```bash
# 1. Navigate to project directory
cd sky_teams_portal

# 2. Create virtual environment
python -m venv venv

# 3. Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Run migrations
python manage.py migrate

# 6. Create test data (optional)
python manage.py populate_db

# 7. Create superuser (if not using populate_db)
python manage.py createsuperuser

# 8. Start development server
python manage.py runserver
```

Access the application at: `http://localhost:8000`

## Project Structure

```
sky_teams_portal/
├── accounts/                 # User authentication and profiles
│   ├── migrations/          # Database migrations
│   ├── management/          # Management commands
│   ├── models.py            # CustomUser model
│   ├── views.py             # Authentication views
│   ├── forms.py             # User forms
│   ├── admin.py             # Admin registration
│   └── urls.py              # URL routing
├── teams/                   # Team management core
│   ├── migrations/          # Database migrations
│   ├── management/          # Management commands
│   │   └── commands/
│   │       └── populate_db.py  # Test data generation
│   ├── models.py            # Team, Department, Dependency models
│   ├── views.py             # Team views and logic
│   ├── forms.py             # Team forms
│   ├── admin.py             # Admin configuration
│   └── urls.py              # URL routing
├── departments/             # Department management
│   ├── models.py            # Department analytics
│   └── views.py             # Department views
├── notifications/           # User notifications
│   └── models.py            # Notification models
├── templates/               # HTML templates
│   ├── base.html            # Base template with navigation
│   ├── accounts/            # User templates
│   │   ├── login.html
│   │   ├── register.html
│   │   ├── profile.html
│   │   ├── edit_profile.html
│   │   ├── change_password.html
│   │   └── user_list.html
│   └── teams/               # Team templates
│       ├── home.html
│       ├── team_list.html
│       ├── team_detail.html
│       ├── department_list.html
│       ├── department_detail.html
│       ├── org_chart.html
│       ├── search.html
│       ├── edit_team.html
│       ├── manage_team_members.html
│       ├── manage_dependencies.html
│       ├── view_suggestions.html
│       ├── suggest_team_update.html
│       └── dependency_map.html
├── static/                  # Static files (CSS, JS, images)
│   ├── css/
│   │   └── style.css        # Main stylesheet
│   └── js/
│       └── main.js          # JavaScript functionality
├── sky_teams_portal/        # Project settings
│   ├── settings.py          # Django settings
│   ├── urls.py              # Main URL configuration
│   ├── wsgi.py              # WSGI configuration
│   └── asgi.py              # ASGI configuration
├── manage.py                # Django management script
├── requirements.txt         # Python dependencies
├── README.md                # Project documentation
└── db.sqlite3              # SQLite database (created after migrate)
```

## Configuration

### Settings File

The main configuration is in `sky_teams_portal/settings.py`. Key settings:

- **DEBUG**: Set to `False` in production
- **ALLOWED_HOSTS**: List of allowed hostnames
- **SECRET_KEY**: Keep secret in production
- **DATABASES**: Database configuration
- **INSTALLED_APPS**: Registered Django apps
- **AUTH_USER_MODEL**: Points to CustomUser

### Environment Variables

For production, set these environment variables:

```bash
# Django settings
export DEBUG=False
export SECRET_KEY='your-secret-key-here'
export ALLOWED_HOSTS='example.com,www.example.com'

# Database (if using PostgreSQL)
export DB_ENGINE='django.db.backends.postgresql'
export DB_NAME='sky_portal'
export DB_USER='postgres'
export DB_PASSWORD='your-password'
export DB_HOST='localhost'
export DB_PORT='5432'

# Email configuration
export EMAIL_BACKEND='django.core.mail.backends.smtp.EmailBackend'
export EMAIL_HOST='smtp.gmail.com'
export EMAIL_PORT='587'
export EMAIL_HOST_USER='your-email@gmail.com'
export EMAIL_HOST_PASSWORD='your-app-password'
```

## Database Setup

### SQLite (Development - Default)

No setup needed. Automatically creates `db.sqlite3` file.

### PostgreSQL (Production - Recommended)

```bash
# Install psycopg2
pip install psycopg2-binary

# Create database and user in PostgreSQL
createdb sky_portal
createuser sky_user
# Grant privileges...

# Update settings.py DATABASES
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'sky_portal',
        'USER': 'sky_user',
        'PASSWORD': 'password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

## Migrations

```bash
# Create migrations for model changes
python manage.py makemigrations

# Apply migrations to database
python manage.py migrate

# Show migration status
python manage.py showmigrations

# Revert migrations
python manage.py migrate app_name ZERO
```

## Static Files

```bash
# Collect static files for production
python manage.py collectstatic --noinput

# This creates a staticfiles/ directory with all CSS, JS, images
```

## Admin Panel

Access at `/admin/` with superuser credentials.

### Create Superuser
```bash
python manage.py createsuperuser
```

### Admin Features
- User management
- Team and department management
- Full CRUD operations on all models
- Audit log viewing
- Batch operations

## Deployment Options

### Option 1: Using Gunicorn + Nginx

```bash
# Install Gunicorn
pip install gunicorn

# Run Gunicorn
gunicorn --workers 4 --bind 0.0.0.0:8000 sky_teams_portal.wsgi:application

# Configure Nginx as reverse proxy
# (See Nginx configuration guide)
```

### Option 2: Using uWSGI

```bash
# Install uWSGI
pip install uwsgi

# Run uWSGI
uwsgi --http :8000 --wsgi-file sky_teams_portal/wsgi.py --master --processes 4
```

### Option 3: Cloud Deployment (Heroku)

```bash
# Install Heroku CLI
# Create Procfile with:
web: gunicorn sky_teams_portal.wsgi

# Deploy
heroku create
heroku config:set DEBUG=False
git push heroku main
heroku run python manage.py migrate
```

## Security Checklist for Production

- [ ] Set `DEBUG = False`
- [ ] Use strong `SECRET_KEY`
- [ ] Update `ALLOWED_HOSTS` with actual domain
- [ ] Set `SECURE_SSL_REDIRECT = True`
- [ ] Set `SESSION_COOKIE_SECURE = True`
- [ ] Set `CSRF_COOKIE_SECURE = True`
- [ ] Configure HTTPS/SSL certificate
- [ ] Use PostgreSQL instead of SQLite
- [ ] Set up proper logging
- [ ] Configure email backend for notifications
- [ ] Set up automated backups
- [ ] Enable security headers
- [ ] Use environment variables for secrets
- [ ] Set up rate limiting
- [ ] Enable CSRF protection
- [ ] Use password hashing for super users
- [ ] Regularly update dependencies

## Testing

```bash
# Run all tests
python manage.py test

# Run specific app tests
python manage.py test accounts

# Run with verbosity
python manage.py test --verbosity=2

# Run with coverage
pip install coverage
coverage run --source='.' manage.py test
coverage report
```

## Troubleshooting

### Port Already in Use
```bash
# Find process using port 8000
lsof -i :8000
# Or
netstat -ano | findstr :8000

# Kill process or use different port
python manage.py runserver 8001
```

### Migration Issues
```bash
# Check migration status
python manage.py showmigrations

# Create missing migrations
python manage.py makemigrations

# Clear migrations (be careful!)
rm accounts/migrations/00*.py
rm teams/migrations/00*.py
python manage.py migrate --fake-initial
```

### Static Files Not Loading
```bash
# Collect static files
python manage.py collectstatic

# Check STATIC_URL and STATIC_ROOT in settings
# Ensure web server is configured to serve /static/
```

## Performance Optimization

1. **Database Optimization**
   - Add database indexes on frequently queried fields
   - Use `select_related()` and `prefetch_related()` in queries
   - Enable query caching

2. **Caching**
   - Configure Redis for session and template caching
   - Use Django cache framework

3. **Frontend Optimization**
   - Minify CSS and JavaScript
   - Compress images
   - Use CDN for static files

4. **Monitoring**
   - Set up error tracking (Sentry)
   - Monitor performance (New Relic, DataDog)
   - Set up logging aggregation

## Backup & Recovery

```bash
# Backup database
python manage.py dumpdata > backup.json

# Restore from backup
python manage.py loaddata backup.json

# Backup media files
# Use your file system backup tools
```

## Support & Resources

- Django Documentation: https://docs.djangoproject.com/
- Bootstrap Documentation: https://getbootstrap.com/docs/
- Python Documentation: https://docs.python.org/

---

For issues or questions, refer to the main README.md or project documentation.

**Last Updated**: February 2, 2026
