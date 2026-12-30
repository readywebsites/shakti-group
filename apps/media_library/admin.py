from django.contrib import admin
from .models import MediaAsset


@admin.register(MediaAsset)
class MediaAssetAdmin(admin.ModelAdmin):
    list_display = ("title", "media_type", "category", "file_size", "created_at")
    list_filter = ("media_type", "category")
    search_fields = ("title", "description")
