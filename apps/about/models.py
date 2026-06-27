from django.db import models


class TimelineEvent(models.Model):
    year = models.PositiveIntegerField()
    title = models.CharField(max_length=160)
    body = models.TextField()
    image = models.ImageField(upload_to="timeline/", blank=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "year"]

    def __str__(self):
        return f"{self.year} — {self.title}"


class CoreBelief(models.Model):
    """Tabs: Design / Construction / Safety / Signature / Lifestyle."""

    title = models.CharField(max_length=80)
    slug = models.SlugField()
    body = models.TextField()
    image = models.ImageField(upload_to="beliefs/", blank=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order"]

    def __str__(self):
        return self.title


class CompanyStat(models.Model):
    label = models.CharField(max_length=80)
    value = models.PositiveIntegerField()
    suffix = models.CharField(max_length=10, blank=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order"]

    def __str__(self):
        return f"{self.label}: {self.value}{self.suffix}"


class Testimonial(models.Model):
    name = models.CharField(max_length=120)
    project_line = models.CharField(max_length=200, blank=True)
    quote = models.TextField()
    photo = models.ImageField(upload_to="testimonials/", blank=True)
    video_url = models.URLField(blank=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order"]

    def __str__(self):
        return self.name
