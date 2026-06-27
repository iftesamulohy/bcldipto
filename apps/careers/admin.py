from django.contrib import admin

from .models import JobApplication, JobOpening


@admin.register(JobOpening)
class JobOpeningAdmin(admin.ModelAdmin):
    list_display = ("title", "department", "location", "employment_type", "is_open", "deadline")
    list_editable = ("is_open",)
    list_filter = ("department", "employment_type", "is_open")
    search_fields = ("title", "department")
    prepopulated_fields = {"slug": ("title",)}


@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):
    list_display = ("name", "job", "email", "phone", "status", "created_at")
    list_editable = ("status",)
    list_filter = ("status", "job")
    search_fields = ("name", "email")
    readonly_fields = ("job", "name", "email", "phone", "cover_letter", "resume", "created_at")
