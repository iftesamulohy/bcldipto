import csv

from django.contrib import admin
from django.http import HttpResponse
from django.utils.html import format_html

from .models import (
    Amenity,
    Enquiry,
    GalleryImage,
    Location,
    Project,
    ProjectAmenity,
    Specification,
)


@admin.action(description="Export selected to CSV")
def export_csv(modeladmin, request, queryset):
    meta = modeladmin.model._meta
    field_names = [f.name for f in meta.fields]
    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = f"attachment; filename={meta.model_name}.csv"
    writer = csv.writer(response)
    writer.writerow(field_names)
    for obj in queryset:
        writer.writerow([getattr(obj, f) for f in field_names])
    return response


class SpecificationInline(admin.TabularInline):
    model = Specification
    extra = 1


class GalleryImageInline(admin.TabularInline):
    model = GalleryImage
    extra = 1


class ProjectAmenityInline(admin.TabularInline):
    model = ProjectAmenity
    extra = 1
    autocomplete_fields = ["amenity"]


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "category",
        "project_type",
        "location",
        "year",
        "is_featured",
        "is_active",
    )
    list_editable = ("is_featured", "is_active")
    list_filter = ("category", "project_type", "location", "is_featured")
    search_fields = ("title", "short_tagline")
    prepopulated_fields = {"slug": ("title",)}
    inlines = [SpecificationInline, GalleryImageInline, ProjectAmenityInline]


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name",)


@admin.register(Amenity)
class AmenityAdmin(admin.ModelAdmin):
    list_display = ("name", "icon_preview")
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name",)

    @admin.display(description="Icon")
    def icon_preview(self, obj):
        if obj.icon:
            return format_html('<img src="{}" style="height:32px"/>', obj.icon.url)
        return "—"


@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ("name", "project", "email", "phone", "is_read", "created_at")
    list_editable = ("is_read",)
    list_filter = ("is_read", "project")
    search_fields = ("name", "email", "phone")
    readonly_fields = ("name", "email", "phone", "message", "project", "created_at")
    actions = [export_csv]
