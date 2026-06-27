from django.urls import path

from . import views

app_name = "pages"

urlpatterns = [
    path("", views.home, name="home"),
    path("corporate-information/", views.corporate, name="corporate"),
    path("p/<slug:slug>/", views.page_detail, name="page"),
]
