from django.core.exceptions import ValidationError
from django.db import models
from django.utils.text import slugify


def validate_image_size(image):
    max_mb = 10
    if image.size > max_mb * 1024 * 1024:
        raise ValidationError(f"Image size must be under {max_mb}MB.")


class Project(models.Model):
    class Status(models.TextChoices):
        COMPLETED = "Completed", "Completed"
        ONGOING = "Ongoing", "Ongoing"
        UPCOMING = "Upcoming", "Upcoming"

    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, db_index=True)
    location = models.CharField(max_length=200)
    region = models.CharField(max_length=100, blank=True, db_index=True)
    category = models.CharField(max_length=120, db_index=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.ONGOING, db_index=True)
    year = models.CharField(max_length=30, blank=True)
    short_description = models.CharField(max_length=320, blank=True)
    description = models.TextField(blank=True)
    featured_image = models.ImageField(upload_to="projects/featured/", blank=True, null=True, validators=[validate_image_size])
    featured_image_url = models.CharField(max_length=500, blank=True)
    specifications = models.CharField(max_length=300, blank=True)
    area = models.CharField(max_length=120, blank=True)
    units = models.CharField(max_length=120, blank=True)
    amenities = models.JSONField(default=list, blank=True)
    possession_date = models.CharField(max_length=80, blank=True)
    is_featured = models.BooleanField(default=False, db_index=True)
    display_order = models.PositiveIntegerField(default=0, db_index=True)
    seo_title = models.CharField(max_length=160, blank=True)
    seo_description = models.CharField(max_length=320, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["display_order", "-created_at"]
        indexes = [
            models.Index(fields=["status", "display_order"]),
            models.Index(fields=["is_featured", "status"]),
        ]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.status})"


class ProjectGalleryImage(models.Model):
    project = models.ForeignKey(Project, related_name="gallery_images", on_delete=models.CASCADE)
    image = models.ImageField(upload_to="projects/gallery/", validators=[validate_image_size])
    caption = models.CharField(max_length=200, blank=True)
    display_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["display_order", "id"]

    def __str__(self):
        return f"{self.project.name} - Gallery #{self.id}"
