# Sky Teams Portal - Django Application

A comprehensive web-based application for managing and visualizing Sky Engineering teams, their dependencies, and organizational structure.

## Project Overview

The Sky Teams Portal is a centralized web application designed to replace manual Excel-based team management with a dynamic, database-driven solution. It provides role-based access for engineers, team leaders, department leaders, and senior managers to efficiently manage team information, track dependencies, and visualize organizational structure.

## Features

### User Management
- **User Registration & Authentication**: Self-registration for all user types (Engineer, Team Leader, Department Leader, Senior Manager)
- **Role-Based Access Control**: Different views and permissions based on user role
- **User Profiles**: Manage profile information, upload profile pictures, change passwords

### Team Management
- **Create & Edit Teams**: Add new teams with complete information
- **Team Members**: Add/remove team members with different roles
- **Team Dependencies**: Define and manage upstream/downstream dependencies
- **Team Lifecycle**: Track team status (Active, Disbanded, Merged, Reformed)
- **Contact Information**: Store Slack channels, MS Teams channels, email addresses

### Search & Discovery
- **Global Search**: Search for teams, departments, and managers
- **Advanced Filtering**: Filter by department and status
- **Team Details View**: Comprehensive team information with members, dependencies, contacts

### Organization Visualization
- **Organization Chart**: Visual representation of departments and teams
- **Dependency Map**: Visual display of team dependencies
- **Cross-Department View**: See teams and dependencies across departments

### Engineer Features
- **Team Search**: Find teams and managers
- **View Team Details**: Access complete team information
- **View Org Chart**: Understand organizational structure
- **Suggest Updates**: Propose changes to team information

### Team Leader Features
- **Manage Own Team**: Edit team information
- **Manage Members**: Add/remove team members
- **Manage Dependencies**: Define team dependencies
- **Review Suggestions**: Approve/reject engineer suggestions

### Department Leader Features
- **View Department Teams**: See all teams in department
- **Cross-Dept Dependencies**: Analyze dependencies across departments
- **Department Analytics**: View team counts and member statistics
- **Export Reports**: Generate PDF, Excel, and CSV reports

### Senior Manager Features
- **Organization Overview**: View all departments and teams
- **Global Search**: Search across entire organization
- **Summary Reports**: Access summary statistics and reports
- **Team Analytics**: View critical dependencies and team status

### Admin Features
- **User Management**: Create, edit, delete users
- **Team/Department Management**: Full CRUD operations
- **Data Import/Export**: Import and export team data
- **Audit Trail**: View complete audit logs of all changes

## Technology Stack

- **Backend**: Django 5.2 (Python)
- **Database**: SQLite
- **Frontend**: HTML5, Bootstrap 5.3, JavaScript
- **CSS**: Custom CSS with responsive design

## Installation

### Prerequisites
- Python 3.8+
- pip (Python package manager)
- Virtual environment (recommended)

### Setup Instructions

1. **Clone or extract the project**
```bash
cd sky_teams_portal
```

2. **Create and activate virtual environment**
```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install django pillow
```

4. **Run migrations**
```bash
python manage.py makemigrations
python manage.py migrate
```

5. **Populate test data (optional)**
```bash
python manage.py populate_db
```

6. **Create superuser**
```bash
python manage.py createsuperuser
```

7. **Run development server**
```bash
python manage.py runserver
```

The application will be available at `http://localhost:8000`

## Test Credentials

After running `populate_db`, use these credentials:

| Role | Username | Password |
|------|----------|----------|
| Admin | admin | admin123 |
| Engineer | alice | testpass123 |
| Team Leader | frank | testpass123 |
| Department Leader | iris | testpass123 |
| Senior Manager | kevin | testpass123 |

## Project Structure

```
sky_teams_portal/
├── accounts/              # User authentication & profiles
│   ├── models.py         # CustomUser model
│   ├── views.py          # Registration, login, profile views
│   ├── forms.py          # User forms
│   └── urls.py           # Account URLs
├── teams/                # Team management
│   ├── models.py         # Team, Department, Dependencies models
│   ├── views.py          # Team views
│   ├── forms.py          # Team forms
│   └── urls.py           # Team URLs
├── departments/          # Department management
│   ├── models.py         # Department analytics & reports
│   └── views.py          # Department views
├── notifications/        # User notifications
│   └── models.py         # Notification models
├── templates/            # HTML templates
│   ├── base.html         # Base template
│   ├── accounts/         # Account templates
│   └── teams/            # Team templates
├── static/               # Static files
│   ├── css/style.css     # Custom styles
│   └── js/main.js        # JavaScript
└── manage.py             # Django management script
```

## URL Routes

### Authentication
- `/accounts/register/` - User registration
- `/accounts/login/` - User login
- `/accounts/logout/` - User logout
- `/accounts/profile/` - View user profile
- `/accounts/profile/edit/` - Edit profile
- `/accounts/profile/change-password/` - Change password

### Teams
- `/` - Home/Dashboard
- `/teams/` - List all teams
- `/teams/<id>/` - View team details
- `/teams/<id>/edit/` - Edit team (Team Leaders)
- `/teams/<id>/members/` - Manage team members
- `/teams/<id>/dependencies/` - Manage dependencies
- `/teams/<id>/suggestions/` - Review suggestions
- `/teams/<id>/suggest-update/` - Suggest update

### Departments & Navigation
- `/departments/` - List all departments
- `/departments/<id>/` - View department details
- `/search/` - Search teams and departments
- `/org-chart/` - View organization chart

## Key Models

### CustomUser
Extended Django user model with roles:
- Engineer
- Team Leader
- Department Leader
- Senior Manager

### Team
Represents an engineering team with:
- Basic information (name, description)
- Members and manager
- Contact information (Slack, Teams, email)
- Repository URL
- Lifecycle status

### Department
Groups teams into departments with:
- Leader
- Multiple teams
- Analytics and reporting

### TeamDependency
Manages team-to-team dependencies:
- Upstream/downstream relationships
- Dependency types
- Critical flag

### TeamUpdateSuggestion
Allows engineers to suggest updates:
- Field to update
- Old and proposed values
- Approval workflow

## Database Models

All models include:
- Automatic timestamps (created_at, updated_at)
- Proper relationships and constraints
- Audit logging capabilities
- Indexing for performance

## Security Features

- Password hashing with Django's built-in authentication
- CSRF protection on all forms
- SQL injection prevention through ORM
- Permission-based access control
- Audit trail of all changes

## Future Enhancements

- Email notifications for team updates
- Advanced reporting with charts and graphs
- API endpoints for external integrations
- Real-time dependency visualization
- Team performance metrics
- Automated backups
- Two-factor authentication
- API documentation

## Admin Panel

Access the Django admin panel at `/admin/` with superuser credentials:
- Full CRUD operations for all models
- User management
- Batch operations
- Advanced filtering

## Support & Contribution

For issues, questions, or contributions, please refer to the project documentation or contact the development team.

## License

This project is part of the University of Westminster 5COSC021W Software Development Group Project.

## Notes

- The application uses SQLite for development. For production, consider PostgreSQL.
- Ensure all migrations are applied before running the application.
- The test data includes 12 sample users and 5 teams across 3 departments.
- Static files are served directly in development mode.

---

**Last Updated**: February 2, 2026
**Version**: 1.0.0 (Beta)
