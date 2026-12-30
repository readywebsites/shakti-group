from django.db import models


class PageSEO(models.Model):
    page_slug = models.SlugField(max_length=100, unique=True, db_index=True)
    meta_title = models.CharField(max_length=160)
    meta_description = models.TextField(blank=True)
    keywords = models.CharField(max_length=300, blank=True)
    og_title = models.CharField(max_length=160, blank=True)
    og_description = models.TextField(blank=True)
    og_image = models.ImageField(upload_to="seo/", blank=True, null=True)
    canonical_url = models.URLField(blank=True)
    robots = models.CharField(max_length=100, default="index, follow")
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Page SEO"
        verbose_name_plural = "Page SEO"

    def __str__(self):
        return f"SEO: {self.page_slug}"
