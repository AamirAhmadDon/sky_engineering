from django.contrib import admin
from .models import Department, Team, TeamMember, TeamDependency, TeamUpdateSuggestion, AuditLog


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'leader', 'created_at', 'updated_at')
    search_fields = ('name',)
    filter_horizontal = ()


class TeamMemberInline(admin.TabularInline):
    model = TeamMember
    extra = 1
    fields = ('member', 'role', 'joined_at')


@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    list_display = ('name', 'department', 'manager', 'lifecycle_status', 'created_at')
    list_filter = ('department', 'lifecycle_status', 'created_at')
    search_fields = ('name', 'description')
    inlines = [TeamMemberInline]
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'description', 'department', 'manager')
        }),
        ('Contact Information', {
            'fields': ('slack_channel', 'teams_channel', 'email')
        }),
        ('Repository', {
            'fields': ('repository_url',)
        }),
        ('Status', {
            'fields': ('lifecycle_status',)
        }),
    )


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ('member', 'team', 'role', 'joined_at')
    list_filter = ('role', 'team', 'joined_at')
    search_fields = ('member__username', 'team__name')


@admin.register(TeamDependency)
class TeamDependencyAdmin(admin.ModelAdmin):
    list_display = ('downstream_team', 'upstream_team', 'dependency_type', 'critical')
    list_filter = ('dependency_type', 'critical')
    search_fields = ('downstream_team__name', 'upstream_team__name')


@admin.register(TeamUpdateSuggestion)
class TeamUpdateSuggestionAdmin(admin.ModelAdmin):
    list_display = ('team', 'field_name', 'status', 'suggested_by', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('team__name', 'field_name')


@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display = ('action', 'entity_type', 'entity_name', 'changed_by', 'timestamp')
    list_filter = ('action', 'entity_type', 'timestamp')
    search_fields = ('entity_name', 'changed_by__username')
    readonly_fields = ('timestamp',)
