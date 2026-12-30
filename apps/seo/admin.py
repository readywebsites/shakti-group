from django.contrib import admin
from .models import PageSEO


@admin.register(PageSEO)
class PageSEOAdmin(admin.ModelAdmin):
    list_display = ("page_slug", "meta_title", "robots", "updated_at")
    search_fields = ("page_slug", "meta_title", "keywords")
