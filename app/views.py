import logging

from django.contrib import messages
from django.contrib.staticfiles import finders
from django.db import DatabaseError
from django.http import Http404
from django.shortcuts import redirect, render

from .content import PROJECTS, SKILLS
from .forms import ContactForm

logger = logging.getLogger(__name__)


def home(request):
    return render(request, "index.html", {
        "skills": SKILLS,
        "projects": PROJECTS,
        "has_photo": bool(finders.find("images/profile.jpg")),
    })


def contact(request):
    form = ContactForm(request.POST if request.method == "POST" else None)
    if request.method == "POST":
        if form.is_valid():
            try:
                form.save()
            except DatabaseError:
                logger.exception("Contact save failed")
                messages.error(request, "Your message could not be saved. Please try again or email me directly.")
            else:
                messages.success(request, "Message sent. Thank you for getting in touch.")
                return redirect("contact")
        else:
            messages.error(request, "Please correct the highlighted fields.")
    return render(request, "contact.html", {"form": form})


def project(request, slug):
    item = next((p for p in PROJECTS if p["slug"] == slug), None)
    if item is None:
        raise Http404("Project not found")
    return render(request, "project.html", {"p": item})
