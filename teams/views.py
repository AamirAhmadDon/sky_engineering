from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Count
from django.http import JsonResponse
from .models import Team, Department, TeamMember, TeamDependency, TeamUpdateSuggestion, AuditLog
from .forms import TeamForm, TeamMemberForm, TeamDependencyForm, TeamUpdateSuggestionForm, SearchForm
from accounts.models import CustomUser


@login_required
def home(request):
    """
    Home page - dashboard for different user types
    """
    user = request.user
    context = {}
    
    if user.is_engineer():
        # Engineer dashboard
        context['teams_count'] = Team.objects.filter(lifecycle_status='active').count()
        context['departments_count'] = Department.objects.count()
        context['user_teams'] = user.teams.all()
    elif user.is_team_leader():
        # Team leader dashboard
        context['managed_teams'] = user.managed_teams.all()
        context['pending_suggestions'] = TeamUpdateSuggestion.objects.filter(
            team__in=user.managed_teams.all(),
            status='pending'
        ).count()
    elif user.is_department_leader():
        # Department leader dashboard
        context['departments'] = user.led_departments.all()
        context['total_teams'] = Team.objects.filter(department__in=user.led_departments.all()).count()
    elif user.is_senior_manager():
        # Senior manager dashboard
        context['total_departments'] = Department.objects.count()
        context['total_teams'] = Team.objects.count()
        context['total_members'] = CustomUser.objects.filter(is_active_user=True).count()
    
    return render(request, 'teams/home.html', context)


@login_required
def team_list(request):
    """
    List all teams with search and filter options
    """
    teams = Team.objects.select_related('department', 'manager').all()
    
    # Apply filters
    department_id = request.GET.get('department')
    status = request.GET.get('status')
    
    if department_id:
        teams = teams.filter(department_id=department_id)
    if status:
        teams = teams.filter(lifecycle_status=status)
    
    # Search
    query = request.GET.get('q')
    if query:
        teams = teams.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query)
        )
    
    departments = Department.objects.all()
    context = {
        'teams': teams,
        'departments': departments,
        'search_query': query,
        'selected_status': status,
        'selected_department': department_id,
    }
    
    return render(request, 'teams/team_list.html', context)


@login_required
def team_detail(request, team_id):
    """
    Display detailed information about a team
    """
    team = get_object_or_404(Team, id=team_id)
    members = team.team_members.select_related('member')
    upstream_deps = team.upstream_dependencies.all()
    downstream_deps = team.downstream_dependencies.all()
    
    context = {
        'team': team,
        'members': members,
        'upstream_deps': upstream_deps,
        'downstream_deps': downstream_deps,
    }
    
    return render(request, 'teams/team_detail.html', context)


@login_required
def search(request):
    """
    Search for teams, departments, and managers
    """
    form = SearchForm(request.GET)
    results = {'teams': [], 'departments': [], 'managers': []}
    
    if form.is_valid() and form.cleaned_data.get('query'):
        query = form.cleaned_data['query']
        filter_by = form.cleaned_data.get('filter_by', 'all')
        
        if filter_by in ['all', 'team']:
            results['teams'] = Team.objects.filter(
                Q(name__icontains=query) |
                Q(description__icontains=query)
            )[:10]
        
        if filter_by in ['all', 'department']:
            results['departments'] = Department.objects.filter(
                Q(name__icontains=query) |
                Q(description__icontains=query)
            )[:10]
        
        if filter_by in ['all', 'manager']:
            results['managers'] = CustomUser.objects.filter(
                role__in=['team_leader', 'department_leader'],
                is_active_user=True
            ).filter(
                Q(first_name__icontains=query) |
                Q(last_name__icontains=query) |
                Q(email__icontains=query)
            )[:10]
    
    context = {
        'form': form,
        'results': results,
        'total_results': sum(len(v) for v in results.values() if isinstance(v, list))
    }
    
    return render(request, 'teams/search.html', context)


@login_required
def department_list(request):
    """
    List all departments
    """
    departments = Department.objects.annotate(
        team_count=Count('teams'),
        active_teams=Count('teams', filter=Q(teams__lifecycle_status='active'))
    )
    
    context = {'departments': departments}
    return render(request, 'teams/department_list.html', context)


@login_required
def department_detail(request, dept_id):
    """
    Display detailed information about a department
    """
    department = get_object_or_404(Department, id=dept_id)
    teams = department.teams.all()
    
    context = {
        'department': department,
        'teams': teams,
    }
    
    return render(request, 'teams/department_detail.html', context)


@login_required
def org_chart(request):
    """
    Display organizational structure/org chart
    """
    departments = Department.objects.prefetch_related('teams__manager').all()
    teams = Team.objects.select_related('department', 'manager').all()
    
    context = {
        'departments': departments,
        'teams': teams,
    }
    
    return render(request, 'teams/org_chart.html', context)


@login_required
def dependency_map(request, team_id):
    """
    Display dependency map for a team
    """
    team = get_object_or_404(Team, id=team_id)
    
    # Check if user has permission to view this (engineer can view all, team leader can view own)
    if request.user.is_team_leader() and team not in request.user.managed_teams.all():
        messages.error(request, 'You do not have permission to view this.')
        return redirect('team_list')
    
    upstream = team.upstream_dependencies.all()
    downstream = team.downstream_dependencies.all()
    
    context = {
        'team': team,
        'upstream': upstream,
        'downstream': downstream,
    }
    
    return render(request, 'teams/dependency_map.html', context)


