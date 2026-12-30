from django.db import models


class CompanyProfile(models.Model):
    company_name = models.CharField(max_length=200, default="Shakti Corporation")
    tagline = models.CharField(max_length=200, default="We Make Land Matter")
    about_us = models.TextField(blank=True)
    company_history = models.TextField(blank=True)
    chairman_message = models.TextField(blank=True)
    vision = models.TextField(blank=True)
    mission = models.TextField(blank=True)
    development_process = models.TextField(blank=True)
    company_strengths = models.JSONField(default=list, blank=True)
    phone = models.CharField(max_length=30, default="74349 10000")
    email = models.EmailField(default="info@shaktigroups.net")
    address = models.TextField(default="Block No. 215, NH-8, Opp. DGVCL, Moje Palsana, Choryasi, Surat, 394315.")
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Company Profile"

    def __str__(self):
        return self.company_name


class LeadershipProfile(models.Model):
    name = models.CharField(max_length=150)
    role = models.CharField(max_length=100)
    bio = models.TextField(blank=True)
    image = models.ImageField(upload_to="leadership/", blank=True, null=True)
    image_url = models.CharField(max_length=400, blank=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "id"]

    def __str__(self):
        return f"{self.name} ({self.role})"


class CompanyMilestone(models.Model):
    value = models.CharField(max_length=60)
    label = models.CharField(max_length=150)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "id"]

    def __str__(self):
        return f"{self.value} - {self.label}"
