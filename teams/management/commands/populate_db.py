from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from teams.models import Department, Team, TeamMember
from accounts.models import CustomUser

User = get_user_model()


class Command(BaseCommand):
    help = 'Populate the database with initial test data'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Starting to populate database...'))

        # Create users
        self.stdout.write('Creating users...')
        
        # Engineers
        engineer1 = CustomUser.objects.create_user(
            username='alice',
            email='alice@example.com',
            password='testpass123',
            first_name='Alice',
            last_name='Johnson',
            role='engineer'
        )
        
        engineer2 = CustomUser.objects.create_user(
            username='bob',
            email='bob@example.com',
            password='testpass123',
            first_name='Bob',
            last_name='Smith',
            role='engineer'
        )
        
        engineer3 = CustomUser.objects.create_user(
            username='charlie',
            email='charlie@example.com',
            password='testpass123',
            first_name='Charlie',
            last_name='Brown',
            role='engineer'
        )
        
        engineer4 = CustomUser.objects.create_user(
            username='diana',
            email='diana@example.com',
            password='testpass123',
            first_name='Diana',
            last_name='Prince',
            role='engineer'
        )
        
        engineer5 = CustomUser.objects.create_user(
            username='eva',
            email='eva@example.com',
            password='testpass123',
            first_name='Eva',
            last_name='White',
            role='engineer'
        )
        
        # Team Leaders
        team_leader1 = CustomUser.objects.create_user(
            username='frank',
            email='frank@example.com',
            password='testpass123',
            first_name='Frank',
            last_name='Miller',
            role='team_leader'
        )
        
        team_leader2 = CustomUser.objects.create_user(
            username='grace',
            email='grace@example.com',
            password='testpass123',
            first_name='Grace',
            last_name='Lee',
            role='team_leader'
        )
        
        team_leader3 = CustomUser.objects.create_user(
            username='henry',
            email='henry@example.com',
            password='testpass123',
            first_name='Henry',
            last_name='Davis',
            role='team_leader'
        )
        
        # Department Leaders
        dept_leader1 = CustomUser.objects.create_user(
            username='iris',
            email='iris@example.com',
            password='testpass123',
            first_name='Iris',
            last_name='Wilson',
            role='department_leader'
        )
        
        dept_leader2 = CustomUser.objects.create_user(
            username='jack',
            email='jack@example.com',
            password='testpass123',
            first_name='Jack',
            last_name='Garcia',
            role='department_leader'
        )
        
        # Senior Manager
        senior_manager = CustomUser.objects.create_user(
            username='kevin',
            email='kevin@example.com',
            password='testpass123',
            first_name='Kevin',
            last_name='Martinez',
            role='senior_manager'
        )
        
        # Admin/Staff
        admin_user = CustomUser.objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='admin123'
        )
        admin_user.first_name = 'Admin'
        admin_user.last_name = 'User'
        admin_user.role = 'senior_manager'
        admin_user.save()
        
        self.stdout.write(self.style.SUCCESS('✓ Created 12 users'))

        # Create departments
        self.stdout.write('Creating departments...')
        
        dept1 = Department.objects.create(
            name='Backend Services',
            description='Team responsible for backend API and services development',
            leader=dept_leader1
        )
        
        dept2 = Department.objects.create(
            name='Frontend Development',
            description='Team focused on user interface and client-side development',
            leader=dept_leader2
        )
        
        dept3 = Department.objects.create(
            name='DevOps & Infrastructure',
            description='Team managing deployment, infrastructure, and CI/CD',
            leader=team_leader3
        )
        
        self.stdout.write(self.style.SUCCESS('✓ Created 3 departments'))

        # Create teams
        self.stdout.write('Creating teams...')
        
        team1 = Team.objects.create(
            name='User Service Team',
            description='Handles user authentication and profile management',
            department=dept1,
            manager=team_leader1,
            slack_channel='#user-service',
            email='user-service@sky.com',
            repository_url='https://github.com/sky/user-service'
        )
        
        team2 = Team.objects.create(
            name='Payment Service Team',
            description='Manages payment processing and transaction handling',
            department=dept1,
            manager=team_leader2,
            slack_channel='#payment-service',
            email='payment-service@sky.com',
            repository_url='https://github.com/sky/payment-service'
        )
        
        team3 = Team.objects.create(
            name='Web UI Team',
            description='Develops and maintains the main web application interface',
            department=dept2,
            manager=team_leader1,
            slack_channel='#web-ui',
            email='web-ui@sky.com',
            repository_url='https://github.com/sky/web-ui'
        )
        
        team4 = Team.objects.create(
            name='Mobile App Team',
            description='Develops and maintains mobile applications',
            department=dept2,
            manager=team_leader2,
            slack_channel='#mobile-app',
            email='mobile-app@sky.com',
            repository_url='https://github.com/sky/mobile-app'
        )
        
        team5 = Team.objects.create(
            name='Infrastructure Team',
            description='Manages cloud infrastructure and deployment',
            department=dept3,
            manager=team_leader3,
            slack_channel='#infrastructure',
            email='infrastructure@sky.com',
            repository_url='https://github.com/sky/infrastructure'
        )
        
        self.stdout.write(self.style.SUCCESS('✓ Created 5 teams'))

        # Add team members
        self.stdout.write('Adding team members...')
        
        TeamMember.objects.create(team=team1, member=engineer1, role='engineer')
        TeamMember.objects.create(team=team1, member=engineer2, role='senior_engineer')
        TeamMember.objects.create(team=team1, member=engineer3, role='engineer')
        TeamMember.objects.create(team=team1, member=team_leader1, role='manager')
        TeamMember.objects.create(team=team1, member=engineer4, role='engineer')
        
        TeamMember.objects.create(team=team2, member=engineer2, role='lead')
        TeamMember.objects.create(team=team2, member=engineer5, role='engineer')
        TeamMember.objects.create(team=team2, member=engineer1, role='engineer')
        TeamMember.objects.create(team=team2, member=team_leader2, role='manager')
        TeamMember.objects.create(team=team2, member=engineer3, role='engineer')
        
        TeamMember.objects.create(team=team3, member=engineer1, role='engineer')
        TeamMember.objects.create(team=team3, member=engineer2, role='engineer')
        TeamMember.objects.create(team=team3, member=engineer5, role='engineer')
        TeamMember.objects.create(team=team3, member=engineer4, role='senior_engineer')
        TeamMember.objects.create(team=team3, member=team_leader1, role='manager')
        
        TeamMember.objects.create(team=team4, member=engineer3, role='engineer')
        TeamMember.objects.create(team=team4, member=engineer4, role='engineer')
        TeamMember.objects.create(team=team4, member=engineer5, role='engineer')
        TeamMember.objects.create(team=team4, member=engineer2, role='engineer')
        TeamMember.objects.create(team=team4, member=team_leader2, role='manager')
        
        TeamMember.objects.create(team=team5, member=engineer1, role='engineer')
        TeamMember.objects.create(team=team5, member=engineer3, role='lead')
        TeamMember.objects.create(team=team5, member=engineer5, role='engineer')
        TeamMember.objects.create(team=team5, member=engineer4, role='engineer')
        TeamMember.objects.create(team=team5, member=team_leader3, role='manager')
        
        self.stdout.write(self.style.SUCCESS('✓ Added team members'))

        self.stdout.write(self.style.SUCCESS('✓ Database populated successfully!'))
        self.stdout.write(self.style.WARNING('\n--- Test Credentials ---'))
        self.stdout.write('Admin: username=admin, password=admin123')
        self.stdout.write('Engineer: username=alice, password=testpass123')
        self.stdout.write('Team Leader: username=frank, password=testpass123')
        self.stdout.write('Department Leader: username=iris, password=testpass123')
        self.stdout.write('Senior Manager: username=kevin, password=testpass123')
