from django.db import models
from django.urls import reverse

from apps.core.models import TimeStampedModel
from apps.pages.models import ProjectCategory


class Location(models.Model):
    name = models.CharField(max_length=80, unique=True)
    slug = models.SlugField(unique=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Project(TimeStampedModel):
    TYPE = [
        ("residential", "Residential"),
        ("commercial", "Commercial"),
        ("mixed", "Residential cum Commercial"),
    ]
    title = models.CharField(max_length=160)
    slug = models.SlugField(unique=True)
    category = models.ForeignKey(
        ProjectCategory, related_name="projects", on_delete=models.PROTECT
    )
    project_type = models.CharField(max_length=20, choices=TYPE, default="residential")
    location = models.ForeignKey(
        Location, related_name="projects", on_delete=models.PROTECT
    )
    short_tagline = models.CharField(max_length=200, blank=True)
    design_philosophy = models.TextField(blank=True)
    cover_image = models.ImageField(upload_to="projects/cover/")
    card_image = models.ImageField(upload_to="projects/card/", blank=True)
    hero_video = models.FileField(upload_to="projects/video/", blank=True)
    year = models.PositiveIntegerField(null=True, blank=True)
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)
    # SEO
    meta_title = models.CharField(max_length=160, blank=True)
    meta_description = models.TextField(blank=True)

    class Meta:
        ordering = ["sort_order", "-year", "title"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("projects:detail", kwargs={"slug": self.slug})

    @property
    def card_or_cover(self):
        return self.card_image or self.cover_image


class Specification(models.Model):
    project = models.ForeignKey(
        Project, related_name="specs", on_delete=models.CASCADE
    )
    label = models.CharField(max_length=80)
    value = models.CharField(max_length=255)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order"]

    def __str__(self):
        return f"{self.label}: {self.value}"


class GalleryImage(models.Model):
    project = models.ForeignKey(
        Project, related_name="gallery", on_delete=models.CASCADE
    )
    image = models.ImageField(upload_to="projects/gallery/")
    caption = models.CharField(max_length=160, blank=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order"]

    def __str__(self):
        return self.caption or f"Image {self.pk}"


class Amenity(models.Model):
    name = models.CharField(max_length=80)
    icon = models.ImageField(upload_to="amenities/", blank=True)
    slug = models.SlugField(unique=True)

    class Meta:
        verbose_name_plural = "Amenities"
        ordering = ["name"]

    def __str__(self):
        return self.name


class ProjectAmenity(models.Model):
    project = models.ForeignKey(
        Project, related_name="amenities", on_delete=models.CASCADE
    )
    amenity = models.ForeignKey(Amenity, on_delete=models.CASCADE)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order"]
        verbose_name_plural = "Project amenities"

    def __str__(self):
        return f"{self.project} — {self.amenity}"


class Enquiry(TimeStampedModel):
    project = models.ForeignKey(
        Project, null=True, blank=True, on_delete=models.SET_NULL
    )
    name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=40)
    message = models.TextField(blank=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]
        verbose_name_plural = "Enquiries"

    def __str__(self):
        return f"{self.name} — {self.project or 'General'}"
