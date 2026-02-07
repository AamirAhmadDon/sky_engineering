from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import EmailValidator

class CustomUser(AbstractUser):
    """
    Custom user model with roles for different user types
    """
    ROLE_CHOICES = [
        ('engineer', 'Engineer'),
        ('team_leader', 'Team Leader'),
        ('department_leader', 'Department Leader'),
        ('senior_manager', 'Senior Manager'),
    ]
    
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='engineer')
    bio = models.TextField(blank=True, null=True)
    phone = models.CharField(max_length=15, blank=True, null=True)
    profile_picture = models.ImageField(upload_to='profiles/', blank=True, null=True)
    is_active_user = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['date_joined']
        verbose_name = 'User'
        verbose_name_plural = 'Users'
    
    def __str__(self):
        return f"{self.get_full_name()} ({self.get_role_display()})"
    
    def is_engineer(self):
        return self.role == 'engineer'
    
    def is_team_leader(self):
        return self.role == 'team_leader'
    
    def is_department_leader(self):
        return self.role == 'department_leader'
    
    def is_senior_manager(self):
        return self.role == 'senior_manager'
