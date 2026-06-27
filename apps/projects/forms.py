from django import forms

from .models import Enquiry


class EnquiryForm(forms.ModelForm):
    class Meta:
        model = Enquiry
        fields = ["name", "email", "phone", "message"]
        widgets = {
            "name": forms.TextInput(attrs={"class": "field", "placeholder": "Your name"}),
            "email": forms.EmailInput(attrs={"class": "field", "placeholder": "Email address"}),
            "phone": forms.TextInput(attrs={"class": "field", "placeholder": "Phone number"}),
            "message": forms.Textarea(
                attrs={"class": "field", "placeholder": "I'm interested in this project…", "rows": 4}
            ),
        }
