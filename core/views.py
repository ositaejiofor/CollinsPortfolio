from django.shortcuts import render

from projects.models import Project
from contact.forms import ContactForm


def home(request):
    """Display published projects and the contact form."""
    projects = Project.objects.filter(
        status=Project.Status.PUBLISHED
    )

    return render(
        request,
        "core/home.html",
        {
            "projects": projects,
            "contact_form": ContactForm(),
        },
    )
