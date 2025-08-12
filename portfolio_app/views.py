from django.shortcuts import render
from .models import Project, Skill

def home(request):
    projects = Project.objects.all().order_by('-created_at')
    skills = Skill.objects.all().order_by('name')
    context = {
        'projects': projects,
        'skills': skills,
    }
    return render(request, 'portfolio_app/home.html', context)

def about(request):
    return render(request, 'portfolio_app/about.html')
