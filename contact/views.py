from django.contrib import messages
from django.shortcuts import redirect, render
from django.urls import reverse

from projects.models import Project

from .forms import ContactForm
from .models import ContactMessage


def submit(request):
    if request.method != "POST":
        return redirect("core:home")

    form = ContactForm(request.POST)

    if form.is_valid():
        # Honeypot: silently reject submissions from basic automated bots.
        if form.cleaned_data.get("website"):
            return redirect(reverse("core:home") + "#contact")

        ContactMessage.objects.create(
            name=form.cleaned_data["name"],
            email=form.cleaned_data["email"],
            subject=form.cleaned_data["subject"],
            message=form.cleaned_data["message"],
        )

        messages.success(
            request,
            "Thank you for contacting me. Your message has been received.",
        )

        return redirect(reverse("core:home") + "#contact")

    messages.error(
        request,
        "Please review the form and correct the highlighted errors.",
    )

    projects = Project.objects.filter(
        status=Project.Status.PUBLISHED
    )

    return render(
        request,
        "core/home.html",
        {
            "projects": projects,
            "contact_form": form,
        },
    )
