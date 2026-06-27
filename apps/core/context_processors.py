import os

from django.conf import settings as django_settings

from .models import Menu, SiteSetting


def _asset_version():
    """mtime of the main CSS/JS so the browser re-fetches when they change."""
    latest = 0
    for rel in ("css/app.css", "js/app.js"):
        for base in django_settings.STATICFILES_DIRS:
            p = os.path.join(base, rel)
            if os.path.exists(p):
                latest = max(latest, int(os.path.getmtime(p)))
    return latest or 1


def site_globals(request):
    """Expose site settings and menus to every template."""
    setting = SiteSetting.get_solo()

    menus = {}
    for menu in Menu.objects.prefetch_related("items"):
        # Top-level items only; children accessed via item.children
        menus[menu.key] = [
            item
            for item in menu.items.all()
            if item.parent_id is None and item.is_active
        ]

    return {
        "site": setting,
        "menus": menus,
        "social_links": setting.social_links.all(),
        "ASSET_V": _asset_version(),
    }
