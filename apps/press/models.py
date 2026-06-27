from django.db import models
from django.urls import reverse

from apps.core.models import TimeStampedModel


class PressItem(TimeStampedModel):
    TYPE = [
        ("news", "News"),
        ("video", "Video"),
        ("download", "Download"),
    ]
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    type = models.CharField(max_length=20, choices=TYPE, default="news")
    cover_image = models.ImageField(upload_to="press/", blank=True)
    source = models.CharField(max_length=120, blank=True)
    external_url = models.URLField(blank=True)
    file = models.FileField(upload_to="press/files/", blank=True)
    published_at = models.DateTimeField(null=True, blank=True)
    body = models.TextField(blank=True)

    class Meta:
        ordering = ["-published_at", "-created_at"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("press:detail", kwargs={"slug": self.slug})
