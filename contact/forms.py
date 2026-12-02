from django import forms

from .models import ContactMessage


class ContactForm(forms.ModelForm):
    website = forms.CharField(
        required=False,
        label="",
        widget=forms.HiddenInput(
            attrs={
                "autocomplete": "off",
                "tabindex": "-1",
            }
        ),
    )

    class Meta:
        model = ContactMessage
        fields = ["name", "email", "subject", "message"]
        widgets = {
            "name": forms.TextInput(
                attrs={
                    "placeholder": "Your full name",
                    "autocomplete": "name",
                    "maxlength": 100,
                }
            ),
            "email": forms.EmailInput(
                attrs={
                    "placeholder": "you@example.com",
                    "autocomplete": "email",
                }
            ),
            "subject": forms.TextInput(
                attrs={
                    "placeholder": "What would you like to discuss?",
                    "maxlength": 150,
                }
            ),
            "message": forms.Textarea(
                attrs={
                    "placeholder": "Write your message here...",
                    "rows": 6,
                    "maxlength": 5000,
                }
            ),
        }

    def clean_name(self):
        value = self.cleaned_data["name"].strip()

        if len(value) < 2:
            raise forms.ValidationError(
                "Please enter a name containing at least 2 characters."
            )

        return value

    def clean_subject(self):
        value = self.cleaned_data["subject"].strip()

        if len(value) < 3:
            raise forms.ValidationError(
                "Please enter a subject containing at least 3 characters."
            )

        return value

    def clean_message(self):
        value = self.cleaned_data["message"].strip()

        if len(value) < 20:
            raise forms.ValidationError(
                "Your message must contain at least 20 characters."
            )

        return value
