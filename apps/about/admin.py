from adminsortable2.admin import SortableAdminMixin
from django.contrib import admin

from .models import CompanyStat, CoreBelief, Testimonial, TimelineEvent


@admin.register(TimelineEvent)
class TimelineEventAdmin(SortableAdminMixin, admin.ModelAdmin):
    list_display = ("year", "title")


@admin.register(CoreBelief)
class CoreBeliefAdmin(SortableAdminMixin, admin.ModelAdmin):
    list_display = ("title", "slug")
    prepopulated_fields = {"slug": ("title",)}


@admin.register(CompanyStat)
class CompanyStatAdmin(SortableAdminMixin, admin.ModelAdmin):
    list_display = ("label", "value", "suffix")


@admin.register(Testimonial)
class TestimonialAdmin(SortableAdminMixin, admin.ModelAdmin):
    list_display = ("name", "project_line")
