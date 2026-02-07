from django.urls import path
from . import views

urlpatterns = [
    # General views
    path('', views.home, name='home'),
    path('teams/', views.team_list, name='team_list'),
    path('teams/<int:team_id>/', views.team_detail, name='team_detail'),
    path('departments/', views.department_list, name='department_list'),
    path('departments/<int:dept_id>/', views.department_detail, name='department_detail'),
    path('search/', views.search, name='search'),
    path('org-chart/', views.org_chart, name='org_chart'),
    
    # Team dependencies
    path('teams/<int:team_id>/dependencies/', views.dependency_map, name='dependency_map'),
    
    # Team leader management
    path('teams/<int:team_id>/edit/', views.edit_team, name='edit_team'),
    path('teams/<int:team_id>/members/', views.manage_team_members, name='manage_team_members'),
    path('teams/<int:team_id>/manage-dependencies/', views.manage_dependencies, name='manage_dependencies'),
    path('teams/<int:team_id>/suggestions/', views.view_suggestions, name='view_suggestions'),
    path('suggestions/<int:suggestion_id>/approve/', views.approve_suggestion, name='approve_suggestion'),
    
    # Engineer suggestions
    path('teams/<int:team_id>/suggest-update/', views.suggest_team_update, name='suggest_team_update'),
]
