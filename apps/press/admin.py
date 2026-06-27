from django.contrib import admin

from .models import PressItem


@admin.register(PressItem)
class PressItemAdmin(admin.ModelAdmin):
    list_display = ("title", "type", "source", "published_at")
    list_filter = ("type",)
    search_fields = ("title", "source")
    prepopulated_fields = {"slug": ("title",)}
    date_hierarchy = "published_at"
