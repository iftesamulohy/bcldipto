from django.urls import path

from . import views

app_name = "contact"

urlpatterns = [
    path("contact-us/", views.contact, name="contact"),
    path("feedback/", views.feedback, name="feedback"),
]
