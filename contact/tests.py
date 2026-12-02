from django.test import TestCase, override_settings
from django.urls import reverse

from projects.models import Project

from .forms import ContactForm
from .models import ContactMessage


class ContactFormTests(TestCase):
    def valid_data(self):
        return {
            "name": "Jane Doe",
            "email": "jane@example.com",
            "subject": "Website development enquiry",
            "message": (
                "I would like to discuss building a website "
                "for my business."
            ),
            "website": "",
        }

    def test_valid_contact_form(self):
        form = ContactForm(data=self.valid_data())
        self.assertTrue(form.is_valid())

    def test_invalid_email_is_rejected(self):
        data = self.valid_data()
        data["email"] = "not-an-email"

        form = ContactForm(data=data)
        self.assertFalse(form.is_valid())
        self.assertIn("email", form.errors)

    def test_short_message_is_rejected(self):
        data = self.valid_data()
        data["message"] = "Too short"

        form = ContactForm(data=data)
        self.assertFalse(form.is_valid())
        self.assertIn("message", form.errors)

    def test_short_name_is_rejected(self):
        data = self.valid_data()
        data["name"] = "A"

        form = ContactForm(data=data)
        self.assertFalse(form.is_valid())
        self.assertIn("name", form.errors)


@override_settings(
    STORAGES={
        "default": {
            "BACKEND": "django.core.files.storage.FileSystemStorage",
        },
        "staticfiles": {
            "BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage",
        },
    }
)
class ContactViewTests(TestCase):
    def setUp(self):
        Project.objects.create(
            title="Test Project",
            category="TEST",
            symbol="TP",
            summary="A project used for contact page tests.",
            status=Project.Status.PUBLISHED,
        )

    def valid_data(self):
        return {
            "name": "Jane Doe",
            "email": "jane@example.com",
            "subject": "Website development enquiry",
            "message": (
                "I would like to discuss building a website "
                "for my business."
            ),
            "website": "",
        }

    def test_homepage_displays_contact_form(self):
        response = self.client.get(reverse("core:home"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "SEND MESSAGE")
        self.assertContains(response, "Your full name")

    def test_valid_submission_is_saved(self):
        response = self.client.post(
            reverse("contact:submit"),
            self.valid_data(),
        )

        self.assertRedirects(
            response,
            reverse("core:home") + "#contact",
        )

        self.assertEqual(ContactMessage.objects.count(), 1)

        saved = ContactMessage.objects.get()

        self.assertEqual(saved.name, "Jane Doe")
        self.assertEqual(saved.email, "jane@example.com")
        self.assertFalse(saved.is_read)

    def test_honeypot_submission_is_not_saved(self):
        data = self.valid_data()
        data["website"] = "https://spam.example.com"

        response = self.client.post(
            reverse("contact:submit"),
            data,
        )

        self.assertEqual(response.status_code, 302)
        self.assertEqual(ContactMessage.objects.count(), 0)

    def test_invalid_submission_is_not_saved(self):
        data = self.valid_data()
        data["email"] = "invalid"

        response = self.client.post(
            reverse("contact:submit"),
            data,
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "SEND MESSAGE")
        self.assertEqual(ContactMessage.objects.count(), 0)

    def test_get_submission_redirects_home(self):
        response = self.client.get(reverse("contact:submit"))

        self.assertRedirects(response, reverse("core:home"))
