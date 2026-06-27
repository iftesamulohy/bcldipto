from django import forms

from .models import ContactMessage, Feedback


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ["name", "email", "phone", "subject", "message"]
        widgets = {
            "name": forms.TextInput(attrs={"class": "field", "placeholder": "Your name"}),
            "email": forms.EmailInput(attrs={"class": "field", "placeholder": "Email address"}),
            "phone": forms.TextInput(attrs={"class": "field", "placeholder": "Phone (optional)"}),
            "subject": forms.TextInput(attrs={"class": "field", "placeholder": "Subject"}),
            "message": forms.Textarea(attrs={"class": "field", "placeholder": "Your message", "rows": 5}),
        }


class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ["name", "email", "message", "page_url"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Name (optional)"}),
            "email": forms.EmailInput(attrs={"placeholder": "Email (optional)"}),
            "message": forms.Textarea(
                attrs={"placeholder": "Share your thoughts…", "rows": 4}
            ),
            "page_url": forms.HiddenInput(),
        }
