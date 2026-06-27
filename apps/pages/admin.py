from adminsortable2.admin import SortableAdminMixin
from django.contrib import admin
from django.utils.html import format_html

from .models import (
    CompanyFact,
    CompanyValue,
    CorporateInfo,
    HeroSlide,
    Leader,
    Page,
    PhilosophyBlock,
    ProjectCategory,
)


def thumb(obj, field="image"):
    img = getattr(obj, field, None)
    if img:
        return format_html('<img src="{}" style="height:48px;border-radius:6px"/>', img.url)
    return "—"


@admin.register(HeroSlide)
class HeroSlideAdmin(SortableAdminMixin, admin.ModelAdmin):
    list_display = ("__str__", "preview", "is_active")
    list_editable = ("is_active",)

    @admin.display(description="Preview")
    def preview(self, obj):
        return thumb(obj)


@admin.register(PhilosophyBlock)
class PhilosophyBlockAdmin(SortableAdminMixin, admin.ModelAdmin):
    list_display = ("letter", "title", "anchor", "preview")
    prepopulated_fields = {"anchor": ("title",)}

    @admin.display(description="Preview")
    def preview(self, obj):
        return thumb(obj)


@admin.register(ProjectCategory)
class ProjectCategoryAdmin(SortableAdminMixin, admin.ModelAdmin):
    list_display = ("name", "slug", "show_on_home")
    list_editable = ("show_on_home",)
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Page)
class PageAdmin(admin.ModelAdmin):
    list_display = ("title", "slug", "is_active")
    list_editable = ("is_active",)
    prepopulated_fields = {"slug": ("title",)}


@admin.register(CorporateInfo)
class CorporateInfoAdmin(admin.ModelAdmin):
    list_display = ("__str__",)


@admin.register(CompanyValue)
class CompanyValueAdmin(SortableAdminMixin, admin.ModelAdmin):
    list_display = ("title", "preview")

    @admin.display(description="Preview")
    def preview(self, obj):
        return thumb(obj)


@admin.register(CompanyFact)
class CompanyFactAdmin(SortableAdminMixin, admin.ModelAdmin):
    list_display = ("label", "value")


@admin.register(Leader)
class LeaderAdmin(SortableAdminMixin, admin.ModelAdmin):
    list_display = ("name", "role", "preview")

    @admin.display(description="Preview")
    def preview(self, obj):
        return thumb(obj, "photo")
