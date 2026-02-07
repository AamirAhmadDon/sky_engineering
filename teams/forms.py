from django import forms
from .models import Team, TeamMember, TeamDependency, TeamUpdateSuggestion


class TeamForm(forms.ModelForm):
    """
    Form for creating and editing teams
    """
    class Meta:
        model = Team
        fields = ('name', 'description', 'department', 'manager', 'slack_channel', 
                  'teams_channel', 'email', 'repository_url', 'lifecycle_status')
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'department': forms.Select(attrs={'class': 'form-control'}),
            'manager': forms.Select(attrs={'class': 'form-control'}),
            'slack_channel': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., #team-name'}),
            'teams_channel': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Team channel ID'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'repository_url': forms.URLInput(attrs={'class': 'form-control'}),
            'lifecycle_status': forms.Select(attrs={'class': 'form-control'}),
        }


class TeamMemberForm(forms.ModelForm):
    """
    Form for adding team members
    """
    class Meta:
        model = TeamMember
        fields = ('member', 'role')
        widgets = {
            'member': forms.Select(attrs={'class': 'form-control'}),
            'role': forms.Select(attrs={'class': 'form-control'}),
        }


class TeamDependencyForm(forms.ModelForm):
    """
    Form for creating team dependencies
    """
    class Meta:
        model = TeamDependency
        fields = ('upstream_team', 'dependency_type', 'description', 'critical')
        widgets = {
            'upstream_team': forms.Select(attrs={'class': 'form-control'}),
            'dependency_type': forms.Select(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'critical': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class TeamUpdateSuggestionForm(forms.ModelForm):
    """
    Form for suggesting team updates
    """
    class Meta:
        model = TeamUpdateSuggestion
        fields = ('field_name', 'old_value', 'new_value')
        widgets = {
            'field_name': forms.TextInput(attrs={'class': 'form-control'}),
            'old_value': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'new_value': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }


class SearchForm(forms.Form):
    """
    Form for searching teams, departments, and managers
    """
    query = forms.CharField(
        max_length=100,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Search teams, departments, managers...'
        })
    )
    
    filter_by = forms.ChoiceField(
        choices=[
            ('all', 'All'),
            ('team', 'Teams'),
            ('department', 'Departments'),
            ('manager', 'Managers'),
        ],
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
