from django.conf import settings
from django.http import HttpResponse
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


def offline(request):
    """Display the offline fallback page."""
    return render(request, "offline.html")


def service_worker(request):
    """Serve the service worker from the website root."""
    worker_path = settings.BASE_DIR / "static" / "pwa" / "service-worker.js"

    response = HttpResponse(
        worker_path.read_text(encoding="utf-8-sig"),
        content_type="application/javascript",
    )
    response["Cache-Control"] = "no-cache"
    response["Service-Worker-Allowed"] = "/"
    return response


def pwa_manifest(request):
    """Serve the PWA manifest with its correct content type."""
    manifest_path = settings.BASE_DIR / "static" / "manifest.webmanifest"

    response = HttpResponse(
        manifest_path.read_text(encoding="utf-8-sig"),
        content_type="application/manifest+json",
    )
    response["Cache-Control"] = "no-cache"
    return response
