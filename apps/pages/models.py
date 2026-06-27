from django.db import models


class HeroSlide(models.Model):
    image = models.ImageField(upload_to="hero/")
    image_mobile = models.ImageField(upload_to="hero/", blank=True)
    heading = models.CharField(max_length=200, blank=True)
    subheading = models.TextField(blank=True)
    cta_label = models.CharField(max_length=60, blank=True)
    cta_url = models.CharField(max_length=255, blank=True)
    sort_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["sort_order"]

    def __str__(self):
        return self.heading or f"Slide {self.pk}"


class PhilosophyBlock(models.Model):
    """The R-A-N-G-S section."""

    letter = models.CharField(max_length=1)
    title = models.CharField(max_length=80)
    body = models.TextField()
    image = models.ImageField(upload_to="philosophy/", help_text="Large image (beside the letter)")
    image2 = models.ImageField(upload_to="philosophy/", blank=True, help_text="Small image (beside the text)")
    anchor = models.SlugField(help_text="e.g. go-renaissance")
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order"]

    def __str__(self):
        return f"{self.letter} — {self.title}"


class ProjectCategory(models.Model):
    """Completed / Ongoing / Upcoming / Flagship — status + home nav."""

    name = models.CharField(max_length=80)
    slug = models.SlugField(unique=True)
    description = models.CharField(max_length=200, blank=True)
    image = models.ImageField(upload_to="categories/", blank=True)
    sort_order = models.PositiveIntegerField(default=0)
    show_on_home = models.BooleanField(default=True)

    class Meta:
        ordering = ["sort_order"]
        verbose_name_plural = "Project categories"

    def __str__(self):
        return self.name


class Page(models.Model):
    """Generic rich-text page (e.g. Corporate Information)."""

    title = models.CharField(max_length=160)
    slug = models.SlugField(unique=True)
    body = models.TextField(blank=True)
    meta_description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title


# =========================================================================
#  Corporate Information page
# =========================================================================
class CorporateInfo(models.Model):
    """Singleton holding the Mission / Vision copy + banner."""

    banner = models.ImageField(upload_to="corporate/", blank=True)
    mission = models.TextField(blank=True)
    vision = models.TextField(blank=True)

    class Meta:
        verbose_name = "Corporate Information"
        verbose_name_plural = "Corporate Information"

    def __str__(self):
        return "Corporate Information"

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class CompanyValue(models.Model):
    """Image tiles in the Values grid."""

    title = models.CharField(max_length=80)
    image = models.ImageField(upload_to="values/", blank=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order"]

    def __str__(self):
        return self.title


class CompanyFact(models.Model):
    """Rows in the Info table (Name of the Company, Founder, ...)."""

    label = models.CharField(max_length=120)
    value = models.CharField(max_length=255)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order"]

    def __str__(self):
        return self.label


class Leader(models.Model):
    """Leadership cards."""

    name = models.CharField(max_length=120)
    role = models.CharField(max_length=120, blank=True)
    photo = models.ImageField(upload_to="leadership/", blank=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order"]

    def __str__(self):
        return self.name