# Team Leader/Manager Views

@login_required
def edit_team(request, team_id):
    """
    Edit team information (team leader only)
    """
    team = get_object_or_404(Team, id=team_id)
    
    # Check if user is the team manager or an admin
    if not (request.user.is_team_leader() and team.manager == request.user) and not request.user.is_staff:
        messages.error(request, 'You do not have permission to edit this team.')
        return redirect('team_detail', team_id=team_id)
    
    if request.method == 'POST':
        form = TeamForm(request.POST, instance=team)
        if form.is_valid():
            form.save()
            messages.success(request, 'Team updated successfully!')
            return redirect('team_detail', team_id=team_id)
    else:
        form = TeamForm(instance=team)
    
    context = {'form': form, 'team': team}
    return render(request, 'teams/edit_team.html', context)


@login_required
def manage_team_members(request, team_id):
    """
    Manage team members (add/remove)
    """
    team = get_object_or_404(Team, id=team_id)
    
    if not (request.user.is_team_leader() and team.manager == request.user) and not request.user.is_staff:
        messages.error(request, 'You do not have permission to manage this team.')
        return redirect('team_detail', team_id=team_id)
    
    members = team.team_members.all()
    
    if request.method == 'POST':
        member_id = request.POST.get('member_id')
        action = request.POST.get('action')
        
        if action == 'add':
            form = TeamMemberForm(request.POST)
            if form.is_valid():
                member = form.save(commit=False)
                member.team = team
                member.save()
                messages.success(request, 'Member added successfully!')
        elif action == 'remove':
            TeamMember.objects.filter(id=member_id, team=team).delete()
            messages.success(request, 'Member removed successfully!')
        
        return redirect('manage_team_members', team_id=team_id)
    
    form = TeamMemberForm()
    context = {'form': form, 'team': team, 'members': members}
    return render(request, 'teams/manage_team_members.html', context)


@login_required
def manage_dependencies(request, team_id):
    """
    Manage team dependencies
    """
    team = get_object_or_404(Team, id=team_id)
    
    if not (request.user.is_team_leader() and team.manager == request.user) and not request.user.is_staff:
        messages.error(request, 'You do not have permission to manage this team.')
        return redirect('team_detail', team_id=team_id)
    
    dependencies = team.upstream_dependencies.all()
    
    if request.method == 'POST':
        form = TeamDependencyForm(request.POST)
        if form.is_valid():
            dep = form.save(commit=False)
            dep.downstream_team = team
            dep.save()
            messages.success(request, 'Dependency added successfully!')
            return redirect('manage_dependencies', team_id=team_id)
    else:
        form = TeamDependencyForm()
    
    # Exclude current team from upstream options
    form.fields['upstream_team'].queryset = Team.objects.exclude(id=team_id)
    
    context = {'form': form, 'team': team, 'dependencies': dependencies}
    return render(request, 'teams/manage_dependencies.html', context)


@login_required
def view_suggestions(request, team_id):
    """
    View and manage team update suggestions
    """
    team = get_object_or_404(Team, id=team_id)
    
    if not (request.user.is_team_leader() and team.manager == request.user) and not request.user.is_staff:
        messages.error(request, 'You do not have permission to view this.')
        return redirect('team_detail', team_id=team_id)
    
    suggestions = team.update_suggestions.all().order_by('-created_at')
    
    context = {'team': team, 'suggestions': suggestions}
    return render(request, 'teams/view_suggestions.html', context)


@login_required
def approve_suggestion(request, suggestion_id):
    """
    Approve a team update suggestion
    """
    suggestion = get_object_or_404(TeamUpdateSuggestion, id=suggestion_id)
    team = suggestion.team
    
    if not (request.user.is_team_leader() and team.manager == request.user) and not request.user.is_staff:
        messages.error(request, 'You do not have permission to perform this action.')
        return redirect('team_detail', team_id=team.id)
    
    if request.method == 'POST':
        suggestion.status = 'approved'
        suggestion.reviewed_by = request.user
        suggestion.reviewed_at = timezone.now()
        suggestion.save()
        
        # Apply the suggestion to the team
        # You would implement logic here to update the team field
        
        messages.success(request, 'Suggestion approved!')
        return redirect('view_suggestions', team_id=team.id)
    
    context = {'suggestion': suggestion}
    return render(request, 'teams/approve_suggestion.html', context)


@login_required
def suggest_team_update(request, team_id):
    """
    Suggest an update to team information (engineers)
    """
    team = get_object_or_404(Team, id=team_id)
    
    if request.method == 'POST':
        form = TeamUpdateSuggestionForm(request.POST)
        if form.is_valid():
            suggestion = form.save(commit=False)
            suggestion.team = team
            suggestion.suggested_by = request.user
            suggestion.save()
            messages.success(request, 'Your suggestion has been submitted!')
            return redirect('team_detail', team_id=team_id)
    else:
        form = TeamUpdateSuggestionForm()
    
    context = {'form': form, 'team': team}
    return render(request, 'teams/suggest_team_update.html', context)


from django.utils import timezone
