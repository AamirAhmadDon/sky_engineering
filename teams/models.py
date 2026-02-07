from django.db import models
from django.utils import timezone
from accounts.models import CustomUser


class Department(models.Model):
    """
    Department model to organize teams
    """
    name = models.CharField(max_length=255, unique=True)
    description = models.TextField(blank=True, null=True)
    leader = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True, blank=True, 
                              related_name='led_departments', limit_choices_to={'role': 'department_leader'})
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['name']
        verbose_name = 'Department'
        verbose_name_plural = 'Departments'
    
    def __str__(self):
        return self.name
    
    def get_active_teams_count(self):
        return self.teams.filter(lifecycle_status='active').count()
    
    def get_total_members_count(self):
        return self.teams.aggregate(
            total=models.Count('members', distinct=True)
        )['total'] or 0


class Team(models.Model):
    """
    Team model representing an engineering team
    """
    LIFECYCLE_CHOICES = [
        ('active', 'Active'),
        ('disbanded', 'Disbanded'),
        ('merged', 'Merged'),
        ('reformed', 'Reformed'),
    ]
    
    name = models.CharField(max_length=255, unique=True)
    description = models.TextField()
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='teams')
    manager = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True, blank=True,
                               related_name='managed_teams', limit_choices_to={'role': 'team_leader'})
    members = models.ManyToManyField(CustomUser, related_name='teams', through='TeamMember')
    
    lifecycle_status = models.CharField(max_length=20, choices=LIFECYCLE_CHOICES, default='active')
    
    # Contact information
    slack_channel = models.CharField(max_length=255, blank=True, null=True)
    teams_channel = models.CharField(max_length=255, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    
    # Code repository
    repository_url = models.URLField(max_length=500, blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['name']
        verbose_name = 'Team'
        verbose_name_plural = 'Teams'
    
    def __str__(self):
        return self.name
    
    def get_members_count(self):
        return self.members.count()
    
    def add_dependency(self, upstream_team, dependency_type):
        """Add a dependency to another team"""
        TeamDependency.objects.get_or_create(
            downstream_team=self,
            upstream_team=upstream_team,
            defaults={'dependency_type': dependency_type}
        )
    
    def get_upstream_dependencies(self):
        """Get all upstream teams (teams this team depends on)"""
        return self.upstream_dependencies.all()
    
    def get_downstream_dependencies(self):
        """Get all downstream teams (teams that depend on this team)"""
        return self.downstream_dependencies.all()


class TeamMember(models.Model):
    """
    Through model for Team-Member relationship
    """
    ROLE_CHOICES = [
        ('engineer', 'Engineer'),
        ('senior_engineer', 'Senior Engineer'),
        ('lead', 'Lead'),
        ('manager', 'Manager'),
    ]
    
    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='team_members')
    member = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='engineer')
    joined_at = models.DateTimeField(default=timezone.now)
    
    class Meta:
        unique_together = ('team', 'member')
        ordering = ['joined_at']
    
    def __str__(self):
        return f"{self.member.get_full_name()} - {self.team.name}"


class TeamDependency(models.Model):
    """
    Model to represent upstream/downstream dependencies between teams
    """
    DEPENDENCY_TYPES = [
        ('api', 'API Integration'),
        ('database', 'Database Dependency'),
        ('data_flow', 'Data Flow'),
        ('messaging', 'Messaging/Queue'),
        ('shared_service', 'Shared Service'),
        ('other', 'Other'),
    ]
    
    downstream_team = models.ForeignKey(Team, on_delete=models.CASCADE, 
                                       related_name='upstream_dependencies')
    upstream_team = models.ForeignKey(Team, on_delete=models.CASCADE,
                                     related_name='downstream_dependencies')
    dependency_type = models.CharField(max_length=20, choices=DEPENDENCY_TYPES, default='other')
    description = models.TextField(blank=True, null=True)
    critical = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ('downstream_team', 'upstream_team')
        ordering = ['critical', 'dependency_type']
    
    def __str__(self):
        return f"{self.downstream_team.name} depends on {self.upstream_team.name}"


class TeamUpdateSuggestion(models.Model):
    """
    Model for engineers to suggest updates to team information
    """
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]
    
    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='update_suggestions')
    suggested_by = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True)
    
    field_name = models.CharField(max_length=100)
    old_value = models.TextField()
    new_value = models.TextField()
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    rejection_reason = models.TextField(blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    reviewed_at = models.DateTimeField(blank=True, null=True)
    reviewed_by = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True, blank=True,
                                   related_name='reviewed_suggestions')
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Team Update Suggestion'
        verbose_name_plural = 'Team Update Suggestions'
    
    def __str__(self):
        return f"{self.team.name} - {self.field_name} update"


class AuditLog(models.Model):
    """
    Audit trail for tracking changes to teams and other entities
    """
    ACTION_CHOICES = [
        ('create', 'Created'),
        ('update', 'Updated'),
        ('delete', 'Deleted'),
        ('status_change', 'Status Changed'),
        ('member_added', 'Member Added'),
        ('member_removed', 'Member Removed'),
    ]
    
    action = models.CharField(max_length=20, choices=ACTION_CHOICES)
    entity_type = models.CharField(max_length=50)  # 'Team', 'Department', etc.
    entity_id = models.IntegerField()
    entity_name = models.CharField(max_length=255)
    
    changed_by = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True)
    change_details = models.JSONField(default=dict)
    
    timestamp = models.DateTimeField(auto_now_add=True)
    ip_address = models.GenericIPAddressField(blank=True, null=True)
    
    class Meta:
        ordering = ['-timestamp']
        verbose_name = 'Audit Log'
        verbose_name_plural = 'Audit Logs'
        indexes = [
            models.Index(fields=['entity_type', 'entity_id']),
            models.Index(fields=['changed_by', 'timestamp']),
        ]
    
    def __str__(self):
        return f"{self.action} - {self.entity_type}: {self.entity_name}"
