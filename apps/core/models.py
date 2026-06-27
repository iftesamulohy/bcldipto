from django.db import models
from solo.models import SingletonModel


class TimeStampedModel(models.Model):
    """Abstract base adding created/updated timestamps."""

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class SiteSetting(SingletonModel):
    company_name = models.CharField(max_length=120, default="Rangs Properties")
    logo = models.ImageField(upload_to="site/", blank=True)
    logo_dark = models.ImageField(upload_to="site/", blank=True)
    favicon = models.ImageField(upload_to="site/", blank=True)
    primary_color = models.CharField(max_length=9, default="#F48220")
    address = models.TextField(blank=True)
    hotline = models.CharField(max_length=40, blank=True)
    email = models.EmailField(blank=True)
    google_map_embed = models.TextField(
        blank=True, help_text="Google Maps iframe src URL"
    )
    footer_about = models.TextField(blank=True)
    meta_description = models.TextField(blank=True)
    og_image = models.ImageField(upload_to="site/", blank=True)

    class Meta:
        verbose_name = "Site Settings"

    def __str__(self):
        return "Site Settings"


class SocialLink(models.Model):
    PLATFORMS = [
        ("facebook", "Facebook"),
        ("instagram", "Instagram"),
        ("youtube", "YouTube"),
        ("linkedin", "LinkedIn"),
        ("x", "X / Twitter"),
    ]
    setting = models.ForeignKey(
        SiteSetting, related_name="social_links", on_delete=models.CASCADE
    )
    platform = models.CharField(max_length=20, choices=PLATFORMS)
    url = models.URLField()
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order"]

    def __str__(self):
        return self.get_platform_display()


class Menu(models.Model):
    key = models.SlugField(unique=True, help_text='e.g. "main" or "footer"')
    title = models.CharField(max_length=80)

    def __str__(self):
        return self.title


class MenuItem(models.Model):
    menu = models.ForeignKey(Menu, related_name="items", on_delete=models.CASCADE)
    label = models.CharField(max_length=80)
    url = models.CharField(
        max_length=255, help_text="Path (e.g. /projects/) or named route"
    )
    parent = models.ForeignKey(
        "self",
        null=True,
        blank=True,
        related_name="children",
        on_delete=models.CASCADE,
    )
    sort_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["sort_order"]

    def __str__(self):
        return self.label
