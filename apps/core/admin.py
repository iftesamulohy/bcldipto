from django.contrib import admin
from solo.admin import SingletonModelAdmin

from .models import Menu, MenuItem, SiteSetting, SocialLink


class SocialLinkInline(admin.TabularInline):
    model = SocialLink
    extra = 1


@admin.register(SiteSetting)
class SiteSettingAdmin(SingletonModelAdmin):
    inlines = [SocialLinkInline]


class MenuItemInline(admin.TabularInline):
    model = MenuItem
    extra = 1
    fields = ("label", "url", "parent", "sort_order", "is_active")


@admin.register(Menu)
class MenuAdmin(admin.ModelAdmin):
    list_display = ("title", "key")
    prepopulated_fields = {"key": ("title",)}
    inlines = [MenuItemInline]
