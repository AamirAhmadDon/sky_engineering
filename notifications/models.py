from django.db import models
from accounts.models import CustomUser


class Notification(models.Model):
    """
    Model for storing notifications for users
    """
    NOTIFICATION_TYPES = [
        ('team_created', 'Team Created'),
        ('team_disbanded', 'Team Disbanded'),
        ('team_merged', 'Team Merged'),
        ('team_reformed', 'Team Reformed'),
        ('dependency_modified', 'Dependency Modified'),
        ('team_updated', 'Team Updated'),
        ('suggestion_approved', 'Suggestion Approved'),
        ('suggestion_rejected', 'Suggestion Rejected'),
        ('member_added', 'Member Added'),
        ('member_removed', 'Member Removed'),
    ]
    
    recipient = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='notifications')
    notification_type = models.CharField(max_length=30, choices=NOTIFICATION_TYPES)
    
    title = models.CharField(max_length=255)
    description = models.TextField()
    
    team = models.ForeignKey('teams.Team', on_delete=models.SET_NULL, null=True, blank=True)
    department = models.ForeignKey('teams.Department', on_delete=models.SET_NULL, null=True, blank=True)
    
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    read_at = models.DateTimeField(blank=True, null=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Notification'
        verbose_name_plural = 'Notifications'
    
    def __str__(self):
        return f"{self.title} for {self.recipient.username}"
    
    def mark_as_read(self):
        """Mark notification as read"""
        if not self.is_read:
            self.is_read = True
            self.read_at = timezone.now()
            self.save()


class NotificationPreference(models.Model):
    """
    Model to store user's notification preferences
    """
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, 
                               related_name='notification_preferences')
    
    email_on_team_created = models.BooleanField(default=True)
    email_on_team_disbanded = models.BooleanField(default=True)
    email_on_dependency_modified = models.BooleanField(default=True)
    email_on_team_updated = models.BooleanField(default=False)
    email_on_suggestion_reviewed = models.BooleanField(default=True)
    
    dashboard_notifications = models.BooleanField(default=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Notification Preference'
        verbose_name_plural = 'Notification Preferences'
    
    def __str__(self):
        return f"Preferences for {self.user.username}"


from django.utils import timezone
