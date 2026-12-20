from django.urls import path
from django.views.generic import TemplateView
from labb.shortcuts import set_theme_view

from . import views

app_name = "portfolio"

urlpatterns = [
    path("", views.home, name="home"),
    path("projects/", views.projects, name="projects"),
    path("projects/minesafe-ai/", TemplateView.as_view(template_name="portfolio/minesafe.html"), name="minesafe"),
    path("projects/<slug:slug>/", views.case, name="case"),
    path("contact/", views.contact, name="contact"),
    path("contact/submit/", views.contact_submit, name="contact_submit"),
    path("set-theme/", set_theme_view, name="set_theme"),
]