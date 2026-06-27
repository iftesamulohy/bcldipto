from django import forms

from .models import JobApplication


class JobApplicationForm(forms.ModelForm):
    class Meta:
        model = JobApplication
        fields = ["name", "email", "phone", "cover_letter", "resume"]
        widgets = {
            "name": forms.TextInput(attrs={"class": "field", "placeholder": "Full name"}),
            "email": forms.EmailInput(attrs={"class": "field", "placeholder": "Email address"}),
            "phone": forms.TextInput(attrs={"class": "field", "placeholder": "Phone number"}),
            "cover_letter": forms.Textarea(
                attrs={"class": "field", "placeholder": "Why are you a great fit?", "rows": 5}
            ),
        }
