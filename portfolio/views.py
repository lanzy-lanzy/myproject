import os

from django.shortcuts import get_object_or_404, render, redirect
from django.http import Http404
from django.contrib import messages
from django.db import DatabaseError
from django.views.decorators.http import require_http_methods
from django.core.exceptions import ValidationError
from django.core.validators import validate_email

from .models import Project, ContactMessage
from .studies import STUDIES


def case(request, slug):
    if slug not in STUDIES:
        raise Http404
    project = get_object_or_404(Project, slug=slug)
    return render(request, "portfolio/case.html", {"project": project, "study": STUDIES[slug]})


def home(request):
    context = {
        'projects': Project.objects.filter(is_featured=True)[:6],
        'project_count': Project.objects.count(),
    }
    return render(request, 'portfolio/home.html', context)


def projects(request):
    """Projects listing page"""
    all_projects = Project.objects.all()
    
    context = {
        'projects': all_projects,
        'project_count': all_projects.count(),
    }
    return render(request, 'portfolio/projects.html', context)


def contact(request):
    """Contact page"""
    # The deployed SQLite file cannot retain incoming messages on Vercel.
    return render(request, 'portfolio/contact.html', {'email_only': bool(os.getenv('VERCEL'))})


@require_http_methods(["POST"])
def contact_submit(request):
    """Handle contact form submission via HTMX"""
    name = request.POST.get('name', '').strip()
    email = request.POST.get('email', '').strip()
    subject = request.POST.get('subject', '').strip()
    message = request.POST.get('message', '').strip()
    
    errors = {}
    
    if not name:
        errors['name'] = 'Name is required'
    if not email:
        errors['email'] = 'Email is required'
    else:
        try:
            validate_email(email)
        except ValidationError:
            errors['email'] = 'Please enter a valid email'
    if not message:
        errors['message'] = 'Message is required'
    
    if not errors:
        try:
            ContactMessage.objects.create(
                name=name, email=email, subject=subject, message=message
            )
        except DatabaseError:
            errors['form'] = 'Your message could not be saved. Please try again later.'

    if errors:
        template = ('portfolio/partials/contact_form.html'
                    if request.headers.get('HX-Request') else 'portfolio/contact.html')
        return render(request, template, {
            'errors': errors, 'name': name, 'email': email,
            'subject': subject, 'message': message,
        })

    if request.headers.get('HX-Request'):
        return render(request, 'portfolio/partials/contact_success.html')
    
    messages.success(request, 'Thank you for your message! I will get back to you soon.')
    return redirect('portfolio:contact')
