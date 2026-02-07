from django.db import models
from django.utils import timezone
from accounts.models import CustomUser


class DepartmentAnalytics(models.Model):
    """
    Model to store analytics and reports for departments
    """
    department = models.OneToOneField('teams.Department', on_delete=models.CASCADE, 
                                     related_name='analytics')
    total_teams = models.IntegerField(default=0)
    active_teams = models.IntegerField(default=0)
    inactive_teams = models.IntegerField(default=0)
    total_members = models.IntegerField(default=0)
    critical_dependencies = models.IntegerField(default=0)
    
    last_updated = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Department Analytics'
        verbose_name_plural = 'Department Analytics'
    
    def __str__(self):
        return f"Analytics for {self.department.name}"
    
    def refresh_stats(self):
        """Refresh department statistics"""
        from teams.models import Team, TeamDependency
        
        teams = self.department.teams.all()
        self.total_teams = teams.count()
        self.active_teams = teams.filter(lifecycle_status='active').count()
        self.inactive_teams = teams.exclude(lifecycle_status='active').count()
        self.total_members = teams.aggregate(
            total=models.Count('members', distinct=True)
        )['total'] or 0
        
        # Count critical dependencies
        self.critical_dependencies = TeamDependency.objects.filter(
            downstream_team__department=self.department,
            critical=True
        ).count()
        
        self.save()


class DepartmentReport(models.Model):
    """
    Model for storing generated reports for departments
    """
    FORMAT_CHOICES = [
        ('pdf', 'PDF'),
        ('excel', 'Excel'),
        ('csv', 'CSV'),
    ]
    
    department = models.ForeignKey('teams.Department', on_delete=models.CASCADE,
                                  related_name='reports')
    format = models.CharField(max_length=10, choices=FORMAT_CHOICES)
    report_type = models.CharField(max_length=100)  # e.g., 'team_summary', 'dependencies', etc.
    
    generated_by = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True)
    file_path = models.FileField(upload_to='reports/')
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Department Report'
        verbose_name_plural = 'Department Reports'
    
    def __str__(self):
        return f"{self.department.name} - {self.report_type}"
