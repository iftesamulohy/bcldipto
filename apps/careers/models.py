from django.db import models
from django.urls import reverse

from apps.core.models import TimeStampedModel


class JobOpening(TimeStampedModel):
    EMPLOYMENT = [
        ("full_time", "Full Time"),
        ("part_time", "Part Time"),
        ("contract", "Contract"),
        ("internship", "Internship"),
    ]
    title = models.CharField(max_length=160)
    slug = models.SlugField(unique=True)
    department = models.CharField(max_length=120, blank=True)
    location = models.CharField(max_length=120, blank=True)
    employment_type = models.CharField(
        max_length=20, choices=EMPLOYMENT, default="full_time"
    )
    description = models.TextField()
    requirements = models.TextField(blank=True)
    deadline = models.DateField(null=True, blank=True)
    is_open = models.BooleanField(default=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("careers:detail", kwargs={"slug": self.slug})


class JobApplication(TimeStampedModel):
    STATUS = [
        ("new", "New"),
        ("reviewing", "Reviewing"),
        ("shortlisted", "Shortlisted"),
        ("rejected", "Rejected"),
    ]
    job = models.ForeignKey(
        JobOpening, related_name="applications", on_delete=models.CASCADE
    )
    name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=40)
    cover_letter = models.TextField(blank=True)
    resume = models.FileField(upload_to="careers/resumes/")
    status = models.CharField(max_length=20, choices=STATUS, default="new")

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} — {self.job}"
